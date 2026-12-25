import numpy as np,json
for p in json.load(open('qurls')):
 a=np.loadtxt('work/'+p+'.match')
 if min(a[:,0])>=.55:continue
 b=np.load('work/'+p+'.npy')
 for i in np.flatnonzero(a[:,0]<.55):
  c=(b[:,:2]+b[:,2:])/2; ix=np.argsort(np.linalg.norm(c-c[i],axis=1)+(a[:,0]<.55)*99999)[:4];m=np.median(a[ix,1:],axis=0)
  b[i]+=np.tile(np.rint(m*4).astype(int),2)
 np.save('work/'+p+'.npy',b)
