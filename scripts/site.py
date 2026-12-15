"""Rebuild both static editions from the checked-in bilingual research and fiction."""
from pathlib import Path
import os,subprocess,re,html
os.chdir(Path(__file__).resolve().parents[1])
base='https://github.com/Valery35/voynich-structure-research'
home='https://valery35.github.io/voynich-structure-research/'
for ru in [False,True]:
 def tr(en,rus):return rus if ru else en
 lang=tr('en','ru')
 def file(i,other=False):
  rus=ru!=other
  return (('ru' if rus else 'index') if i=='home' else i+('.ru' if rus else ''))+'.html'
 root=file('home')
 links={'report':tr('Hypothesis','Гипотеза'),'archive':tr('Research','Этапы'),'startup':tr('Stories','Рассказы')}
 def render(i,title,body):
  desc=tr('A workshop hypothesis, 264 research stages and the two words we missed on folio 17v.','Гипотеза мастерской, 264 этапа исследования и два слова, которые мы пропустили на листе 17v.')
  nav=''.join(f'<a href="{file(k)}" {"aria-current=page" if k==i else ""}>{v}</a>' for k,v in links.items())
  brand=f'<a class="brand" href="{root}"><img width="40" height="40" src="mark.svg" alt="">ASTRA</a>'
  out=f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · ASTRA</title><link rel="icon" href="mark.svg"><meta name="description" content="{desc}"><meta property="og:title" content="{title} · ASTRA"><meta property="og:description" content="{desc}"><meta property="og:image" content="{home}cover.png"><meta name="twitter:card" content="summary_large_image"><link rel="alternate" hreflang="{tr('ru','en')}" href="{file(i,True)}"><link rel="stylesheet" href="style.css"></head>
<body><header>{brand}<nav>{nav}</nav><div class="langs"><a {"aria-current=page" if not ru else ""} href="{file(i,ru)}">EN</a> / <a {"aria-current=page" if ru else ""} href="{file(i,not ru)}">RU</a></div><a class="git" href="{base}">GitHub →</a></header>
<main>{body}</main>
<footer>{brand}<span>Valery35 · <a href="{base}/blob/main/AUTHORS.md">{tr('Credits & AI assistance','Авторство и участие ИИ')}</a></span><a href="{base}/blob/main/data/README.md">{tr('Sources','Источники')} →</a><a href="{base}/releases/tag/v1.0.3">v1.0.3 →</a><a href="https://doi.org/10.5281/zenodo.25253520">DOI 10.5281/zenodo.25253520</a></footer>
<script src="site.js"></script></body></html>"""
  Path('docs/'+file(i)).write_text(out)
 render('home','600 years of debugging',f"""
