from review import *
from math import comb
out=[];test=[]
for v in ['ZL3b','IT2a']:
 d=index(subset(corpus(v),'B'))
 for h in ['2','3','23']:
  for sel in ['all','other','chedy','shedy','*edy']:
   rows=[]
   for a in ('shey','chey'):
    r=[b for (x,b,y),rr in d.items() for key,*_ in rr if key[2] in h and x==a and {'all':True,'other':y!='chedy','chedy':y=='chedy','shedy':y=='shedy','*edy':y.endswith('edy') and y!='chedy'}[sel]]
    m=sum(bool(re.fullmatch('q?okai{1,2}n',b)) for b in r)
    out.append([v,h,sel,a,len(r),m,r.count('qol')]);rows.append((len(r),m))
   (n,a),(m,b)=rows
   if n*m:
    p=lambda i:comb(n,i)*comb(m,a+b-i)/comb(n+m,a+b)
    test.append([v,h,sel,n,a,m,b,sum(p(i) for i in range(max(0,a+b-m),min(n,a+b)+1) if p(i)<=p(a)+1e-14)])
save('family','version hand ending start total ok_family qol',out)
save('contrast','version hand ending shey_total shey_ok chey_total chey_ok fisher_exploratory',test)
