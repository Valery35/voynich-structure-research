import os,json,numpy as np,cv2,concurrent.futures as cf
cv2.setNumThreads(1)
def reg(p):
 if not os.path.exists('ve/'+p+'.json'):return
 A=cv2.imread('ve/'+p+'.jpg',0);Y=cv2.imread(p+'.jpg',0);B=cv2.resize(Y,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
 sf=cv2.SIFT_create(contrastThreshold=.024)
 a,x=sf.detectAndCompute(A,None);b,y=sf.detectAndCompute(B,None)
 good=[m for m,n in cv2.BFMatcher().knnMatch(x,y,k=2) if m.distance<n.distance*.74]
 src=np.float32([a[m.queryIdx].pt for m in good]);dst=np.float32([b[m.trainIdx].pt for m in good])
 H,mask=cv2.findHomography(src,dst,cv2.RANSAC,3)
 def project(X):return cv2.perspectiveTransform(X.reshape(-1,1,2),H).reshape(-1,2)
 errors=np.linalg.norm(project(src)-dst,axis=1)
 d,ws=json.load(open('ve/'+p+'.json'));xy=np.float32([[x,y,x+w,y+h] for _,x,y,w,h in ws])
 boxes=np.rint(project(xy)*4).astype(int).reshape(-1,4)
 print(p,len(ws),mask.sum(),np.round(np.percentile(errors[mask.ravel()==1],[50,95])*4,1),boxes.min(),flush=True)
 np.save('work/'+p+'.npy',boxes)
 np.savetxt('work/'+p+'.mat',H)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(reg,list(json.load(open('trainurls')))+list(json.load(open('qurls')))))
