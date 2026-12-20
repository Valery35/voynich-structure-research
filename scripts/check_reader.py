"""Check static reader links and preservation of the bilingual entry points."""
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urlsplit,unquote
from functools import lru_cache
import re
D=Path('docs')
@lru_cache(None)
def page(p):return BeautifulSoup(p.read_text(),'html.parser')
n=0
for s,root in [('.ru','ru'),('','index')]:
 names=[root]+[x+s for x in 'history report logic archive cards lexicon appendix overview share pavia literature evidence entries baths'.split()]
 book='seventh-spring'+s
 names.append(book)
 for name in names:
  f=D/(name+'.html')
  d=page(f)
  assert len(d.select('.mast'))==1 and len(d.select('[src="reader.js"]'))==1, f
  fiction=d.select('.mast a:not([lang])[href="literature'+s+'.html"]')
  assert len(fiction)==1 and fiction[0].get_text(strip=True)==('Апокрифы' if s else 'Apocrypha'), f
  assert fiction[0] == d.select_one('.mast .wrap > .apocrypha:not(.mobile)'), f
  assert (fiction[0].get('aria-current')=='page')==(name=='literature'+s), f
  langs=d.select('.mast .langs a')
  assert [a.get('lang') for a in langs]==['ru','en'], f
  assert [a['href'] for a in langs if a.get('aria-current')=='page']==[f.name], f
  for a in langs:
   target=D/a['href']
   assert page(target).html['lang']==a['lang'], (f,target,a['lang'])
  if name=='literature'+s:
   assert d.select_one(f'a[href="{book}.html"]')
  if name==book:
   assert len(d.select('article h2'))==7 and len(d.select('article h3'))==50
   ids=[a['id'] for a in d.select('article h2 a[id], article h3 a[id]')]
   edition='Вторая авторская редакция' if s else 'Second edition, revised by the author'
   assert edition in d.select_one('article').get_text(), f
   assert edition in page(D/('literature'+s+'.html')).get_text(), f
   expected=[]
   for part in range(1,8):
    expected.append(f'part-{part}')
    # Part One also contains an interlude.
    expected.extend(f'ch-{part}-{i}' for i in range(1,9 if part==1 else 8))
   assert ids==expected, f
   other='seventh-spring'+('' if s else '.ru')+'.html'
   assert d.select_one('.langs a:not([aria-current])')['href']==other
   assert d.select_one('link[rel=alternate]')['href']==other
   assert ids==[a['id'] for a in page(D/other).select('article h2 a[id], article h3 a[id]')]
  if name==root:
   assert len(d.select('.art img'))==6 and len(d.select('.tile'))==6
   assert len(d.select('[data-kind]'))==5
   assert all(d.find(id=i) for i in 'guide results lex520 water537 topics folio toggle'.split())
  if name=='history'+s:
   assert len(d.select('[data-pin]'))==len(d.select('details'))==7
  for a in d.select('[src],[href],[data-url]'):
   u=urlsplit(a.get('href') or a.get('src') or a.get('data-url',''))
   if u.scheme or u.netloc:continue
   p=f.parent/unquote(u.path) if u.path else f
   assert p.exists(),(name,p)
   if u.fragment and (name in [root,'history'+s,book] or p.name==book+'.html' or a.find_parent(class_='mast')):
    assert page(p).find(id=unquote(u.fragment)),(name,u)
   n+=1
print(n,'local references checked')
