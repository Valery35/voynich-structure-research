"""Rebuild both static editions from the checked-in bilingual research and fiction."""
from pathlib import Path
from overview import overview
from share import share
import sys,csv,os,subprocess,re,html
os.chdir(Path(__file__).resolve().parents[1])
base='https://github.com/Valery35/voynich-structure-research'
home='https://astra-voynich.burblingblock8.chatgpt.site/'
fiction_only='--literature-only' in sys.argv
if not fiction_only:subprocess.run(['python3','scripts/cards/build.py'],check=True)
for ru in [False,True]:
 def tr(en,rus):return rus if ru else en
 lang=tr('en','ru')
 def file(i,other=False):
  rus=ru!=other
  return (('ru' if rus else 'index') if i=='home' else i+('.ru' if rus else ''))+'.html'
 root=file('home')
 links={'logic':tr('Logic','Логика'),'report':tr('Report','Отчет'),'archive':tr('Research','Этапы'),'literature':tr('Essays & fiction','Литература')}
 def render(i,title,body):
  desc=tr('Explore the Voynich manuscript through four interactive comparisons of transcriptions and scans.','Четыре интерактивных опыта с транскрипциями и снимками рукописи Войнича.')
  if i=='logic':desc=tr('A reference entry for f96r, candidate degrees and related folios.','Карточка растения f96r, предполагаемые степени и связи с другими листами.')
  if i=='home':desc=idea
  if i=='share':desc=tr('A medieval startup. Will write for food. Since 1423.','Средневековый стартап. Пишем за еду. С 1423 года.')
  if i=='cards':desc=tr('30 illustrated entries with transcriptions, candidate numbers and cross-references.','30 карточек с рисунками, транскрипциями, предполагаемыми числами и связями.')
  title=title.removeprefix('ASTRA · ')
  if i in ('literature','play','story','startup','matteo'):
   desc=tr('Essays and fiction inspired by the Voynich manuscript.','Эссе и художественные тексты по мотивам рукописи Войнича.')
  nav=''.join(f'<a href="{file(k)}" {"aria-current=page" if k==i else ""}>{v}</a>' for k,v in links.items())
  if i!='home':nav=f'<a href="{root}#guide">{tr("Overview","Обзор")}</a>'+nav
  brand=f'<a class="brand" href="{root}"><img width="40" height="40" src="mark.svg" alt="">ASTRA</a>'
  out=f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · ASTRA</title><link rel="icon" href="mark.svg"><meta name="description" content="{desc}"><meta property="og:title" content="{title} · ASTRA"><meta property="og:description" content="{desc}"><meta property="og:image" content="{home}cover.png"><meta name="twitter:card" content="summary_large_image"><link rel="alternate" hreflang="{tr('ru','en')}" href="{file(i,True)}"><link rel="stylesheet" href="style.css"></head>