<section class="hero"><div class="intro"><div class="eyebrow"><i></i>{tr('The Voynich manuscript','Рукопись Войнича')} &nbsp; / &nbsp; MS 408</div>
<h1 lang="en">600 years<br><em>of debugging</em></h1>
<p>{tr('The Voynich manuscript. The first IT project in history to outlive its developers, its client and six centuries of attempts to make sense of the documentation.', 'Рукопись Войнича. Первый в истории IT-проект, переживший разработчиков, заказчика и шестьсот лет попыток разобраться в документации.')}</p>
<p><em>{tr('And punched cards hadn’t even been invented yet.', 'А ведь тогда даже перфокарт ещё не было.')}</em></p>
<div class="actions"><a class="button" href="{file('report')}">{tr('Explore the hypothesis','Читать гипотезу')} <span>→</span></a><a class="textlink" href="#folio">{tr('Try the experiment','Проверить самим')} ↓</a></div></div>
<figure><img src="herb.svg" alt="{tr('An imaginary flowering plant in an astronomical dial','Вымышленное растение в астрономическом круге')}"><figcaption>Fig. 01 &nbsp; · &nbsp; {tr('ASTRA botanical emblem','Ботаническая эмблема ASTRA')}</figcaption></figure></section>
<div class="strip">""" + ''.join(f'<a href="{file(k)}"><b>{n}</b>{t}<span>→</span></a>' for k,n,t in [('archive',264,tr('Research stages','Этапа исследования')),('report',5,tr('Scribal hands','Писцов')),('report',2,tr('Transcriptions','Транскрипции')),('story',1,tr('Unsolved mystery','Неразгаданная тайна'))])+ f"""</div>
<section class="case" id="folio"><div><div class="eyebrow">ASTRA 261 &nbsp; / &nbsp; f17v</div><h2>{tr('The two words we missed','Два слова, которые мы пропустили')}</h2>
<p>{tr('Every pair had the same count of i signs. Our rule required a word on the left. What happens when we include the two line starters, qoain and dain?','Во всех парах совпало число знаков i. По нашему правилу слева должно было стоять слово. Что изменится, если вернуть два слова в начале строк, qoain и dain?')}</p>
<a class="textlink" href="{base}/blob/main/research/archive/S261.txt">{tr('Read the audit (RU)','Разбор ошибки')} →</a></div>
<div class="demo"><div class="eyebrow">ZL &nbsp; · &nbsp; {tr('Matching pairs','Совпадения в парах')}</div><output aria-live="polite">82 / 82</output><div class="meter"></div><label><input id="toggle" type="checkbox">{tr('Include line starts','Учесть начало строк')}</label>
<small>{tr('Switch between two published counts. Pairs share words. No numerical meaning has been established.','Переключатель показывает два опубликованных подсчёта. Пары имеют общие слова. Числовой смысл знаков не установлен.')}</small></div></section>
<section class="quote"><div class="eyebrow">{tr('Nine chapters · Bologna, 1423','Девять глав · Болонья, 1423')}</div><blockquote>{tr('“The patron wanted the book finished by Easter. Nobody mentioned that someone would have to read it.”','«Заказчик требовал закончить книгу к Пасхе. Никто не уточнил, что её ещё придётся читать».')}</blockquote><a class="textlink" href="essay/ASTRA.html#{lang}">{tr('We write for food. Since 1423 · Take the exam','Пишем за еду. С 1423 года · Сдать экзамен')} →</a><br><a class="textlink" href="{file('startup')}">{tr('The story of a startup','История одного стартапа')} →</a><br><a class="textlink" href="{file('play')}">{tr('Much Ado About Nothing · A play','Много шума из ничего · Пьеса')} →</a><br><a class="textlink" href="{file('story')}">{tr('We read the Voynich manuscript','Мы прочитали рукопись Войнича')} →</a></section>
<section class="tools"><h2>{tr('Open the research notebook','Исследовательский журнал')}</h2><p>{tr('ASTRA tests how a shared set of instructions could produce variations across scribes. No translation has been verified.','ASTRA проверяет, как общая инструкция могла привести к разным написаниям у писцов. Подтверждённого перевода пока нет.')}</p><div class="actions"><a class="button" href="{file('archive')}">{tr('Search 264 stages','Поиск по 264 этапам')} →</a><a class="textlink" href="{base}/tree/main/experiments/264">{tr('Build the atlas & database','Собрать атлас и базу')} →</a></div></section>""")
 src=Path('research/'+lang+'/stages.md').read_text()
 items=re.findall(r'^\| \[(\d+)\]\((.*?)\) \| (.*?) \|$',src,re.M)
 assert len(items)==264
 render('archive',links['archive'],f"""<article class="archive"><div class="eyebrow">ASTRA 1.0 / 001–264</div><h1>{tr('Research index','Реестр исследований')}</h1><p>{tr('Search summaries by keyword or stage number. Each result links to a Russian research note.','Поиск по номеру этапа или словам в выводах. Каждая строка открывает архивный отчёт.')}</p><div class="search"><input type="search" aria-label="{tr('Search','Поиск')}" placeholder="{tr('Try 261, aiin, line…','Например, 261, aiin, строка…')}"><output aria-live="polite">264 / 264</output></div>"""+''.join(f'<a class="row" href="{base}/blob/main/{os.path.normpath("research/"+lang+"/"+url)}"><b>{int(n):03}</b><span>{html.escape(s)}</span>→</a>' for n,url,s in items)+'</article>')
 paths={'play':Path('stories/play'+tr('','.ru')+'.md'),'startup':Path('stories/startup'+tr('','.ru')+'.md'),'report':Path('research/'+lang+'/astra-1.md'),'story':Path('stories/first-reading'+tr('','.ru')+'.md'),'matteo':Path('stories/contract'+tr('','.ru')+'.md')}
 for i,path in paths.items():
  md=path.read_text().splitlines();title=md[0][2:]
  def link(m):
   url=m[1]
   if url.startswith(('https:','#')):return m[0]
   target=Path(os.path.normpath(path.parent/url))
   return ']('+next((file(k) for k,v in paths.items() if v==target),base+'/blob/main/'+str(target))+')'
  body=re.sub(r'\]\(([^)]+)\)',link,'\n'.join(md[3:]))
  content=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=body,text=True)
  if i=='startup':
   content=re.sub(r'<p><a id="(ch[1-9]|startup-toc)"></a></p>',r'<a id="\1"></a>',content)
   content=re.sub(r'<blockquote>', '<blockquote class="note">',content)
   content=content.replace('<p><a href="#startup-toc">','<p class="turn"><a href="#startup-toc">')
  if i=='play':
   render(i,title,f'<article class="play"><div class="eyebrow">ASTRA / {tr("Fiction · Theatre","Художественный текст · Театр")}</div><h1>{title}</h1>{content}</article>')
   continue
  nextid='matteo' if i in ('startup','story') else 'story' if i=='matteo' else 'archive'
  label=tr('Brother Matteo’s memoir','Воспоминания брата Маттео') if i in ('startup','story') else tr('Read the afterword','Читать послесловие') if i=='matteo' else tr('Search all stages','Все этапы')
  render(i,title,f'<article><div class="eyebrow">ASTRA / {links["report"] if i=="report" else tr("Fiction","Художественный текст")}</div><h1>{title}</h1>{content}<a class="button" href="{file(nextid)}">{label} →</a></article>')

subprocess.run(['python3', 'docs/essay/build.py'],check=True)
