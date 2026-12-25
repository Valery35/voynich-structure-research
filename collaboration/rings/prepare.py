from PIL import Image,ImageOps,ImageDraw,ImageFilter
import random,json
data=[(0,2000,1750,1500,950,1370),(4,2250,1770,950,350,940),(6,1250,1760,950,277,635),(7,1680,1740,950,278,635)]
random.Random(49211).shuffle(data)
rng=random.Random(3125)
key={}
for code,(i,x,y,s,r,R) in zip("ABCD",data):
 a=Image.open(str(i)+'.jpg').convert('L').crop((x-s,y-s,x+s,y+s))
 t=rng.randrange(360); mirror=rng.randrange(2)
 if mirror:a=a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 a=a.rotate(t,resample=Image.Resampling.BICUBIC)
 m=Image.new("L",a.size);d=ImageDraw.Draw(m)
 for k,c in [(R,255),(r,0)]:d.ellipse((s-k,s-k,s+k,s+k),fill=c)
 a=ImageOps.autocontrast(a,cutoff=(0.5,2),mask=m);a.paste(231,mask=ImageOps.invert(m))
 a.save(code+'.png');key[code]=[i,x,y,s,t,mirror]
json.dump(key,open('transform.json','w'))
