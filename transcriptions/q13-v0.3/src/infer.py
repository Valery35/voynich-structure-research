from ocr import *
from difflib import SequenceMatcher
import csv
def edit(a,b):
 d=list(range(len(b)+1))
 for c in a:
  e=[d[0]+1]
  for j,x in enumerate(b):e.append(min(e[-1]+1,d[j+1]+1,d[j]+(x!=c)))
  d=e
 return d[-1]
def ev(a,b):
 return (len(a),sum(x==y for x,y in zip(a,b)),sum(edit(x,y) for x,y in zip(a,b)),sum(map(len,a)))
def runs():
 net=model();net.load_state_dict(torch.load('work/net.pt',map_location='cpu',weights_only=True));net.eval()
 with torch.no_grad():
  for p in list(json.load(open('qurls')))+['103r','103v']:
   X=torch.tensor(load(p),dtype=torch.float32).unsqueeze(1)/150
   out=[]
   for x in X.split(128):
    probs=torch.stack([net(torch.roll(x,(i,j),(2,3))).softmax(1) for i,j in [(0,0),(-1,0),(1,0),(0,1),(0,-1)]]).mean(0)
    out.append(probs)
   P=torch.cat(out)
   np.save('work/'+p+'.probs.npy',P.squeeze(2).transpose(1,2).numpy())
   raw=decode(P);json.dump(raw,open('work/'+p+'.ocr','w'))
   print(p,*ev(labels(p),raw),flush=True)
if __name__=='__main__':runs()
