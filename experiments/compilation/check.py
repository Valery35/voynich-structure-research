"""Reproduce the narrow comparison cited in the compilation note (Python 3)."""
import re,sys,hashlib
from pathlib import Path
from collections import defaultdict
for name in ['IT2a','ZL3b']:
    src=Path(sys.argv[1])/(name+'-n.txt')
    print(name,hashlib.sha256(src.read_bytes()).hexdigest())
    a,b=defaultdict(list),defaultdict(list)
    for line in src.read_text().splitlines():
        if re.match(r'<f\w+>',line):
            meta=dict(re.findall(r'\$(.)=(\w)',line))
        match=re.match(r'<(f\w+)\.(\d+),.(..)> *(.*)',line)
        if not match:continue
        page,num,kind,raw=match.groups()
        addr=f'{page}.{num}'
        if addr in ['f84r.8','f84r.9','f84r.13','f81r.15','f108r.38']:print(addr,raw)
        if not kind.startswith('P'):continue
        if page=='f81r':index=a
        elif meta.get('Q')=='T' and meta.get('H')=='3':index=b
        else:continue
        tokens=re.sub('<[^>]*>','.',raw).strip('. ').split('.')
        for tri in zip(tokens,tokens[1:],tokens[2:]):
            if all(re.fullmatch('[a-z]+',x) for x in tri):index[tri].append(addr)
    for tri in sorted(a.keys()&b.keys()):print(' '.join(tri),a[tri],b[tri])
