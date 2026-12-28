import csv,random,collections
from pathlib import Path
src=Path(__file__).resolve().parent
def read(n,d):return list(csv.reader(open(src/n),delimiter=d))
a=read('large.psv','|');M=read('models.tsv','\t')
assert len(a)==134 and len(M)==16
def score(m,z,drop=False):
 flags=[(t,t in z[i+1].split()) for i,v in enumerate(m[3:]) for t in v.split() if not (drop and t in ('blue','gold','red','white'))]
 return sum(v for t,v in flags),len(flags),' '.join(t for t,v in flags if v),' '.join(t for t,v in flags if not v)
def run(drop):
 out=[];tops=[]; print('no colours',drop)
 for m in M:
  s=[score(m,z,drop) for z in a];b=max(x[0] for x in s)
  best=[j for j,x in enumerate(s) if x[0]==b];tops.append(set(best))
  print(m[0],m[1],str(b)+'/'+str(s[0][1]),len(best),','.join(a[i][0] for i in best[:9]))
  for j,x in enumerate(s):out.append([m[0],m[1],a[j][0],*x,int(j in best)])
 with open(src/('without_colour.csv' if drop else 'comparison.csv'),'w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['number','name','folio','matches','criteria','present','not_tagged','joint_max']);w.writerows(out)
 def link(i,j):return any(k+1 in tops[j] for k in tops[i])
 edges={(i,j) for i in range(16) for j in range(16) if i!=j and link(i,j)}
 def stat(order):return sum(t in edges for t in zip(order,order[1:]))
 r=random.Random(1662);seq=list(range(16));v=stat(seq);h=collections.Counter()
 for _ in range(20000):r.shuffle(seq);h[stat(seq)]+=1
 print('adjacent',[(i+1,j+1,a[k][0],a[k+1][0]) for i,j in sorted(edges) if i+1==j for k in tops[i] if k+1 in tops[j]])
 print(v,sum(k*n for k,n in h.items())/20000,(1+sum(n for k,n in h.items() if k>=v))/20001)
 return tops
x=run(False);y=run(True);print('intersection retained',sum(bool(i&j) for i,j in zip(x,y)))
for groups in (x,y):
 order=[0,1,2,3,4,6,5]+list(range(7,16))
 print('index 1493',sum(any(k+1 in groups[j] for k in groups[i]) for i,j in zip(order,order[1:])))
