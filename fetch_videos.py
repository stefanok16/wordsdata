from googleapiclient.discovery import build
import csv

API_KEY = "AIzaSyCoGArIkZAN9ZEXgJj__hjY05H9oexijLg"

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


with open("speeches.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=[
            "video_id",
            "title",
            "channel",
            "published",
            "url"
        ]
    )

    writer.writeheader()
    writer.writerows(results)