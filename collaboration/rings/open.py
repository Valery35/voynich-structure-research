from PIL import Image,ImageOps,ImageDraw,ImageFilter
import sys
box={'A':(6,1230,1250,850,1130),'B':(4,1480,820,1600,690),'D':(7,1280,1020,1080,735),'C':(0,1040,375,1280,660)}
if __name__=='__main__':
 k=sys.argv[1];i,x,y,w,h=box[k]
 a=Image.open(str(i)+'.jpg').convert('L').crop((x,y,x+w,y+h))
 a=ImageOps.autocontrast(a,cutoff=1).convert('RGB');d=ImageDraw.Draw(a,'RGBA')
 for i in range(0,w,50):
  d.line((i,0,i,h),(0,128,255,86))
  for j in range(0,h,300):d.text((i,j),str(i),'blue')
 for j in range(0,h,50):
  d.line((0,j,w,j),(0,128,255,86))
  for i in range(0,w,400):d.text((i,j),str(j),'red')
 a.save('v.jpg',quality=97)
