import json
import requests

from pathlib import Path
from datetime import datetime

from config import API_KEY, STEAM_ID

FRIEND_LIST_URL = (
    "https://api.steampowered.com/"
    "ISteamUser/GetFriendList/v0001/"
)

PLAYER_SUMMARIES_URL = (
    "https://api.steampowered.com/"
    "ISteamUser/GetPlayerSummaries/v0002/"
)

print("Fetching friend list...")

response = requests.get(
    FRIEND_LIST_URL,
    params={
        "key": API_KEY,
        "steamid": STEAM_ID,
    }
)

data = response.json()

friends = (
    data
    .get("friendslist", {})
    .get("friends", [])
)

print(f"Found {len(friends)} friends")

friend_ids = [
    friend["steamid"]
    for friend in friends
]

snapshot = {}

if friend_ids:

    players = {}

for i in range(0, len(friend_ids), 100):

    batch = friend_ids[i:i + 100]

    summaries = requests.get(
        PLAYER_SUMMARIES_URL,
        params={
            "key": API_KEY,
            "steamids": ",".join(batch)
        }
    ).json()

    for player in summaries["response"]["players"]:

        players[
            player["steamid"]
        ] = player

    for friend in friends:

        steamid = friend["steamid"]

        player = players.get(
            steamid,
            {}
        )

        friend_since = datetime.fromtimestamp(
            friend["friend_since"]
        ).strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        snapshot[steamid] = {

            "steamid": steamid,

            "name": player.get(
                "personaname",
                "Unknown"
            ),

            "friend_since": friend_since,

            "avatar": player.get(
                "avatarfull",
                ""
            ),

            "profile": player.get(
                "profileurl",
                ""
            )
        }

Path(
    "friend_snapshot.json"
).write_text(
    json.dumps(
        snapshot,
        indent=2,
        ensure_ascii=False
    ),
    encoding="utf-8"
)

print()
print(
    f"Saved {len(snapshot)} friends"
)

print(
    "friend_snapshot.json created"
)

print(
    f"Friend IDs: {len(friend_ids)}"
)

print(
    f"Player summaries: {len(players)}"
)