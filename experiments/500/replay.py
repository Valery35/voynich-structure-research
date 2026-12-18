"""Reproduce the two tests in an isolated temporary directory."""
from pathlib import Path
import os,tempfile,hashlib,sys,subprocess,urllib.request,shutil
src=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as folder:
 tmp=Path(folder)
 for f in ('model.sha256','retrieve.py','experiment.py','six.py','data.py','check.py'):
  shutil.copy(src/f,tmp/f)
 (tmp/'inputs').mkdir()
 for line in (src/'inputs.sha256').read_text().splitlines():
  sha,name=line.split()
  local=Path(os.environ.get('ASTRA_INPUTS',src/'inputs'))/Path(name).name
  request=urllib.request.Request('https://www.voynich.nu/data/'+Path(name).name,headers={'User-Agent':'ASTRA-500 replication (github.com/Valery35/voynich-structure-research)'})
  data=local.read_bytes() if local.exists() else urllib.request.urlopen(request).read()
  if hashlib.sha256(data).hexdigest()!=sha:raise ValueError('Input changed: '+name)
  (tmp/name).write_bytes(data)
 for f in ('retrieve.py','check.py','experiment.py','six.py'):
  subprocess.run([sys.executable,f],cwd=tmp,check=True)
 for f in src.glob('*.csv'):
  if f.read_bytes().replace(b'\r\n',b'\n')!=(tmp/f.name).read_bytes().replace(b'\r\n',b'\n'):raise ValueError(f.name)
 print('All CSV files reproduced.')
