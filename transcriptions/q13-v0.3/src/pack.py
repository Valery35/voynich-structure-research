from positions import *
from pathlib import Path
import pickle,hashlib,io,base64,csv,shutil
from PIL import Image
D=Path('../ASTRA-XIII-03');F=D/'data';old=Path('../ASTRA-XIII')
def save(n,h,r):
 with open(F/(n+'.tsv'),'w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter='\t').writerows([h.split()]+r)
def hashf(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def address(k):return 'f%s.%s'%k
def revised(k):
 a=astra(k)
 if k==('75r',9):a=a.replace('.checkhy.','.sheckhy.')
 return a
def visible(s):
 # project 1st alternatives and retain a back pointer to raw offsets
 c=list(s)
 for m in re.finditer(r'<[^>]*>|@\d+;|\[[^\]:]*(:[^\]]*)\]',s):
  x,y=m.span(1) if m[1] else m.span();c[x:y]=[' ']*(y-x)
 return [(j,v) for j,v in enumerate(c) if v in abc[1:] or v=='?']
def pairs(s,t):
 n,m=len(s),len(t);A=[list(range(m+1))]
 for i,c in enumerate(s):
  R=[i+1];P=A[-1]
  for j,d in enumerate(t):R.append(min(P[j]+(c!=d),P[j+1]+1,R[j]+1))
  A.append(R)
 a=[];i,j=n,m
 while i or j:
  if i and j and A[i][j]==A[i-1][j-1]+(s[i-1]!=t[j-1]):a.append((i-1,j-1));i-=1;j-=1
  elif i and A[i][j]==A[i-1][j]+1:a.append((i-1,None));i-=1
  else:a.append((None,j-1));j-=1
 return a[::-1]
def addr_words():
 L=pickle.load(open('work/marks','rb'));sd={(k,j,l):(n,x,r,d) for n,(k,j,l,w,b,x,r,d) in enumerate(L)}
 notes={31:'separate short hook / отдельный крючок',92:'hook under long stroke',135:'drawing interrupts group',488:'descender from above / штрих сверху',512:'no cap at this position',599:'vertical hook',606:'touching the bar',718:'short dark tick',777:'open loop',1022:'special form',1037:'strokes overlap',1119:'small loop',1168:'arch below long stroke',1244:'unclear, abrasion',1372:'dark drop',1519:'short upright',1641:'loop',1739:'faint arch',1779:'hook',1793:'special form',1830:'hook',1876:'faint ink',1946:'high arch',2240:'loop',2342:'alternative in ZL',2373:'below tall sign',2464:'near descender',1773:'ZL records s above e',1959:'s after ch',692:'descending stroke from line above',1613:'descending stroke from above'}
 out=[];words=[];chars=[];marks=[];metrics=[];detail=[];source=[];pics={};M0=[]
 for p,url in u.items():
  im=Image.open(p+'.jpg');width,height=im.size
  pics[p]=base64.b64encode(Path(p+'.jpg').read_bytes()).decode()
  raw=json.load(open('work/'+p+'.ocr'));P=np.load('work/'+p+'.probs.npy');M=np.loadtxt('work/'+p+'.match')
  linked=exact(p)
  for k in [k for k in Z if k[0]==p]:
   id=address(k);v=revised(k);t,z=Z[k];it=I[k][1];rec=[id,t,v,z,it,[],[],notes0(k),0]
   if k not in linked:
    B=[round(x*y/1000) for x,y in zip(boxes[k],im.size*2)];rec[6]=B;out.append(rec);continue
   oldcheck=k in extras or k in targets
   visible0=visible(v);S=''.join(c for _,c in visible0);T='';R='';rinfo=[];tinfo=[];diff=0
   for j,w,b in linked[k]:
    x,y,a,bb=b;s=raw[j];X,conf=coords(w,P[j],b);rawx,rawcf=coords(s,P[j],b) if s else ([],[])
    rinfo.extend([(j,l,rawx[l]) for l in range(len(s))]);tinfo.extend([(j,l,X[l]) for l in range(len(w))])
    T+=w;R+=s
    W=[j,b,s,w,[],[]];rec[5].append(W)
    words.append([id,j,*b,s,w,round(M[j,0],3),int(s==w),int(not oldcheck)])
    for m in re.finditer('[cs]h',w):
     l=m.start();num,f,g,d=sd[k,j,l];cx=(f+g)//2
     note=notes.get(num,'')
     clash=(d>0)!=(w[l]=='s')
     crop=[max(0,cx-65),max(0,y-18),min(width,cx+65),min(height,bb+12)]
     W[4].append([num,w[l:l+2],cx,round(d,2),note])
     marks.append([num,id,j,l,w,w[l:l+2],*crop,round(d,2),int(clash),note])
   corners=np.array([q[1] for q in rec[5]]);rec[6]=[int(corners[:,0].min()),int(corners[:,1].min()),int(corners[:,2].max()),int(corners[:,3].max())]
   vw={a:b for a,b in pairs(S,T) if a is not None};byword={q[0]:q for q in rec[5]}
   for a,b in pairs(S,R):
    vj=vw.get(a);wj,wl,wx=tinfo[vj] if vj is not None else ('','','')
    rj,rl,rx=rinfo[b] if b is not None else ('','','')
    pos,c=visible0[a] if a is not None else ('','')
    rc=R[b] if b is not None else ''
    how='same' if c==rc else ('extra_OCR' if not c else 'missing_OCR' if not rc else 'different')
    if how!='same':diff+=1
    if wj!='':byword[wj][5].append([pos,c,rc,wx])
    chars.append([id,pos,c,rc,how,wj,wl,wx,rj,rl,rx,int(not oldcheck)])
   rec[8]=diff;out.append(rec)
   if not oldcheck:M0.append((len(S),len(R),diff))
  source.append([p,url,hashf(p+'.jpg'),hashf('ve/'+p+'.json'),hashf('ve/'+p+'.jpg'),im.width,im.height,len(linked),sum(map(len,linked.values()))])
 save('words','locus VE_index0 x0 y0 x1 y1 raw_OCR VE_reference NCC raw_exact_VE focus772',words)
 save('characters','locus offset0_ASTRA ASTRA raw_OCR state VE_index0 VE_letter0 x_est OCR_index0 OCR_letter0 OCR_x_est focus772',chars)
 save('caps','id locus VE_index0 VE_letter0 VE_word VE_pair x0 y0 x1 y1 log_ratio_sh_ch disagrees_VE note',marks)
 save('sources','page Yale_url Yale_sha256 VE_json_sha256 VE_jpg_sha256 width height P words',source)
 save('lines','locus type ASTRA_03 ZL IT OCR_spaced x0 y0 x1 y1 edit_distance review note',[[r[0],r[1],*r[2:5],'.'.join(w[2] or '?' for w in r[5]),*r[6],r[8] if r[5] else '',('prior_L' if not r[5] else 'prior_P+OCR' if r[0] in checked else 'OCR+targeted' if r[0] in more else 'OCR'),r[7]] for r in out])
 save('patch','locus ASTRA_02 ASTRA_03 note',[[address(k),astra(k),revised(k),notes0(k)] for k in Z if astra(k)!=revised(k)])
 print(len(out),len(words),len(chars),len(marks),len(M0),np.sum(M0,axis=0),sum(m[2]==0 for m in M0),sum(x[-2] for x in marks))
 print('states',C.Counter(r[4] for r in chars if r[-1]),'focus caps',sum(r[1] not in checked for r in marks))
 assert len(M0)==772 and len(out)==917 and len(words)==6776 and len(marks)==2563
 data=json.dumps([out,pics],ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
 if Path('desk.html').exists():(D/'Reader.html').write_text(Path('desk.html').read_text().replace('##DATA##',data).replace('##OLD##',json.dumps(sorted(checked))).replace('##URLS##',json.dumps(u)))
checked={address(k) for k in list(targets)+list(extras)}
special={('75r',9):'Предложение ASTRA · checkhy → sheckhy. Короткий штрих отдельно от верхней строки. / Proposed reading, short detached hook.',('76r',54):'Вертикаль идёт от q выше. Сохраняем chdol. / Descender from above.',('81v',13):'В ZL отдельно отмечен знак над e. / ZL notes s above e.',('82v',7):'После ch виден s, сохраняем chsdy. / Retain chsdy.',('79r',32):'След у сгиба, shey под вопросом. / Possible abrasion.'}
more={address(k) for k in special}
def notes0(k):
 if k in special:return special[k]
 if k in targets:return targets[k][3]
 if k in extras:return extras[k][2]
 return notes.get(k,'') if k not in blocks else ''
if __name__=='__main__':
 t=(old/'ASTRA-Q13.txt').read_text().replace('ASTRA 0.2','ASTRA 0.3 candidate')
 for k in Z:
  if revised(k)!=astra(k):
   assert t.count(astra(k))==1;t=t.replace(astra(k),revised(k))
 (D/'ASTRA-Q13-0.3.txt').write_text(t)
 assert read(D/'ASTRA-Q13-0.3.txt')=={k:(Z[k][0],revised(k)) for k in Z}
 addr_words()
