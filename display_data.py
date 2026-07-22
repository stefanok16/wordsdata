import matplotlib.pyplot as plt
import pandas as pd

data_to_graph = pd.read_csv('fsorted.csv')

top = data_to_graph.nlargest(50,'ratio').sort_values("ratio", ascending=True)

labels = top['word']
sizes = top['ratio']

plt.bar(labels,sizes)
plt.xticks(rotation=90, ha="right",fontsize=10)
plt.tight_layout()
plt.show()


