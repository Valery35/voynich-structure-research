"""Rebuild the six comparisons from the archived Q13 0.3 tables."""
from pathlib import Path
import csv
root = Path(__file__).resolve().parent
def table(name):
    with (root.parent/'q13-v0.3'/'data'/(name+'.tsv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f,delimiter='\t'))
lines, words, patch = map(table, ['lines','words','patch'])
assert len({r['locus'] for r in lines}) == len(lines) == 917
assert sum(r['type'][1]=='L' for r in lines)==125
assert len(words)==6776
focus=[r for r in words if r['focus772']=='1']
assert len({r['locus'] for r in focus})==772 and len(focus)==6600
assert sum(int(r['raw_exact_VE']) for r in focus)==3928
assert [r['locus'] for r in patch]==['f75r.9']
changes=[r for r in lines if r['ZL']!=r['ASTRA_03']]
assert len(changes)==6
with (root/'comparisons.tsv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f, fieldnames=['locus','ZL','IT','ASTRA_03','OCR_spaced'], extrasaction='ignore',delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(changes)
print([r['locus'] for r in changes])
