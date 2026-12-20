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
 if s: names.append('seventh-spring.ru')
 for name in names:
  f=D/(name+'.html')
  d=page(f)
  assert len(d.select('.mast'))==1 and len(d.select('[src="reader.js"]'))==1, f
  langs=d.select('.mast .langs a')
  assert [a.get('lang') for a in langs]==['ru','en'], f
  assert [a['href'] for a in langs if a.get('aria-current')=='page']==[f.name], f
  for a in langs:
   target=D/a['href']
   assert page(target).html['lang']==a['lang'], (f,target,a['lang'])
  if name=='literature'+s:
   assert d.select_one('a[href="seventh-spring.ru.html"]')
  if name=='seventh-spring.ru':
   assert len(d.select('article h2'))==4 and len(d.select('article h3'))==29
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
   if u.fragment and (name in [root,'history'+s,'seventh-spring.ru'] or p.name=='seventh-spring.ru.html' or a.find_parent(class_='mast')):
    assert page(p).find(id=unquote(u.fragment)),(name,u)
   n+=1
print(n,'local references checked')
