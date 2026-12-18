from data import *
from statistics import mean
def readcsv(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig'),delimiter=';'))
obs=readcsv('observed')
r=readcsv('runs')+readcsv('binary')+readcsv('reset')
out=[]
for k in dict.fromkeys((t['ver'],t['mode'],t['group']) for t in r):
 rows=[t for t in r if (t['ver'],t['mode'],t['group'])==k]
 assert len(rows)==12
 vals=[]
 for key in list(r[0])[4:]:
  a=[float(row[key]) for row in rows if row[key]]
  if a:out.append([*k,key,len(a),mean(a),min(a),max(a)])
  vals.append(round(mean(a)*100,2) if a else None)
 if k[2] in ['A','B'] or k[:2]==('6','fine'):print(*k,*vals[1:8])
save('summary','ver mode group metric n mean min max',out)
for row in obs:print(row['version'],row['group'],*[round(float(x)*100,2) if x else '-' for x in list(row.values())[3:10]])
