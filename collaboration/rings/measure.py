from review import *
from open import box
import csv,random,statistics
rnd=random.Random(23601)
def write(path,rows):
 with open(path+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def calc(source):
 rows=[]; coords={}
 for l in open(source):
  n,status,*_=l.split();n=int(n);name=order[n-1][0];k=name[0]
  i,x,y,w,h=box[k]
  p=pts(l)
  a,b,c,*z=[(back(n,t) if source=='points' else (x+t[0],y+t[1])) if t else None for t in (p or [None]*3)]
  if a:coords[n]=(a,b,c)
  rows.append(dict(card=n,window=name,image=1006200+i,status=status,
   shoulder=a,hand=b,star=c,reach=round(math.dist(a,b),1) if a else None,gap=round(math.dist(b,c),1) if b else None,
   angle=round(math.degrees(math.acos(max(-1,min(1,(math.dist(a,b)**2+math.dist(a,c)**2-math.dist(b,c)**2)/(2*math.dist(a,b)*math.dist(a,c)))))),1) if a else None,candidate=z or None,path=round(sum(map(math.dist,z,z[1:])),1) if z else None,chord=round(math.dist(z[0],z[-1]),1) if z else None))
 for r in rows:
  name=r['window'];k=name[0];g=sorted([t for t in rows if t['window'][0]==k and t['reach']],key=lambda t:int(t['window'][1:]))
  for m in ['reach','gap']:
   r[m+'_rank']=1+sum(t[m]>r[m] for t in g) if r['reach'] else None
  r['valid']=len(g)
  for direction,s in [(-1,'prev'),(1,'next')]:
   v=g[(g.index(r)+direction)%len(g)] if r['reach'] else None
   if v and source=='audit' and abs(int(name[1:])-int(v['window'][1:]))!=1:v=None
   r[s]=v['card'] if v else None
   for m in ['reach','gap']:r[s+'_'+m+'_delta']=round(r[m]-v[m],1) if v else None
  r['rank05']=r['rank95']=None
  if r['reach']:
   def sample(t):
    err=5*dict(A=.8,B=.96,C=.52,D=.8)[k]*tr[k][3]/480 if source=='points' else 10
    return math.dist(*[[i+rnd.uniform(-err,err) for i in p] for p in coords[t['card']][:2]])
   ranks=[]
   for _ in range(1000):
    v=sample(r);ranks.append(1+sum(sample(t)>v for t in g if t!=r))
   r['rank05'],r['rank95']=sorted(ranks)[49],sorted(ranks)[949]
 write(source,rows)
 return rows
if __name__=='__main__':
 raw=calc('points');audit=calc('audit')
 for k,(i,x,y,w,h) in box.items():
  pic=Image.open(str(i)+'.jpg').crop((x,y,x+w,y+h));d=ImageDraw.Draw(pic)
  for t in audit:
   if t['window'][0]!=k:continue
   n=t['card'];r=raw[n-1]
   print(n,*(r[m] for m in ['reach','gap','reach_rank','valid','rank05','rank95','prev','next']),':',*(t[m] for m in ['reach','gap','path','chord','reach_rank','rank05','rank95']))
   for m,color in zip(('shoulder','hand','star'),('red','blue','darkorange')):
    u,v=t[m];u-=x;v-=y
    d.ellipse((u-8,v-8,u+8,v+8),outline=color,width=3)
    if m=='shoulder':d.text((u-24,v-32),str(n),'black',font=ImageFont.truetype('DejaVuSans.ttf',20),stroke_width=2,stroke_fill='white')
   if t['candidate']:d.line([(u-x,v-y) for u,v in t['candidate']],fill='teal',width=2)
  pic.save('audit-'+k+'.jpg',quality=90)
