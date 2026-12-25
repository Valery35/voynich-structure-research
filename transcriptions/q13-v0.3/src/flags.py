from positions import *
import pickle
def get():
 A=[]
 for p in u:
  P=np.load('work/'+p+'.probs.npy');raw=json.load(open('work/'+p+'.ocr'))
  for k,it in exact(p).items():
   for j,w,b in it:
    s=raw[j]
    if w==s or not s or w not in clean(Z[k][1]):continue
    ix=[(x,y,r,t) for op,x,y,r,t in SequenceMatcher(None,w,s,autojunk=False).get_opcodes() if op!='equal']
    if len(ix)!=1:continue
    x,y,r,t=ix[0]
    if max(y-x,t-r)>1:continue
    X,cf=coords(s,P[j],b)
    delta=align(s,P[j])[1]-align(w,P[j])[1]
    if delta<4:continue
    A.append((round(float(delta),1),k,j,w,s,b))
 return sorted(A,reverse=True)
if __name__=='__main__':
 A=get();print(len(A));print(A[:5]);pickle.dump(A,open('work/flags','wb'))
