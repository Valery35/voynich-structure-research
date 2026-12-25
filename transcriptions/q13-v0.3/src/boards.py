from gallery import *
def board(c,start):
 ids=[i for i,t in enumerate(L) if t[3][t[2]]==c]
 cols=16;w=74;h=69;sel=ids[start:start+192]
 A=Image.new('RGB',(cols*w+23,((len(sel)+cols-1)//cols)*h+18),'white');draw=ImageDraw.Draw(A);ims={}
 for z,i in enumerate(sel):
  k,j,l,v,(x,y,a,b),f,g,delta=L[i];p=k[0]
  if p not in ims:ims[p]=Image.open(p+'.jpg')
  cx=(f+g)//2;cy=round(.28*y+.72*b)
  X=z%cols*w+23;Y=z//cols*h+18
  if z%cols==0:draw.text((0,Y+24),chr(65+z//cols),fill='black')
  if z<cols:draw.text((X+28,0),str(z%cols),fill='black')
  im=ims[p].crop((cx-43,cy-58,cx+43,cy+22)).resize((w-1,h-1))
  A.paste(im,(X,Y));draw.line((X+37,Y,X+37,Y+3),fill='red')
 A.save('view.jpg',quality=96)
def ids(c,start,loc):
 ns=[i for i,t in enumerate(L) if t[3][t[2]]==c]
 return [ns[start+(ord(s[0])-65)*16+int(s[1:])] for s in loc.split()]
if __name__=='__main__':board(sys.argv[1],int(sys.argv[2]))
