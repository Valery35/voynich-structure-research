from PIL import Image,ImageDraw
from link import *
import pickle,sys
L=pickle.load(open('work/marks','rb'))
def gallery(ns,cols=10,w=110,h=97):
 ims={};out=Image.new('RGB',(cols*w,((len(ns)+cols-1)//cols)*h),'white')
 d=ImageDraw.Draw(out)
 for z,i in enumerate(ns):
  k,j,l,v,box,a,b,delta=L[i];p=k[0]
  if p not in ims:ims[p]=Image.open(p+'.jpg')
  im=ims[p];x= (a+b)//2;y=int(.55*box[1]+.45*box[3]);q=im.crop((x-55,y-53,x+55,y+31));q=q.resize((w-1,h-14));X=z%cols*w;Y=z//cols*h
  out.paste(q,(X,Y+13));d.text((X,Y),str(i)+' '+p+'.'+str(k[1]),fill='black');d.line((X+w//2,Y+10,X+w//2,Y+14),fill='red')
 out.save('view.jpg',quality=94)
if __name__=='__main__':
 sel=[i for i,(k,j,l,w,b,x,r,delta) in enumerate(L) if (w[l]=='s')!=(delta>0)]
 print(len(sel));gallery(sel[int(sys.argv[1]):int(sys.argv[1])+100])
