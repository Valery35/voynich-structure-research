"""Verify the six proposed indices against the archived IT and ZL lines."""
from pathlib import Path
import re
root = Path(__file__).resolve().parent
for tag, col in [('IT', 3), ('ZL', 4)]:
    lines = {}
    for line in (root / (tag+'.txt')).read_text().splitlines():
        address, body = line.split(maxsplit=1)
        lines[address[1:].split(',')[0]] = re.sub('<[^>]*>', '.', body).split('.')
    values = []
    for n in range(1,14):
        for word in lines[f'f96r.{n}']:
            match = re.search('a(i{0,3})n$', word)
            if match:
                values.append((str(n),word,('I','II','III','IV')[len(match[1])]))
    assert len(values)==6
    for lang in ['ru','en']:
        doc=(root.parents[1]/'research'/lang/'logic.md').read_text()
        rows=doc.split('<!-- degrees -->')[1].strip().split('\n\n')[0].splitlines()[2:]
        table=[]
        for row in rows:
            cells = [part.strip() for part in row.split('|')]
            table.append((cells[1],*cells[col].replace(chr(96),'').split()))
        assert table==values, (tag,lang,values)
    for addr,pair in [('f96r.5','qokeol okol'),('f100v.17','qokeol okol'),
                      ('f96r.6','chol cholody'),('f100r.26','chol cholody'),
                      ('f104v.27','sheol sheol sheol'),('f105v.16','aiin cpheor aiin')]:
        assert pair in ' '.join(lines[addr])
    seq=lines['f105v.16']
    assert seq.index('daiin')<seq.index('cpheor')<seq.index('chodaiin')
    assert sum(w.endswith('aiin') for w in seq)==5
    print(tag, values)
