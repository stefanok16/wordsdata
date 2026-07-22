"What did he say?" is a data displaying tool that takes youtube transcripts and graphs a frequency ratio of each word across hundreds to thousands of videos on a given topic or person. 

My thought process

When I first wanted to create this tool I had these prediction markets in mind where they let you bet on whether or not a politician will say a certain word in their speech to x. So I was wondering how you could try to predict what words someone says most common.

This lead me to one of the greatest archives of videos and what people say: youtube transcripts. 

Youtube captioning is quite robust by now and is included in almost all videos on the platform, especially those which are related to poltics. 

The flow of my work

I'm first intending to design a way to process transcripts to actual data.

I'm next intending to find a one shot way to fetch 100s or 1000s of videos from an individual to get a larger dataset. I'd like to implement some way to omit redundancy as often multiple videos can exist for the same speech.

Finally, I'd like to find a way to display that data that we collect. What I'd also like to take into consideration is that its very much likely that the words "and", "the", and "I" will be the top words. But we dont really care about those because everyone says them. So I'd like to graph perhaps on the y axis the frequency of which the individual says this word and on the x axis the common-ness of that word in conventional english.

7/20/26

Various implementations have gone underway. First off, we got our "one shot" way to fetch 100s of videos through the youtube search api. Next thoughts: omitting redundancy & shortform content.

Then, we got the data filtering practically sorted out for the time being using wordfreq and zipf frequencies. 

To add: 

User interfacing: CLI tool? We can ask the user what topic they want to search and how recent they want to search etc. Something of that sort. 

Final results from the csv file and running display data:

X axis: words that have been said. Y axis: frequency based on ratio

ratio r = log10(# times word said * constant / 10^(zipf frequency))

<img width="640" height="480" alt="output" src="https://github.com/user-attachments/assets/f12f1c5b-4e3e-4a62-921e-cf13d59b1656" />



