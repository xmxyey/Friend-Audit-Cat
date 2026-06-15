import json
import requests
from pathlib import Path

from config import WEBHOOK_URL

NEW_FILE = "friend_snapshot.json"
OLD_FILE = "friend_snapshot_old.json"

new = json.loads(
    Path(NEW_FILE).read_text(
        encoding="utf-8"
    )
)

if not Path(OLD_FILE).exists():

    Path(OLD_FILE).write_text(
        json.dumps(
            new,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("Created baseline.")
    raise SystemExit

old = json.loads(
    Path(OLD_FILE).read_text(
        encoding="utf-8"
    )
)

new_ids = set(new.keys())
old_ids = set(old.keys())

added = new_ids - old_ids
removed = old_ids - new_ids

from datetime import datetime

embeds = []

for steamid in added:

    friend = new[steamid]

    embeds.append({

        "title": friend["name"],
        "url": friend["profile"],

        "description":
            f"💚 **FRIEND ADDED**\n\n"
            f"**Friends Since**\n"
            f"{friend['friend_since']}\n\n"
            f"**Detected**\n"
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",

        "color": 5763719,

        "author": {
            "name": "🐾 FRIEND AUDIT REPORT"
        },

        "thumbnail": {
            "url": friend["avatar"]
        }
    })

for steamid in removed:

    friend = old[steamid]

    friend_since = datetime.strptime(
        friend["friend_since"],
        "%Y-%m-%d %H:%M:%S"
    )

    duration_days = (
        datetime.now() - friend_since
    ).days

    embeds.append({

        "title": friend["name"],
        "url": friend["profile"],

        "description":
            f"💔 **FRIEND REMOVED**\n\n"
            f"**Friends Since**\n"
            f"{friend['friend_since']}\n\n"
            f"**Duration**\n"
            f"{duration_days} days\n\n"
            f"**Detected**\n"
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",

        "color": 15548997,

        "author": {
            "name": "🐾 FRIEND AUDIT REPORT"
        },

        "thumbnail": {
            "url": friend["avatar"]
        }
    })

if embeds:

    print(
        f"Changes detected: {len(embeds)}"
    )

    for embed in embeds:

        requests.post(
            WEBHOOK_URL,
            json={
                "embeds": [embed]
            }
        )

else:

    print(
        "No friend changes detected."
    )

Path(OLD_FILE).write_text(
    json.dumps(
        new,
        indent=2,
        ensure_ascii=False
    ),
    encoding="utf-8"
)