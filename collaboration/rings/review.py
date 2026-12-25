from mapping import *
from PIL import Image,ImageDraw,ImageOps,ImageFont
def back(n,p):
 k,x,y=order[n-1];h={'A':80,'D':80,'B':96,'C':52}[k[0]];a,b=p
 for _ in range((n-1)%4):a,b=200-b,a
 return yale(k,x+(a-100)*h/100,y+(b-100)*h/100)
def pts(line):return [None if p=='-' else tuple(map(int,p.split(','))) for p in line.split()[2:]]
if __name__=='__main__':
 b=Image.new("RGB",(1100,1000),"white")
 for j,(k,x,y) in enumerate([('A',1410,1500),('B',1700,875),('C',1410,326),('D',1515,1060)]):
  a=ImageOps.autocontrast(Image.open(str(tr[k][0])+'.jpg').convert('L').crop((x,y,x+720,y+650)),cutoff=1).convert('RGB');d=ImageDraw.Draw(a,'RGBA')
  for n,line in enumerate(open('points'),1):
   name,l,r=order[n-1]
   if name[0]!=k:continue
   u,v=yale(name,l,r);d.text((u-x,v-y),str(n),'blue',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20))
   for p,color in zip(pts(line),['red','green','orange']):
    if p:
     u,v=back(n,p);d.ellipse((u-x-5,v-y-5,u-x+5,v-y+5),fill=color)
  b.paste(a.resize((550,500)),(j%2*550,j//2*500))
 b.save('v.jpg',quality=95)
