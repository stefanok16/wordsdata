import pandas as pd
from wordfreq import zipf_frequency

data = pd.read_csv('sorted.csv')
for i in range(0,len(data)):
    print(data.iloc[i]['word'])

    #freq = zipf_frequency(data.iloc[i]['word'],'en',wordlist='large')
    #if freq > 7:
    #    data.iloc[i]['count'] = 0



