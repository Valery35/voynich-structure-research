"""Recount the published tables, without rerunning the original experiment."""
from collections import Counter, defaultdict
from pathlib import Path
import csv

data = Path(__file__).resolve().parents[1] / 'reading-evidence'

def read(name):
    with (data / (name+'.tsv')).open(encoding='utf-8-sig') as file:
        return list(csv.DictReader(file,delimiter='\t'))

def key(r):
    return r['herbal'],r['star']

audit=read('audit101')
pairs=set(map(key,audit))
assert len(pairs)==len(audit)==101
assert sum(int(r['both']) for r in audit)==30
assert len(read('stars'))==324
for name,total in [('omitLine',888),('dropword',392)]:
    rows=read(name)
    assert len(rows)==total
    scores=defaultdict(list)
    for r in rows:
        scores[key(r)].append(int(r['mutual']))
    assert set(scores)==pairs
    kept={k:len(v) for k,v in scores.items() if all(v)}
    print(name,kept)
    assert set(kept)=={('f90v1.7-11','f105r#4')}

dist=Counter(int(r['pairs']) for r in read('rotation'))
n=sum(dist.values())
tail=sum(v for k,v in dist.items() if k>=len(pairs))
assert (n,tail)==(999,147)
print('mean',sum(k*v for k,v in dist.items())/n,'tail',tail,'corrected p',(tail+1)/(n+1))
