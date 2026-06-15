import subprocess

print(
    "🐾 Friend Police starting patrol..."
)

subprocess.run(
    [
        "/usr/local/bin/python3",
        "friend_snapshot_builder.py"
    ],
    check=True
)

subprocess.run(
    [
        "/usr/local/bin/python3",
        "compare_friends.py"
    ],
    check=True
)

print(
    "✅ Friend patrol complete."
)