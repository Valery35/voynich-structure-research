import re,csv,itertools as it,collections as c
def table(n):return list(csv.DictReader(open(n+'.tsv'),delimiter='\t'))
def save(n,h,v):
 with open(n+'.tsv','w') as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(h.split());wr.writerows(v)
data=[r for r in table('tokens') if r['hand'] in '12345']
meta={r['page']:(r['hand'],r['sec'],r['sheet'],r['cur']) for r in data}
D={t:{(r['page'],int(r['line']),int(r['pos'])):(r['w'],int(r['size'])) for r in data if r['t']==t} for t in ['IT','ZL']}
P='d s ch sh ok ot'.split()
def parse(w,q=False):
 if q and w.startswith(('qok','qot')):w=w[1:]
 m=re.fullmatch('(d|s|ch|sh|ok|ot)a(i{0,3})n',w)
 return (m[1],1+len(m[2])) if m else None
def windows(t,k):
 d=D[t]
 return c.Counter((p,i,tuple(d[p,i,j+l][0] for l in range(k)),j==1,j+k-1==n) for (p,i,j),(w,n) in d.items() if all((p,i,j+l) in d for l in range(k)))
def common(k):return sorted((windows('IT',k)&windows('ZL',k)).elements())
uni=common(1)
def get(q=False):
 return [(p,i,meta[p][0],meta[p][1],meta[p][2],w,*parse(w,q),a,b) for p,i,(w,),a,b in uni if parse(w,q)]
