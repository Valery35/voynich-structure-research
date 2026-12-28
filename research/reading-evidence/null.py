from base import *
rng=np.random.default_rng(4040)
def measure(M):
 i=M.argmax(1);j=M.argmax(0)
 sel=(j[i]==np.arange(len(i)))&(M.max(1)>0)&((M==M.max(1)[:,None]).sum(1)==1)&(((M==M.max(0)).sum(0)==1)[i])
 c=Counter(pp[t][0][0]for t in np.flatnonzero(sel))
 return [sum(sel),sum(n>=2 for n in c.values()),sum(c[p]>=2 for p in multi),int(sel[p40] and sel[p40+1]),int(sel[p40] and sel[p40+1] and list(i[p40:p40+2])==js)]
print('observed',measure(m))
cache={l:bag([l]) for l in sum(h,[])}
pools=[]
for ls in source:
 cuts=np.cumsum([0]+[len(v)for v in split(ls)])
 pools.append([[set.union(*(cache[v]for v in (ls+ls)[a+d:b+d]))for a,b in zip(cuts,cuts[1:])] for d in range(len(ls))])
out=[]
for k in range(999):
 x=[a for pool in pools for a in pool[rng.integers(len(pool))]]
 out.append(measure(score(x,Y)))
write('rotation','pairs double multi f40double exact40',out)
for v,col in zip(measure(m),np.array(out).T):print(v,np.mean(col),np.quantile(col,[.025,.975]),(1+sum(col>=v))/1000)
