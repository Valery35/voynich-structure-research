import run
from run import *
starts={}
for (j,L),(_,c,_,_) in cases.items():
 cnt=collections.defaultdict(C)
 for (l,t,h,f),page in P.items():
  if l!=L or fold[t]==j:continue
  for i,(para,w) in enumerate(page):
   if i and not para and ok(page[i-1][1][-1]) and (m:=rx.fullmatch(w[0])):cnt['*'][m[1] or '-']+=1
 starts[id(c)]=cnt
orig=run.rule
def reset(c,mode,seed):
 inside=orig(c,'end',seed)
 start=orig(starts[id(c)],'flat',seed+200000)
 return lambda a,b:inside(a,b) if a else start('?',b)
def single(args):
 run.rule=reset
 s=change(source('fabriquer4.py','SIGNES =','def mesurer')).replace('if ligne: w = agree(ligne[-1],w)','if ligne: w = agree(ligne[-1],w)\n                elif page and not para: w = agree(None,w)')
 run.F6=module(s,F1=F1,F3=F3)
 return simulate(args)
if __name__=='__main__':
 with mp.Pool(4) as pool:
  save('reset','ver mode seed group '+names,[r for part in pool.map(single,itertools.product([6],['reset'],range(501,513))) for r in part])
