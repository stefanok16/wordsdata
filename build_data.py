import re
from youtube_transcript_api import YouTubeTranscriptApi
import pandas as pd

#dataset to populate
videos = pd.read_csv('speeches.csv')

print(videos)
'''
data = []
for video in videos:
    url = 'https://www.youtube.com/watch?v=WI9fbbQ-aTo'

    #fetch transcript using yttranscriptapi (notably just the conventional, english "words")

    video_id = url.split("v=")[1].split("&")[0]

    transcript = YouTubeTranscriptApi().fetch(video_id)

    text = " ".join(snippet.text for snippet in transcript)

    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text)

    #parse words to a pandas dataframe where we count the frequency given the transcript

    for word in words:
        if len(data) == 0:
            data.append([word,1])
        else:
            c = 0
            for i in range(0,len(data)):
                if data[i][0] == word:
                    j = data[i][1]
                    data[i] = ([word, j+1])
                    c+=1
                    break
            if c == 0:
                data.append([word,1])




df = pd.DataFrame(data)
df.columns = ['word','count']
sorted = df.sort_values(by='count',ascending=False)
print(sorted)

'''