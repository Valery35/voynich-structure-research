"""ASTRA pre-discussion descriptive measurements. Python 3, numpy, opencv-python. Run alongside R.html, I.html."""
import numpy as np, cv2, base64, json, csv, re
from pathlib import Path
for t in 'RI':
 src=Path(t+'.html').read_text()
 data=json.loads(re.search('const data=(.*?),fields=',src).group(1))
 with open(t+'-metrics.csv','w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(['card']+(['dark_fraction','outer_dark','radial_variation'] if t=='R' else ['thickness_px','dark_fraction','local_contrast']))
  for k,s in data:
   a=cv2.imdecode(np.frombuffer(base64.b64decode(s),np.uint8),0).astype(float)
   y,x=np.indices(a.shape)
   if t=='R':
    r=np.hypot(x-47.5,y-47.5);z=np.arctan2(y-47.5,x-47.5)
    ink=a<125
    ring=(r>21)&(r<39)
    h=np.histogram(z[ink&ring],bins=36,range=(-np.pi,np.pi))[0]
    scores=[ink[r<39].mean(),ink[ring].mean(),h.std()/max(h.mean(),1)]
   else:
    area=a[36:128,41:363]
    bg=np.percentile(area,80);delta=bg-np.percentile(area,3)
    mask=(area<bg-max(25,delta*.65)).astype('uint8')
    d=cv2.distanceTransform(np.pad(mask,1),cv2.DIST_L2,5)
    scores=[2*d.max(),mask.mean(),delta]
   w.writerow([k]+[round(float(x),6) for x in scores])
