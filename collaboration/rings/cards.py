from PIL import Image,ImageDraw,ImageFilter
import random,json
centers=dict(A=[(520,244),(595,284),(674,393),(691,537),(596,657),(451,707),(290,607),(242,448),(307,310),(426,257)],D=[(486,241),(619,261),(695,350),(726,489),(601,692),(441,676),(327,648),(243,508),(276,359),(358,277)],B=[(575,123),(750,205),(813,323),(838,467),(740,660),(539,785),(362,775),(171,686),(112,502),(134,283),(303,142),(436,106)],C=[(538,105),(678,153),(785,248),(847,379),(865,478),(854,581),(792,679),(760,749),(712,797),(629,830),(532,861),(431,857),(282,804),(174,688),(121,567),(95,410),(148,274),(270,164),(403,116)])
images={k:Image.open(k+'.png') for k in centers}
cards=[(k+str(j+1),x,y) for k,l in centers.items() for j,(x,y) in enumerate(l)]
random.Random(592136).shuffle(cards)
for n,(id,x,y) in enumerate(cards):
 k=id[0];a=images[k];s=a.width/960
 h={'A':80,'D':80,'B':96,'C':52}[k]
 crop=a
 crop=crop.transform((200,200),Image.Transform.EXTENT,tuple(v*s for v in (x-h,y-h,x+h,y+h)),Image.Resampling.BICUBIC)
 crop=crop.filter(ImageFilter.MedianFilter(3)) if k=="B" else crop
 m=Image.new('L',(200,200));ImageDraw.Draw(m).ellipse((2,2,198,198),fill=255)
 for line in open("mask"):
  name,*z=line.split()
  if name==id:ImageDraw.Draw(m).rectangle(list(map(int,z)),fill=0)
 crop.paste(231,mask=Image.eval(m,lambda x:255-x))
 crop=crop.rotate(90*(n%4))
 if n%12==0:b=Image.new('RGB',(840,648),'white')
 u=n%4*210;v=n//4%3*216;b.paste(crop,(u,v+16))
 d=ImageDraw.Draw(b,'RGBA');d.text((u,v),str(n+1),fill='red')
 for z in range(25,200,25):
  d.line((u+z,v+16,u+z,v+216),(0,128,188,100 if z%50==0 else 47))
  d.line((u,v+z+16,u+200,v+z+16),(0,128,188,100 if z%50==0 else 47))
 if n%12==11 or n==len(cards)-1:b.save('blind%d.png'%(1+n//12))
json.dump(cards,open('order.json','w'))
