from data import *
from statistics import mean
def load(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig'),delimiter=';'))
def group(rows,keys):
 d=collections.defaultdict(list)
 for r in rows:d[tuple(r[k] for k in keys.split())].append(r)
 return d
def stat(rows,metric):
 a=[float(r[metric]) for r in rows];return [mean(a),min(a),max(a)]
if __name__=='__main__':
 rr=load('runs')+(load('runsextra') if Path('runsextra.csv').exists() else [])
 out=[]
 for k,rows in group(rr,'mode size per1000 length group').items():
  for m in 'repeat local page sheet hand lang changed'.split():
   out.append([*k,m,len(rows),*stat(rows,m),mean(100*int(r[m])/int(r['total']) for r in rows)])
  if k[-1] in ('A','B','all') and k[-2]=='3':print(*k,*(round(stat(rows,m)[0],1) for m in 'repeat local sheet hand lang changed'.split()))
 save('summary','mode size per1000 length group metric seeds mean min max percent',out)
 if Path('null.csv').exists():
  out=[]
  for k,rows in group(load('null'),'version scope group').items():
   for m in 'repeat hand sheet local'.split():
    out.append([*k,m,rows[0][m],*stat(rows[1:],m)])
  save('null_summary','version scope group metric real mean min max',out)
