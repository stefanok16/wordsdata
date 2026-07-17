from googleapiclient.discovery import build
import csv
import pandas as pd
import os
from dotenv import load_dotenv, dotenv_values 

#env & key setup
load_dotenv()
API_KEY = os.getenv("YT_API_KEY")


youtube = build(
    "youtube",
    "v3",
    developerKey=API_KEY
)

QUERY = "Trump speech"

results = []

next_page_token = None

while len(results) < 1000:

    request = youtube.search().list(
        part="snippet",
        q=QUERY,
        type="video",
        maxResults=50,
        publishedAfter="2025-07-17T00:00:00Z",   # Past year
        order="date",
        pageToken=next_page_token
    )

    response = request.execute()

    for item in response["items"]:

        results.append({
            "video_id": item["id"]["videoId"],
            "title": item["snippet"]["title"],
            "channel": item["snippet"]["channelTitle"],
            "published": item["snippet"]["publishedAt"],
            "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"
        })

    next_page_token = response.get("nextPageToken")

    if not next_page_token:
        break

print(f"Collected {len(results)} videos")