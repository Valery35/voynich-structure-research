from view import *
t=pd.read_csv('all.csv')
def stats(v,x,y):
 z=v[y-90:y+90,x-90:x+90].astype('int16');b,g,r=c.split(z)
 bg=(g>145)&(g<235)&(r>g)&(g>b)
 br,bg1,bb=np.median(z[bg],axis=0)[::-1]
 red=(r-g>32)&(r-b>25)&(g<135)&(g>20)
 yy,xx=np.indices(red.shape);dd=np.hypot(xx-90,yy-90)
 a=red&(dd<=34)
 if a.sum()<4:return [a.sum(),0,0,*[np.nan]*6]
 y1,x1=np.mean(np.argwhere(a),axis=0)
 dd=np.hypot(xx-x1,yy-y1)
 core=red&(dd<30);u=z[core]
 R,G,B=np.median(u,axis=0)[::-1]
 return [a.sum(),core.sum(),(red&(dd>30)&(dd<52)).sum(),R,G,B,R/br,G/bg1,B/bb]
def do(t,name):
 out=[]
 for k,d in t.groupby('id',sort=False):
  v=im(k)
  for z in d.itertuples():out.append([*z[1:],*stats(v,z.x,z.y)])
 t=pd.DataFrame(out,columns=list(t.columns)+'red core outer R G B r g b'.split())
 t.round(4).to_csv(name+'.csv',index=False)
if __name__=="__main__":
 for file,j in [("all",5),("samples",5)]:do(pd.read_csv(file+".csv").iloc[:,:j],file+"_recomputed")
