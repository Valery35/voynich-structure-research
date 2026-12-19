import numpy as np,itertools as it,csv,json
from scipy.spatial.distance import pdist
R=np.array([(292,219),(668,195),(1005,202),(292,548),(650,545),(994,553),(300,854),(640,895),(974,904)],float)
M={3:(475,675),4:(748,621),9:(544,404),11:(531,496),19:(787,378),20:(946,337),24:(741,325),25:(697,332),36:(608,95),17:(871,457),26:(735,252),5:(372,592),7:(342,520)}
P=np.array(list(it.permutations(range(9))),dtype=np.int16)
def norm(a):
 z=a[:,0]+1j*a[:,1];z-=z.mean();return z/np.sqrt(np.mean(abs(z)**2))
r=norm(R)
def fit(X,flip=False):
 z=norm(X)
 if flip:z=z.conj()
 s=np.zeros(len(P),complex)
 for i in range(9):s+=(z*r[i].conjugate())[P[:,i]]
 v=abs(s)/9;k=v.argmax()
 return np.sqrt(1-v[k]**2),P[k],v
def spec(x):
 d=np.sort(pdist(x));return d/np.median(d)
def err(x):return np.sqrt(np.mean((spec(x)-spec(R))**2))
base=list(M)[:9]
def pos(L):return np.array([M[n] for n in L],float)
allsets=sorted((err(pos(l)),l) for l in it.combinations(M,9))
print('spectrum',spec(R)[0],spec(pos(base))[0],err(pos(base)),len(allsets),allsets[0])
roads=[(9,19),(19,24),(20,24),(24,25)]
letters='ABCDEFGHI'
edges=['AB BC CF FI IH HG GD DA','BE EH','DE EF']
out=[]
for ids in [base,base[:7]+[17,36],base[:7]+[26,36],list(allsets[0][1])]:
 X=pos(ids);e,p,v=fit(X);g=[ids[i] for i in p];h=fit(X,True)[0]
 print(g,e,h)
 row=dict(ids=g,err=e,mirror=h,net=[])
 inv=P.argsort(axis=1)
 for j in range(3):
  a=np.zeros((9,9),int)
  for x,y in ' '.join(edges[:j+1]).split():
   u,w=map(letters.index,(x,y));a[u,w]=a[w,u]=1
  checks=[(u,w) for u,w in roads if u in ids and w in ids]
  ok=[int(a[g.index(u),g.index(w)]) for u,w in checks]
  if len(checks)<4:continue
  keep=np.ones(len(P),bool)
  for u,w in checks:keep&=a[inv[:,ids.index(u)],inv[:,ids.index(w)]]>0
  b=np.sqrt(1-v[keep].max()**2) if keep.any() else None
  if j==2: row["forced"]=[ids[i] for i in P[np.argmax(v*keep)]]
  print(j,ok,keep.sum(),b)
  row['net'].append([ok,int(keep.sum()),b])
 out.append(row)
rng=np.random.default_rng(535)
X=pos(base)
sim=[]
for i in range(300):
 U=rng.random((9,2))*np.ptp(X,axis=0)
 sim.append(fit(U)[0])
print(np.median(sim),[sum(sim<=x['err']) for x in out])
np.savetxt('control.tsv',sim)
with open('points.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['id','x','y']);w.writerows([[k,*p] for k,p in [*zip(letters,R),*M.items()]])
json.dump(out,open('fit.json','w'))
from scipy.spatial.distance import squareform
sub=np.array(list(it.combinations(range(13),9)))
a,b=np.triu_indices(9,1)
def best(x):
 d=np.sort(squareform(pdist(x))[sub[:,a],sub[:,b]],axis=1)
 d/=np.median(d,axis=1)[:,None]
 return np.sqrt(np.mean((d-spec(R))**2,axis=1)).min()
X=pos(M)
sim2=np.array([best(rng.random((13,2))*np.ptp(X,axis=0)) for _ in range(300)])
print('selected',best(X),np.median(sim2),sum(sim2<=best(X)))
np.savetxt('selection.tsv',sim2)
for z in [R,pos(base)]:
 for n in (3,4):
  print(n,min((max(pdist(z[list(c)]))/np.median(pdist(z)),c) for c in it.combinations(range(9),n)))
