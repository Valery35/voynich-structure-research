from pathlib import Path
import urllib.request,hashlib
for s in (Path(__file__).resolve().parent/'model.sha256').read_text().splitlines():
 h,f=s.split()
 u='https://raw.githubusercontent.com/alxbouchard/voynich-research/816e49d80f5451d258511b551060feb070ea9d41/research/'+('2026-12-26-debuts-de-ligne/' if f=='debuts.py' else '2026-12-19-fabrication/')+f
 d=urllib.request.urlopen(u).read()
 if f=='REGLAGES6_A.json':d=d.rstrip()+b'\n'
 if hashlib.sha256(d).hexdigest()!=h:raise ValueError(f)
 Path(f).write_bytes(d)
