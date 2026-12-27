import pandas as pd
a=pd.read_csv('all.csv')
b=pd.read_csv('samples.csv')
print(a.color.value_counts())
for k,d in a.groupby('page'):
 if d.reach.count():
  print(k,d.reach.count(),d.reach.median(),d.reach.corr(d.y.shift(-1)-d.y))
for k,d in [('stars',a.query('color=="R"')),*list(b.groupby('group'))]:
 print(k,len(d),d[['r','g','b']].median().round(3).tolist())
