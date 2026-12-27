import numpy as np,cv2 as c,pandas as pd
def im(k):return c.imread('images/'+str(k)+'.jpg')
def save(n,v):c.imwrite(n+'.jpg',v)
def r(v,f):return c.resize(v,None,fx=1/f,fy=1/f,interpolation=c.INTER_AREA)
ids=[1006256,1006257,1006274,1006275]
pages=['104r','104v','115r','115v']
if __name__=='__main__':
 a=np.full((970,800,3),255,np.uint8)
 for j,k in enumerate(ids):
  v=r(im(k)[:,:800],4);a[:len(v),j*200:j*200+200]=v
 for y in range(0,970,50):
  for x in range(0,800,200):c.putText(a,str(y),(x,y),0,.35,(220,10,10));c.line(a,(x+180,y),(x+200,y),(200,10,10),1)
 save('stars',a)
 save('ring',r(im(1006187),5));save('col',r(im(1006192)[:,:960],4))
 for i in range(1006228,1006232):
  v=im(i);print(i,v.shape);save(str(i),r(v,max(v.shape)/440))
 w=pd.read_csv('words.csv');print(w[w.page.isin(pages)].groupby('page').line.nunique())
