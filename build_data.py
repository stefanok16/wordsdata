import re
from youtube_transcript_api import YouTubeTranscriptApi
import pandas as pd
import contractions
#dataset to populate
videos = pd.read_csv('speeches.csv')

data = []
index = 0
for video in videos:

    video_id = videos.at[index,'video_id']

    #fetch transcript using yttranscriptapi (notably just the conventional, english "words")

    transcript = YouTubeTranscriptApi().fetch(video_id)

    text = " ".join(snippet.text for snippet in transcript)

    #preprocessing of transcripts
    text = text.lower()
    text = contractions.fix(text)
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
    
    index+=1
#send data to csv for processing in other tools
df = pd.DataFrame(data)
df.columns = ['word','count']
sorted = df.sort_values(by='count',ascending=False)

sorted.to_csv('sorted.csv',index=False)


