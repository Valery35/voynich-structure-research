from pathlib import Path
import hashlib,csv
for line in Path('checksums').read_text().splitlines():
    digest,file=line.split()
    data=Path(file).read_bytes().replace(b'\r\n',b'\n')
    assert hashlib.sha256(data).hexdigest()==digest,file
rows=list(csv.DictReader(open('catalog.tsv'),delimiter='\t'))
assert len(rows)==30 and sum(len(r['Lf'].split(',')) for r in rows)==33
assert sorted(r['EVA'] for r in rows if not int(r['Q20']))==['okos','otaldy']
assert [sum(int(r[k]) for r in rows) for k in ('I','II','III','IV')]==[0,33,67,1]
print('OK · 30 labels · 28 in Q20')
