from pathlib import Path
import numpy as np,csv,itertools
P=Path(__file__).resolve().parent
R=list(csv.DictReader(open(P/'pairs.tsv'),delimiter='\t'))
E=np.array([(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)])
V=E[[int(r['edge']) for r in R]]
test=np.array([int(r['test']) for r in R])
assert len(R)==299 and sum(test)==138
rng=np.random.default_rng(27503)
B=5000
def win(c):
 d=c@np.eye(4)[E].sum(1)
 score=(c/np.sqrt(np.maximum(1,d[:,E[:,0]]*d[:,E[:,1]]))).reshape(-1,3,2).sum(2)
 ok=(d.min(1)>0)&((np.sort(score,axis=1)[:,1]-score.min(1))>1.e-10)
 return np.where(ok,score.argmin(1),-1)
def trial(m,rate,slip):
 # exact number of overwritten cells in each 3 x 4 set, or number of swapped copies
 base=np.broadcast_to(np.arange(4),(B,3,4)).copy()
 copies=base.copy()
 if m=='swap':
  perms=rng.permuted(np.broadcast_to(np.arange(4),(B,3,4)),axis=2)
  i,j=np.indices((B,rate))
  a,b=perms[i,j,0],perms[i,j,1]
  copies[i,j,a]=b;copies[i,j,b]=a
 if m=='each':
  change=rng.permuted(np.broadcast_to(np.arange(4),(B,3,4)),axis=2)<rate
  copies=(copies+change*rng.integers(1,4,size=copies.shape))%4
 if m=='overwrite':
  change=rng.permuted(np.broadcast_to(np.arange(12),(B,12)),axis=1)<rate
  copies=(copies+change.reshape(B,3,4)*rng.integers(1,4,size=copies.shape))%4
 who=rng.integers(3,size=(B,len(R)))
 out=copies[np.arange(B)[:,None,None],who[:,:,None],V]
 if slip:
  out=(out+(rng.random(out.shape)<slip)*rng.integers(1,4,size=out.shape))%4
 a=out.min(2);b=out.max(2)
 order=np.full((4,4),6,int);order[E[:,0],E[:,1]]=np.arange(6)
 index=order[a,b]+7*(test+2*who+6*np.arange(B)[:,None])
 c=np.bincount(index.ravel(),minlength=42*B).reshape(B,3,2,7)[:,:,:,:6]
 w=win(c.sum(1).reshape(-1,6)).reshape(B,2)
 local=win(c.reshape(-1,6)).reshape(B,3,2)
 stable=(w[:,0]==w[:,1])&(w[:,0]>=0)
 locstable=(local[:,:,0]==local[:,:,1])&(local[:,:,0]>=0)
 measures=[(copies!=base).mean(),(out!=V).mean(),(a==b).mean(),(w[:,0]==0).mean(),(w[:,1]==0).mean(),(w==0).all(1).mean(),(stable&(w[:,0]!=0)).mean(),(w<0).any(1).mean(),locstable.mean(),(local==0).all(2).mean()]
 return [m,rate,slip,B,*np.round(measures,5)]
import io
with io.StringIO() as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('scenario parameter slip trials wrong_cells wrong_symbols collapsed_pairs train_correct test_correct both_correct stable_wrong missing_or_tie local_stable local_both_correct'.split())
 for p in [0,.025,.05,.1,.15,.2,.25,.3,.4,.5,.75]:w.writerow(trial('slip',0,p))
 for n in [1,2,3]:w.writerow(trial('swap',n,0))
 for n in [1,2,3,4,5,6,9,12]:
  for p in [0,.05]:w.writerow(trial('overwrite',n,p))
 for p in [0,.05,.1]: w.writerow(trial('each',1,p))
 for p in [1/6,1/3]:w.writerow(trial("slip",0,p))
 assert f.getvalue()==(P.parents[1]/'results/265-283/275-simulation.tsv').read_text()
 print('35 scenarios matched')
