from run import *
def permutations(v):
 pages=corpus(v)
 for mode in ('group','page'):
  by=collections.defaultdict(list)
  for (g,t,h,f),page in pages.items():
   for _,w in page:
    for a,b,c in zip(w,w[1:],w[2:]):
     if '?' not in (a,b,c):by[g,b,f if mode=='page' else ''].append((a,c,h,t,f))
  base=[(g,[(a,h,t,f) for a,c,h,t,f in rows],[c for a,c,h,t,f in rows]) for (g,b,f),rows in by.items()]
  for seed in range(201):
   rnd=random.Random(seed);d=collections.defaultdict(list)
   # keep middle word as part of key when pooling across pages
   for ((g,b,f),rows),(_,left,right) in zip(by.items(),base):
    tail=rnd.sample(right,len(right)) if seed else right
    for (a,h,t,page),c in zip(left,tail):d[g,a,b,c].append((h,t,page))
   cnt=C()
   for (g,*_),oc in d.items():
    if len(oc)<2:continue
    cnt[g,'rep']+=len(oc)
    for i,m in enumerate(['hand','sheet']):
     if len({x[i] for x in oc})>1:cnt[g,m]+=len(oc)
    cnt[g,'local']+=sum(z for z in C(x[2] for x in oc).values() if z>1)
   for g in 'AB':yield [v,mode,seed,g,*[cnt[g,m] for m in ['rep','hand','sheet','local']]]
if __name__=='__main__':save('null','version scope seed group repeat hand sheet local',[row for v in ['ZL3b','IT2a'] for row in permutations(v)])
