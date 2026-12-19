from PIL import Image,ImageDraw
from itertools import groupby
from pathlib import Path
src=Path('../phase75/tmp')
def oid(f):return 1006208+(int(f[:2])-75)*2+int(f[-1]=='v')
def save(a,t,k,w):
 b=a.crop(tuple(round(x*a.size[i%2]/w[i%2]) for i,x in enumerate(t)))
 b.thumbnail((1000,800));b.save(k+'.jpg',quality=91)
def sheet(ks,k,w,h,n):
 g=Image.new('RGB',(w*n,h*((len(ks)+n-1)//n)),'white')
 for i,s in enumerate(ks):
  b=Image.open(s+'.jpg');b.thumbnail((w-3,h-19));x=i%n*w;y=i//n*h;g.paste(b,(x,y));ImageDraw.Draw(g).text((x,y+h-18),s,fill='black')
 g.save(k+'.jpg',quality=91)
R=dict(AB=(492,163,763,365),BC=(965,114,1240,353),CF=(1210,390,1410,622),FI=(1160,838,1398,1060),IH=(940,1036,1204,1288),HG=(461,1000,746,1275),GD=(290,815,516,1035),DA=(270,396,489,620),BE=(755,312,945,500),EH=(756,913,943,1099),DE=(426,614,688,807),EF=(1030,610,1240,822),A=(431,339,621,494),C=(1083,322,1275,525),G=(422,857,651,1054),I=(1055,963,1273,1159),E=(570,426,1120,988),F=(1170,565,1469,890))
T={'75r':[(23,4,65,41),(49,49,94,83)],'75v':[(11,25,85,56),(14,65,68,95)],'76v':[(9,23,37,89)],'77r':[(6,4,88,26),(4,33,39,81)],'77v':[(10,3,95,24),(71,30,99,70)],'78r':[(4,2,91,36),(51,25,82,50),(49,43,86,84)],'78v':[(21,13,57,58)],'79r':[(2,27,34,90)],'79v':[(11,11,38,38),(11,43,51,95)],'80r':[(60,33,89,55),(69,1,93,30)],'80v':[(13,77,97,96),(76,3,98,61)],'81r':[(2,7,33,84)],'81v':[(23,31,66,79)],'82r':[(1,65,80,94),(2,6,82,35)],'82v':[(14,2,91,30),(18,66,98,94)],'83r':[(1,47,54,83)],'83v':[(24,13,94,42),(63,54,91,78)],'84r':[(3,1,91,27),(3,39,92,61),(3,64,52,96)],'84v':[(49,6,97,78)]}
if __name__=='__main__':
 a=Image.open('../phase535/ros.jpg')
 for k,t in R.items():save(a,t,k,(1570,1440))
 for f,ts in T.items():
  a=Image.open(src/f'{oid(f)}.jpg')
  for i,t in enumerate(ts):save(a,t,f+'abc'[i],(100,100))
 names=[f+'abc'[i] for f,ts in T.items() for i in range(len(ts))]
 for i in range(3):sheet(names[12*i:12*i+12],'s'+str(i),365,248,3)
 sheet(list(R),'r',280,210,4)
