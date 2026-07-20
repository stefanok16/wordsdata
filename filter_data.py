import pandas as pd
from wordfreq import zipf_frequency

data = pd.read_csv('sorted.csv')
data = data.dropna()
d = data.to_records()

for i in range(0,len(data)):

    freq = zipf_frequency(d[i][1],'en',wordlist='large')
    if freq > 5.5:
        d[i][2] = 0

data = pd.DataFrame(d)

fsorted = data.sort_values(by='count',ascending=False)

print(fsorted)

fsorted.to_csv('fsorted.csv',index=False)


