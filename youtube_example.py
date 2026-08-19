#!/usr/bin/env python3

import os
import sys
import requests

API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    print("ERROR: YOUTUBE_API_KEY is not set.")
    print()
    print("Run:")
    print('export YOUTUBE_API_KEY="YOUR_API_KEY"')
    sys.exit(1)

query = "python programming"

response = requests.get(
    "https://www.googleapis.com/youtube/v3/search",
    params={
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": 10,
        "key": API_KEY,
    },
    timeout=30,
)

response.raise_for_status()

data = response.json()

for item in data.get("items", []):

    video_id = item.get("id", {}).get("videoId")
    snippet = item.get("snippet", {})

    if not video_id:
        continue

    title = snippet.get("title", "Untitled")

    print(title)
    print(f"https://www.youtube.com/watch?v={video_id}")
    print()
