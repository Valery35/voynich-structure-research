import os,json,numpy as np,cv2,concurrent.futures as cf
cv2.setNumThreads(1)
def reg(p):
 A=cv2.imread('ve/'+p+'.jpg',0);Y=cv2.imread(p+'.jpg',0);B=cv2.resize(Y,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
 H=np.loadtxt('work/'+p+'.mat');P=cv2.warpPerspective(B,np.linalg.inv(H),(A.shape[1],A.shape[0]))
 def project(X):return cv2.perspectiveTransform(X.reshape(-1,1,2),H).reshape(-1,2)
 d,ws=json.load(open('ve/'+p+'.json'));a=[];stats=[]
 for _,x,y,w,h in ws:
  X=int(np.clip(x+w/2,62,A.shape[1]-62));T=int(np.clip(y+h/2,57,A.shape[0]-57))
  M=cv2.matchTemplate(P[T-56:T+56,X-61:X+61],A[T-24:T+24,X-29:X+29],cv2.TM_CCOEFF_NORMED)
  _,co,_,(dx,dy)=cv2.minMaxLoc(M)
  if co<.55:dx=dy=32
  dx-=32;dy-=32;stats.append([co,dx,dy]);a.append([x+dx,y+dy,x+w+dx,y+h+dy])
 boxes=np.rint(project(np.float32(a))*4).astype(int).reshape(-1,4)
 np.save('work/'+p+'.npy',boxes)
 np.savetxt('work/'+p+'.match',np.asarray(stats),fmt='%.4f')
 os.unlink('work/'+p+'.npz') if os.path.exists('work/'+p+'.npz') else None
 print(p,np.round(np.percentile(np.array(stats)[:,0],[0,5,50]),2),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(reg,list(json.load(open('qurls')))))
