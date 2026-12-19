"""Rebuild reader-facing pages from bilingual sources and retained site layout."""
from pathlib import Path as P
import re,subprocess
from bs4 import BeautifulSoup
base='https://astra-voynich.burblingblock8.chatgpt.site/'
repo='https://github.com/Valery35/voynich-structure-research/'
def pandoc(m):
 return subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=m,text=True)
for lang,s,home in [('ru','.ru','ru'),('en','','index')]:
 ru=lang=='ru'
 def t(a,b):return a if ru else b
 def a(k,txt,anchor=''):return f'<a href="{k}{s}.html{anchor}">{txt}</a>'
 def read(k):return P(f'scripts/layout/{k}.{lang}.in').read_text()
 def write(k,h):
  nav=''.join(a(k,z) for k,z in zip(['lexicon','overview','logic','report','literature'],t(['Словарь','Книга','Логика','Отчет','Литература'],['Dictionary','Book','Logic','Report','Fiction'])))
  h=re.sub('<nav>.*?</nav>',lambda m:'<nav>'+nav+'</nav>',h,count=1,flags=re.S)
  P('docs/'+((home if k=='home' else k+s))+'.html').write_text(h)
 lead=P(f'scripts/lead.{lang}.txt').read_text()
 summary=pandoc(P(f'scripts/summary.{lang}.md').read_text())
 h=read('home')
 start=h.index('</h1>')+5;end=h.index('<figure>',start)
 h=h[:start]+f'<p>{lead}</p><div class="actions"><a class="button" href="lexicon{s}.html">{t("Словарь","Dictionary")} →</a><a class="textlink" href="report{s}.html#results">{t("Результаты","Results")} →</a></div></div>'+h[end:]
 h=re.sub(r'<meta name="description" content="[^"]+">',f'<meta name="description" content="{lead}">',h)
 m=h.index('</figure></section>')+len('</figure></section>')
 n=h.index('<section class="case"',m)
 text=t('Как проверить слово','How to check a word')
 desc=t('Выберите форму в словаре, затем раздел, писца и группу Currier. Для каждой выборки видны согласованные и спорные чтения с адресами.','Choose a form, subject, hand and Currier variety. Each selection lists agreed and disputed readings by address.')
 cards=''.join(f'<a href="lexicon{s}.html?word={w}#desk573"><strong>{w}</strong><span>{v}</span><small>{x}</small></a>' for w,v,x in [('cpheor','4 / 4',t('Три раздела','Three sections')),('cheody','81 / 88','f89r2 · f103v'),('sheol','93 / 114','f89v2 · f104v')])
 resources=' · '.join(a(k,v) for k,v in zip(['overview','baths','cards','entries','logic','evidence'],t(['Обзор книги','Купальни','30 объектов','148 записей','Логика','Проверки по темам'],['Manuscript guide','Baths','30 objects','148 entries','Logic','Evidence by topic'])))
 summary=summary.replace('</table>', '</table></div><p id="water537">'+resources+'</p>').replace('<table','<div class="scroll"><table').replace('</h2>', '</h2>',1)
 sep=summary.index('<h2',summary.index('</h2>'))
 summary=summary[:sep]+'<div id="results"></div>'+summary[sep:]
 h=h[:m]+f'''<div class="edition" id="guide"><section id="lex520"><h2>{text}</h2><p>{desc}</p><div class="trio">{cards}</div><small>{t("Совпавшие адреса ZL и IT / все адреса хотя бы с одним таким чтением","Agreed loci in ZL and IT / all loci with this reading in either transcription")}</small></section>
{summary}<p>{a("report",t("Научный отчет","Research report"),"#results")} · {a("lexicon",t("Язык и f58","Language and f58"),"#language573")} · {a("literature",t("Художественная часть","Fiction"))}</p>
<details><summary>{t("Данные, авторство и архив","Data, credits and archive")}</summary><p>{a("archive",t("Архив 1–421","Archive 1–421"))} · {a("evidence",t("Тематические исследования","Studies by theme"))} · {a("500","Bouchard")} · {a("503","shey … chedy")} · {a("share",t("Тексты для публикаций","Social posts"))} · <a href="{repo}blob/main/AUTHORS.md">Valery35 / AI</a></p></details></div>
<details class="examples"><summary>{t("Четыре интерактивные проверки","Four interactive tests")}</summary>'''+h[n:h.index('<section class="tools"',n)]+'</details>'+h[h.index('</main>',n):]
 h=h.replace('</head>','<link rel="stylesheet" href="edition.css"></head>').replace('</body>',"""<script>if(location.hash==='#folio'){document.querySelector('.examples').open=true;document.getElementById('folio').scrollIntoView()}</script></body>""")
 write('home',h)
 for k,src in [('report',f'research/{lang}/astra-1.md'),('logic',f'research/{lang}/logic.md'),('literature',f'stories/README{s}.md')]:
  h=read(k);md=P(src).read_text()
  if k=='report':
   results=md.split('## '+t('Результаты','Results')+'\n',1)[1].split('<a id="boundaries">')[0]
   h=h.replace('<a id="findings"></a>','').replace('<li><a href="#boundaries">',f'<li><a href="#results">{t("Результаты","Results")}</a></li>\n<li><a href="#boundaries">')
   h=h.replace('<a id="results"></a>',f'<a id="findings"></a><h2 id="results">{t("Результаты","Results")}</h2>'+pandoc(results).replace(base,''))
  if k=='logic':
   results=md.split('## '+t('Результаты','Results')+'\n',1)[1].split('## f96r')[0]
   parts=[]
   for name in ['water537','fields503','ideas467']:
    x=re.search('<section id="'+name+'">.*?</section>',h,re.S)[0]
    h=h.replace(x,'');parts.append(x)
   h=h.replace('<h2 id="f96r">',f'<h2 id="results">{t("Результаты","Results")}</h2>'+pandoc(results).replace(base,'')+'<h2 id="f96r">')
   h=h.replace('</h1>','</h1><p>'+a('lexicon',t('Словарь','Dictionary'))+' · <a href="#results">'+t('Результаты','Results')+'</a> · <a href="#f96r">f96r</a> · '+a('entries',t('148 записей','148 entries'))+'</p>',1)
   h=h.replace('<h2 id="01-',parts[1]+parts[0]+'<h2 id="01-').replace('<a id="rudolf">',parts[2]+'<a id="rudolf">')
   h=re.sub(r'<p id="lex520".*?</p>','<a id="lex520"></a>',h,flags=re.S)
  if k=='literature':
   body=pandoc('\n'.join(md.splitlines()[3:])).replace(base,'')
   for path,to in [('startup','startup'),('contract','matteo'),('first-reading','story'),('play','play')]:body=body.replace(path+s+'.md',to+s+'.html')
   for path,to in [('logic','logic'),('astra-1','report')]:body=body.replace('../research/'+lang+'/'+path+'.md',to+s+'.html')
   h=h[:h.index('</h1>')+5]+body+h[h.index('</article>'):]
  write(k,h)
 h=read('play')
 h=re.sub(r'<a class="button" href="literature[^"]+#film">.*?</a>',a('literature',t('К началу рассказа','Back to the story')),h)
 write('play',h)
 write('lexicon',P('docs/lexicon'+s+'.html').read_text())
