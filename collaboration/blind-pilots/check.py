import json,csv,numpy as np
for t in 'RI':
 m={k:np.array(v,float) for k,*v in list(csv.reader(open(t+'-metrics.csv')))[1:]}
 a=[json.loads(r) for r in open(t+'.key').readlines()[1:]]
 for g in sorted(set(r[1] for r in a)):
  print(t,g,np.median([m[k] for k,h,*_ in a if h==g],axis=0))
 if t=='I':
  p={(i,h):m[k] for k,h,i,*_ in a}
  d=np.array([p[i,'flag']-p[i,'comparison'] for i in set(r[2] for r in a)])
  print('wins ties losses', (d>0).sum(0),(d==0).sum(0),(d<0).sum(0))