<body><header>{brand}<nav>{nav}</nav><div class="langs"><a {"aria-current=page" if not ru else ""} href="{file(i,ru)}">EN</a> / <a {"aria-current=page" if ru else ""} href="{file(i,not ru)}">RU</a></div><a class="git" href="{base}">GitHub →</a></header>
<main>{body}</main>
<footer>{brand}<span>Valery35 · <a href="{base}/blob/main/AUTHORS.md">{tr('Credits & AI assistance','Авторство и участие ИИ')}</a></span><a href="{base}/blob/main/data/README.md">{tr('Sources','Источники')} →</a><a href="{base}/releases/tag/v1.0.7">v1.0.7 →</a><a href="https://doi.org/10.5281/zenodo.25344700">DOI 10.5281/zenodo.25344700</a></footer>
<script src="site.js"></script></body></html>"""
  if i in ('literature','play','story','startup','matteo'):
   out=out[:out.index('<footer>')]+f"""<footer>{brand}<span>Valery35 · <a href="{base}/blob/main/AUTHORS.md">{tr('Credits & AI assistance','Авторство и участие ИИ')}</a></span><a href="{file('report')}#sources">{tr('Sources in the report','Источники в отчете')} →</a>"""+out[out.index('</footer>'):]
  if i in ('home','report','archive','logic'):
   out=out.replace(home+'cover.png',home+'herb.svg')
  if i=='home':
   legacy="""<script>if(['#en','#ru'].includes(location.hash))location.replace('https://astra-voynich.burblingblock8.chatgpt.site/essay.html'+location.hash)</script>"""
   out=out.replace('</head>',legacy+'</head>')
  if i=='cards':
   out=out.replace('</head>','<link rel="stylesheet" href="cards/view.css"></head>')
  Path('docs/'+file(i)).write_text(out)
 if not fiction_only:
  render('share',tr('Social posts','Тексты для публикаций'),share(tr,home,file))
  render('cards',tr('Illustrated index','Иллюстрированный указатель'),'<div id="desk"></div><script src="cards/data.js"></script><script src="cards/view.js"></script>')
  src=Path('research/'+lang+'/stages.md').read_text()
  items=re.findall(r'^\| \[(\d+)\]\((.*?)\) \| (.*?) \|$',src,re.M)
  rows=[]
  def entry(n,path,title,note=''):
   assert Path(path).is_file(),path
   assert int(n)==len(rows)+1,n
   text=html.escape(title)
   if note and note!='-':
    text+=f'<small lang="ru">{tr("Archive note (RU)","Архивная заметка")} · {html.escape(note)}</small>'
   rows.append(f'<a id="s{int(n)}" class="row" href="{base}/blob/main/{path}"><b>{int(n):03}</b><span>{text}</span>→</a>')
  for n,url,title in items:
   entry(n,os.path.normpath("research/"+lang+"/"+url),title)
  with open('scripts/late-titles.tsv') as titles:
   late={int(n):names for n,*names in csv.reader(titles,delimiter='\t')}
  for n in range(265,284):
   title=late[n][0 if ru else 1]
   path=re.search(r'\['+str(n)+r'\]\(../../(results/265-283/[^)]+)\)',Path('research/'+lang+'/265-283.md').read_text())[1]
   entry(n,path,title)
  ledger='experiments/review/stages.tsv'
  with open(ledger) as f:
   for n,title,scope,path,note in list(csv.reader(f,delimiter='\t'))[1:]:
    entry(n,ledger if path=='-' else path,tr(late[int(n)][0],title),note)
  total=len(rows)
  assert total==max(late)
  idea,guide,example=overview(lang,home,file)
  render('home',tr('Voynich manuscript','Рукопись Войнича'),f"""
