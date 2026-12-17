"""Rebuild bilingual cards from the frozen ASTRA 377 and 378 editions."""
import base64,csv,json,re
from collections import Counter
from pathlib import Path
src=Path(__file__).resolve().parent
docs=src.parents[1]/'docs'
out=docs/'cards'
out.mkdir(exist_ok=True)
def table(p):
    with p.open() as f:return list(csv.reader(f,delimiter='\t'))
def degree(w):
    m=re.search(r'a(i{0,3})n$',w)
    return len(m[1])+1 if m else 0
def neighbors(words,key):
    return Counter((words[i-1] if i else '',words[i+1] if i+1<len(words) else '')
                   for i,w in enumerate(words) if w==key)
s=(docs/'atlas.html').read_text().split('const D=')[1]
cards,pos=json.JSONDecoder().raw_decode(s)
lines=json.JSONDecoder().raw_decode(s[pos+3:])[0]
notes={k:v for k,*v in table(src/'notes.tsv')}
captions=dict(table(src/'images.tsv'))
catalog={k:v for k,*v in table(docs.parent/'experiments/378/catalog.tsv')[1:]}
assert len(cards)==len(notes)==len(catalog)==30
for key,card in cards.items():
    addr,ru,en=notes[key]
    card['note']=[ru,en]
    card['focus']=addr
    assert addr in card['H']+card['Q']
    for img in card['images']:
        (out/(img['ref']+'.jpg')).write_bytes(base64.b64decode(img.pop('pic').split(',')[1]))
        img['desc']=[img['desc'],captions.pop(img['ref'])]
    assert set(catalog[key][0].split(','))=={i['ref'] for i in card['images']}
    for group in ['H','Q','E']:
        assert set(card[group])==set(catalog[key][7+['H','Q','E'].index(group)].split())
        for a in card[group]:
            assert all(key in x for x in lines[a][:2])
    pairs=[]
    for a in card['Q']:
        it,zl=lines[a][:2]
        for x,y in (neighbors(it,key)&neighbors(zl,key)).elements():
            pairs.append((a,x,y,degree(x),degree(y)))
    assert Counter(pairs)==Counter(map(tuple,card.pop('pairs')))
    counts=[sum(p[3:].count(i) for p in pairs) for i in range(1,5)]
    assert counts==card['counts']==list(map(int,catalog[key][3:7]))
    card['examples']=[p[:3] for p in pairs if any(p[3:])]
    assert card['related']
    for other,sets in card['related'].items():
        for group,refs in zip(['H','Q'],sets):
            assert set(refs)=={a.split('.')[0] for a in card[group]}&{a.split('.')[0] for a in cards[other][group]}
assert not captions
data={'cards':cards,'lines':{a:l[:5] for a,l in lines.items()}}
(out/'data.js').write_text('const ASTRA = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(cards),len(lines),sum(bool(c['examples']) for c in cards.values()))
