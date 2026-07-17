
from googleapiclient.discovery import build
import csv
import os
from dotenv import load_dotenv, dotenv_values 

load_dotenv() 

API_KEY = os.getenv("YT_API_KEY")

QUERIES = [
    "Trump speech",
    "Trump full speech",
    "Trump rally",
    "Trump campaign rally",
    "Donald Trump remarks",
    "Donald Trump address",
    "Trump press conference",
]

PUBLISHED_AFTER = "2025-07-17T00:00:00Z"      # Past year
MAX_RESULTS = 1000

GOOD_WORDS = {
    "full speech": 10,
    "speech": 8,
    "remarks": 7,
    "address": 7,
    "rally": 5,
    "live": 2,
}

BAD_WORDS = {
    "reaction": -20,
    "analysis": -15,
    "commentary": -15,
    "clip": -10,
    "shorts": -25,
    "highlights": -8,
    "podcast": -20,
}


# YouTube API

youtube = build(
    "youtube",
    "v3",
    developerKey=API_KEY
)

# Helper Functions

def score_video(item):
    """
    Assigns a quality score based on title/description.
    """

    text = (
        item["snippet"]["title"] + " " +
        item["snippet"]["description"]
    ).lower()

    score = 0

    for word, value in GOOD_WORDS.items():
        if word in text:
            score += value

    for word, value in BAD_WORDS.items():
        if word in text:
            score += value

    return score


# Collect Videos

results = []
seen_video_ids = set()

for query in QUERIES:

    next_page_token = None

    while len(results) < MAX_RESULTS:

        response = youtube.search().list(
            part="snippet",
            q=query,
            type="video",
            maxResults=50,
            order="date",
            publishedAfter=PUBLISHED_AFTER,
            pageToken=next_page_token
        ).execute()

        for item in response["items"]:

            video_id = item["id"]["videoId"]

            if video_id in seen_video_ids:
                continue

            seen_video_ids.add(video_id)

            score = score_video(item)

            if score < 0:
                continue

            results.append({
                "video_id": video_id,
                "title": item["snippet"]["title"],
                "channel": item["snippet"]["channelTitle"],
                "published": item["snippet"]["publishedAt"],
                "score": score,
                "url": f"https://www.youtube.com/watch?v={video_id}"
            })

            if len(results) >= MAX_RESULTS:
                break

        if len(results) >= MAX_RESULTS:
            break

        next_page_token = response.get("nextPageToken")

        if not next_page_token:
            break

# Sort by Score
results.sort(
    key=lambda x: (
        x["score"],
        x["published"]
    ),
    reverse=True
)

# Save CSV

with open(
    "speeches.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "video_id",
            "title",
            "channel",
            "published",
            "score",
            "url"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

print(f"Collected {len(results)} candidate videos.")