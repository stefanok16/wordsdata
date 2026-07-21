import pandas as pd
from wordfreq import zipf_frequency
import math

#pull down csv and drop nan
data = pd.read_csv('sorted.csv')
data = data.dropna()
data['count'] = data['count'].astype(float)
#take mean. why? if words are said once or twice, we dont want them to be blown out of proportion given our metric (zipf frequency). So we cut them out of the process here
m = data['count'].mean()

#torecords because pandas dataframes suck to work with
d = data.to_records()

#for each entry we update to the adjusted formula based on how common a word is inthe english language. basically, if the word is very common, and the person says it a lot, that gets a low value.
#Just a ratio between how frequent the person says it to how frequent the word actually is. 
for i in range(0,len(data)):
    if d[i][2] < (2*m):
        d[i][2] = 0

    freq = zipf_frequency(d[i][1],'en',wordlist='large')
    if d[i][2] >=m:
        l = round(math.log10((float(d[i][2])*(10**7))/(float(10**freq))),3)
        d[i][2] = l

    
    
#friendlier data structure for graphing
data = pd.DataFrame(d)
data.columns = ['index','word','ratio']
fsorted = data.sort_values(by='ratio',ascending=False)

fsorted.to_csv('fsorted.csv',index=False)