<div class="film-links" role="group" aria-label="{tr('Watch the short film','Смотреть короткометражный фильм')}">
<img src="film/{lang.upper()}.jpg" width="86" height="56" alt="">
<div><strong>{tr('A medieval startup','Средневековый стартап')}</strong><small>{tr('Short comedy','Короткометражная комедия')} · 1:18</small></div>
<a href="{file('literature')}#film" hreflang="{lang}"><span aria-hidden="true">▶</span> {tr('English','Русский')}</a>
<a href="{file('literature',True)}#film" hreflang="{tr('ru','en')}" lang="{tr('ru','en')}"><span aria-hidden="true">▶</span> {tr('Русский','English')}</a>
</div>
<section class="hero"><div class="intro"><div class="eyebrow"><i></i>ASTRA &nbsp; / &nbsp; Beinecke MS 408</div>
<h1>{tr('Voynich<br><em>manuscript</em>','Рукопись<br><em>Войнича</em>')}</h1>
<p>{idea}</p>
<div class="actions"><a class="button" href="#guide">{tr('Three ways in','Три текста проекта')} <span>↓</span></a><a class="textlink" href="{file('logic')}#f96r">{example} →</a></div></div>
<figure><img src="herb.svg" alt="{tr('An imaginary flowering plant in an astronomical dial','Вымышленное растение в астрономическом круге')}"><figcaption>Fig. 01 &nbsp; · &nbsp; {tr('ASTRA botanical emblem','Ботаническая эмблема ASTRA')}</figcaption></figure></section>
{guide}
<p><a class="textlink" href="{file('share')}">{tr('Social posts','Тексты для публикаций')} · Facebook / X →</a></p>
<div class="strip">""" + ''.join(f'<a href="{file(k)}"><b>{n}</b>{t}<span>→</span></a>' for k,n,t in [('archive',total,tr('Research stages','этап исследования')),('report',5,tr('Scribal hands','Писцов')),('report',2,tr('Transcriptions','Транскрипции')),('literature',1,tr('Literary cycle','Литературный цикл'))])+ f"""</div>
{Path('scripts/highlights.'+lang+'.html').read_text()}
<section class="case" id="folio"><div><div class="eyebrow">ASTRA 261 &nbsp; / &nbsp; f17v</div><h2>{tr('The two words we missed','Два слова, которые мы пропустили')}</h2>
<p>{tr('Every pair had the same count of i signs. Our rule required a word on the left. What happens when we include the two line starters, qoain and dain?','Во всех парах совпало число знаков i. По нашему правилу слева должно было стоять слово. Что изменится, если вернуть два слова в начале строк, qoain и dain?')}</p>
<a class="textlink" href="{base}/blob/main/research/archive/S261.txt">{tr('Read the audit (RU)','Разбор ошибки')} →</a></div>
<div class="demo"><div class="eyebrow">ZL &nbsp; · &nbsp; {tr('Matching pairs','Совпадения в парах')}</div><output aria-live="polite">82 / 82</output><div class="meter"></div><label><input id="toggle" type="checkbox">{tr('Include line starts','Учесть начало строк')}</label>
<small>{tr('Switch between two published counts. Pairs share words. No numerical meaning has been established.','Переключатель показывает два опубликованных подсчёта. Пары имеют общие слова. Числовой смысл знаков не установлен.')}</small></div></section>
<section class="tools"><h2>{tr('Open the research notebook','Исследовательский журнал')}</h2><p>{tr('ASTRA tests how a shared set of instructions could produce variations across scribes. No translation has been verified.','ASTRA проверяет, как общая инструкция могла привести к разным написаниям у писцов. Подтверждённого перевода пока нет.')}</p><div class="actions"><a class="button" href="{file('archive')}">{tr(f'Search stages 1–{total}',f'Поиск по этапам 1–{total}')} →</a><a class="textlink" href="{base}/tree/main/experiments/264">{tr('Build the atlas & database','Собрать атлас и базу')} →</a></div></section>""")
  render('archive',links['archive'],f"""<article class="archive"><div class="eyebrow">ASTRA / 001–{total}</div><h1>{tr('Research index','Реестр исследований')}</h1><p>{tr('Search by stage number or keyword. Stages 1–264 link to Russian reports, 265–283 to tables. From 284 onward, links open supporting materials or the journal for entries preserved as Russian archival notes.','Ищите по номеру или слову. Этапы 1–264 ведут к отчетам, 265–283 к таблицам. Начиная с 284 ссылки открывают материалы проверки или журнал, если сохранилась только архивная заметка.')}</p><div class="search"><input type="search" aria-label="{tr('Search','Поиск')}" placeholder="{tr('Try 261, aiin, line…','Например, 261, aiin, строка…')}"><output aria-live="polite">{total} / {total}</output></div>"""+''.join(rows)+'</article>')
 paths={'logic':Path('research/'+lang+'/logic.md'),'literature':Path('stories/README'+tr('','.ru')+'.md'),'play':Path('stories/play'+tr('','.ru')+'.md'),'startup':Path('stories/startup'+tr('','.ru')+'.md'),'report':Path('research/'+lang+'/astra-1.md'),'story':Path('stories/first-reading'+tr('','.ru')+'.md'),'matteo':Path('stories/contract'+tr('','.ru')+'.md')}
 for i,path in paths.items():
  if fiction_only and i in ('logic','report'):continue
  md=path.read_text().splitlines();title=md[0][2:]
  def link(m):
   url=m[1]
   if url in (home+'421.html',home+'421.html?ru'):return ']('+url.removeprefix(home)+')'
   if url.startswith(('https:','#')):return m[0]
   url,sep,frag=url.partition('#')
   target=Path(os.path.normpath(path.parent/url))
   if target==Path('research')/lang/'appendix.md':return ']('+file('appendix')+sep+frag+')'
   return ']('+next((file(k) for k,v in paths.items() if v==target),base+'/blob/main/'+str(target))+sep+frag+')'
  body=re.sub(r'\]\(([^)]+)\)',link,'\n'.join(md[3:] if i!='report' else md[2:]))
  if i=='literature':
   body=body.replace(base+'/blob/main/docs/cover.png','cover.png')
  content=subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=body,text=True)
  if i=='logic':
   content=content.replace(home+file('cards'),file('cards'))
   content=content.replace(base+'/blob/main/experiments/378/f96r.jpg','f96r.jpg')
   content=re.sub(r'<h2 id="f96r--[^"]+">','<h2 id="f96r">',content)
   content=content.replace('<p><a href="f96r.jpg">','<p class="specimen"><a href="f96r.jpg">')
   content=content.replace(' /></a></p>', ' /></a><small>Beinecke MS 408 · Yale University Library<br>f96r · 1006244</small></p>',1)
   content=re.sub(r'<!-- (frame|readings|rows|scans|degrees) -->',r'<div class="switch" id="\1"></div>',content)
   render(i,title,f'<article class="logic"><div class="eyebrow">ASTRA / Beinecke MS 408</div><h1>{title}</h1>{content}</article><script defer src="logic.js"></script>')
   continue
  if i=='literature':
   content=re.sub(r'<p><a href="https://astra-voynich[^"]+/literature[^"]*#film">[^<]+</a> · <a [^>]+>[^<]+</a></p>', '', content)
   key=lang.upper()
   other=tr('RU','EN')
   player=f'''<section id="film" style="scroll-margin-top:6rem;margin:2rem 0">
<video controls playsinline preload="none" width="720" height="900" aria-label="{tr('ASTRA comedy in English','Комедия ASTRA на русском')}" style="display:block;width:min(100%, 54vh, 480px);height:auto;margin:auto;border-radius:8px;background:#112d2b" poster="film/{key}.jpg" src="film/{key}.mp4"></video>
<p style="text-align:center"><a download href="film/{key}.mp4">{tr('Download','Скачать')} MP4 · {key}</a> · <a href="{file('literature',True)}#film" hreflang="{other.lower()}">{tr('Смотреть на русском','Watch in English')}</a></p>'''
   content=re.sub(r'<!-- film -->\s*(<h3.*?</h3>)',r'\1<!-- film -->',content)
   content=content.replace('<!-- film -->',player).replace('<!-- /film -->','</section>')
   content=re.sub(r'<p><a href="https://astra-voynich[^"]+/literature.ru.html#film">Русский</a> · <a [^>]+>English</a></p>', '', content)
   render(i,title,f'<article><div class="eyebrow">ASTRA / {links[i]}</div><h1>{title}</h1>{content}</article>')
   continue
  if i=='startup':
   content=re.sub(r'<p><a id="(ch[1-9]|startup-toc)"></a></p>',r'<a id="\1"></a>',content)
   content=re.sub(r'<blockquote>', '<blockquote class="note">',content)
   content=content.replace('<p><a href="#startup-toc">','<p class="turn"><a href="#startup-toc">')
  if i=='play':
   content+=f'<a class="button" href="{file("literature")}#film">{tr("Watch the film","Смотреть фильм")}</a>'
   render(i,title,f'<article class="play"><div class="eyebrow">ASTRA / {tr("Fiction · Theatre","Художественный текст · Театр")}</div><h1>{title}</h1>{content}</article>')
   continue
  nextid='matteo' if i in ('startup','story') else 'story' if i=='matteo' else 'archive'
  label=tr('Brother Matteo’s memoir','Воспоминания брата Маттео') if i in ('startup','story') else tr('Read the afterword','Читать послесловие') if i=='matteo' else tr('Search all stages','Все этапы')
  if i=='story':nextid,label='literature',tr('Back to the collection','К началу цикла')
  render(i,title,f'<article><div class="eyebrow">ASTRA / {links["report"] if i=="report" else tr("Fiction","Художественный текст")}</div><h1>{title}</h1>{content}<a class="button" href="{file(nextid)}">{label} →</a></article>')

if not fiction_only:subprocess.run(['python3', 'docs/essay/build.py'],check=True)
