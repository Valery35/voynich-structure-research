from run import *
def items(page,n=3):
 for i,(_,w) in enumerate(page):
  for j in range(len(w)-n+1):
   a=tuple(w[j:j+n])
   if '?' not in a:yield a,i,j,w
def index(pages):
 d=collections.defaultdict(list)
 for key,page in pages.items():
  for a,i,j,w in items(page):d[a].append((key,i,j,w))
 return d
def subset(pages,g):return {k:p for k,p in pages.items() if k[0]==g}
zb=index(subset(P,'B'))
fixed=sorted(a for a,r in zb.items() if len(r)>=3)
assert len(fixed)==12
def readcsv(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig'),delimiter=';'))
if __name__=='__main__':
 for g in 'AB':
  for k in range(5):
   tr=index({key:p for key,p in P.items() if key[0]==g and fold[key[1]]!=k})
   print(g,k,*[sum(len({x[0][1] for x in r})>=n for r in tr.values()) for n in (2,3)])
 for a in fixed:
  r=zb[a];print(' '.join(a),[x[0][1] for x in r],len(index(subset(P,'A')).get(a,[])))
