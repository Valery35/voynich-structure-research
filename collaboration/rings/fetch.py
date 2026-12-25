import requests,os,hashlib
from PIL import Image
for i in [0,4,6,7]:
 f=f'{i}.jpg'
 if not os.path.exists(f):
  r=requests.get(f'https://collections.library.yale.edu/iiif/2/100620{i}/full/full/0/default.jpg',timeout=80);r.raise_for_status();open(f,'wb').write(r.content)
 print(f,Image.open(f).size,hashlib.sha256(open(f,'rb').read()).hexdigest())
