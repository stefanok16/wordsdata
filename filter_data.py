import pandas as pd
from wordfreq import zipf_frequency

data = pd.read_csv('sorted.csv')
data = data.dropna()
m = data['count'].mean()
print(m)
d = data.to_records()

for i in range(0,len(data)):
    if d[i][2] < m:
        d[i][2] = 0

    freq = zipf_frequency(d[i][1],'en',wordlist='large')
    if d[i][2] >=m:
        l = (float(d[i][2])*(10**7))/(float(10**freq))
        print(l)
        d[i][2] = l

    
    
    
data = pd.DataFrame(d)

fsorted = data.sort_values(by='count',ascending=False)

fsorted.to_csv('fsorted.csv',index=False)


