from base import *
r=[]
for ls in pp:
 l=ls[-1];s=bag([l])
 if len(s)<2:continue
 hits=[(len(v&s),K[j],' '.join(sorted(v&s)))for j,v in enumerate(B)]
 rare={w for w in s if sum(w in v for v in B)<=7}
 r.append([*l,Z[l][0],len(s),max(hits)[0],sum(d>=2 for d,k,t in hits),sum(len(v&rare)>=2 for v in B),' '.join(k for d,k,t in hits if d>=2)])
write('ends','page line type size best two raretwo stars',r)
for typ in ['Pc','P0']:
 a=[v for v in r if v[2]==typ and v[3]==4]
 print(typ,len(a),sum(v[5]>0 for v in a),sum(v[6]>0 for v in a))
print(Counter(v[2]for v in r))
print([v[:7]for v in r if v[2]=='Pc'][:15])
for p in ['f55r','f65v']:
 s=bag([(p,6)]);print(p,s,[(K[i],s&v)for i,v in enumerate(B)if len(s&v)>=2])
