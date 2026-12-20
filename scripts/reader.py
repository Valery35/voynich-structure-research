"""Reader edition. Run after edition.py. All links are usable on both static hosts."""
from pathlib import Path
import re,bttp
from bs4 import BeautifulSoup
D=Path('docs')
repo='https://github.com/Valery35/voynich-structure-research'
def icon(d):
 return f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
arrow=icon('M3 12h17m-6-6 6 6-6 6')
zoom=icon('M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6')
book=icon('M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14')
def link(k,txt,cls=''):
 return f'<a class="{cls}" href="{url(k)}">{txt}</a>'
def url(k):
 if k.startswith(('https:','#')):return k
 key,sep,frag=k.partition('#')
 return (root if key=='home' else key+s+'.html')+sep+frag
def head(k):
 paths=[('overview',t('Рукопись','Manuscript')),('history',t('История','History')),('home#results',t('Результаты','Findings')),('home#catalog',t('Справочник','Reference')),('lexicon',t('Словарь','Dictionary')),('report',t('Отчет','Report'))]
 alt=('index.html' if ru else 'ru.html') if k=='home' else k+('' if ru else '.ru')+'.html'
 nav=''.join(link(item,label,'active' if k==item else '') for item,label in paths)
 return f'''<div class="mast"><div class="wrap">{link("home",'<img src="mark.svg" alt="" width="37" height="37">ASTRA',"wordmark")}
 <div class="mnav" id="menu">{nav}{link("home#lab",t("Лаборатория","Lab"),"mobile")}</div>
 <a class="apocrypha" href="{url('literature')}"{' aria-current="page"' if k=='literature' else ''}>{book}{t('Апокрифы','Apocrypha')}</a>
 <div class="langs"><a href="{'ru.html' if k=='home' else k+'.ru.html'}" lang="ru" {'aria-current="page"' if ru else ''}>RU</a><i></i><a href="{'index.html' if k=='home' else k+'.html'}" lang="en" {'' if ru else 'aria-current="page"'}>EN</a></div>
 <a class="source" href="{repo}">GitHub {icon("M5 19 19 5M6 5h13v13")}</a>
 <button class="mobile burger" aria-controls="menu" aria-expanded="false" aria-label="{t('Меню','Menu')}">{icon('M2 5h20M2 12h20M2 19h20')}</button></div></div>'''
def foot():
 return f'''<div class="end"><div class="wrap"><b>ASTRA　·　Beinecke MS 408</b>{link("literature",t("Апокрифы","Apocrypha"))}{link("share",t("Для публикаций","Press"))}{link(repo+"/blob/main/AUTHORS.md",t("Авторство и ИИ","Credits and AI"))}{link("https://doi.org/10.5281/zenodo.25252699","Zenodo ↗")}</div></div>'''
def standalone(k,title,body,desc):
 page=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · ASTRA</title>
<meta name="description" content="{desc}"><meta property="og:image" content="https://astra-voynich.burblingblock8.chatgpt.site/folios/1006244.jpg"><link rel="icon" href="mark.svg"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="edition.css"><link rel="stylesheet" href="reader.css"></head>
<body class="reader">{head(k)}<main>{body}</main>{foot()}<script src="site.js"></script><script src="reader.js"></script></body></html>'''
 if k=='bttp':
  page=page.replace('</head>','<link rel="stylesheet" href="bttp.css"></head>').replace('folios/1006244.jpg','f56v-lines.jpg')
 (D/url(k)).write_text(page)
def landing(old):
 title=t('Рукопись Войнича','The Voynich Manuscript')
 desc=t('Мы исследуем рукопись как медицинский справочник XV века. Что можно узнать о назначении книги по рисункам, повторам и почеркам пяти писцов?','We study the manuscript as a fifteenth-century medical reference book. What can its drawings, repeated passages and five scribal hands tell us about its purpose?')
 leaves=[
 ('herbal','f96r',1006244,t('Травник','Herbal'),t('Растение с поникшей верхушкой','Plant with a drooping head')),
 ('stars','f68r',1006196,t('Астрономия','Astronomy'),t('Круговые схемы со звездами','Circular star diagrams')),
 ('baths','f80r',1006218,t('Купальни','Baths'),t('Фигуры в общем бассейне','Figures in a shared pool')),
 ('cosmos','f85v–f86r',1006231,t('Космология','Cosmology'),t('Разворот с девятью розетками','Nine-rosette foldout')),
 ('pharmacy','f89v2',1006234,t('Фармация','Pharmacy'),t('Сосуды и подписанные растения','Vessels and labelled plants')),
 ('entries','f112v',1006269,t('Предписания?','Prescriptions?'),t('Звезды у начала абзацев','Stars at paragraph openings'))]
 deck='';strip=''
 for i,(id,f,n,name,cap) in enumerate(leaves):
  src=f'folios/{n}.jpg'
  deck+=f'<img class="leaf {id}" src="{src}" alt="{cap}" data-f="{f}" data-url="{url("overview#"+id)}" {"hidden" if i else "fetchpriority=high"}>'
  strip+=link('overview#'+id,f'<div><img class="leaf {id}" src="{src}" alt=""><small>{f}</small></div><b>{name}</b>'+icon("M6 18 18 6M6 6h12v12"),'tile')
 hero=f'''<aside id="joint" class="joint"><a class="wrap" href="{url('bttp')}">
 <span><strong>{t("Совместные исследования","Joint research")} · <wbr>ASTRA × Bouchard × BTTP</strong>
 <small>{t("Лист 56v, опыты ASTRA 500–503 и закон Ципфа","Folio 56v, ASTRA studies 500–503 and Zipf’s law")}</small></span>
 <b>{t("Читать","Read")}{arrow}</b></a></aside>
 <section class="front"><div class="wrap"><div class="lead">
 <div class="kicker"><i></i>Beinecke MS 408　 /　 {t("XV век","15th century")}</div>
 <h1>{t("Рукопись<br>Войнича","The Voynich<br>Manuscript")}</h1><p>{desc}</p>
 <div class="go">{link("overview",book+t("Открыть рукопись","Explore the manuscript"),"primary")}{link("#results",t("Результаты","Findings")+arrow,"quiet")}</div></div>
 <div class="gallery"><div class="art">{deck}<button id="enlarge" aria-label="{t('Весь лист','Full folio')}">{zoom}</button></div>
 <div class="caption"><a id="caption" href="{url('overview#herbal')}" aria-live="polite"><b>f96r</b>　{leaves[0][-1]}</a>
 <button id="prev" aria-label="{t('Предыдущий лист','Previous folio')}">{arrow}</button><span id="counter">01 / 06</span><button id="next" aria-label="{t('Следующий лист','Next folio')}">{arrow}</button></div></div>
 </div></section><dialog id="viewer"><div><a id="full" target="_blank" rel="noopener">{t('Открыть скан','Open scan')} ↗</a><button aria-label="{t('Закрыть','Close')}">×</button></div><img alt=""></dialog>
 <div class="wrap" id="guide"><section class="shelf"><div class="rowtitle"><h2>{t("Шесть разделов книги","Six sections of the book")}</h2>{link("overview#binding",t('Как устроена книга','How the book was made')+arrow,'quiet')}</div>
 <div class="tiles">{strip}</div></section>'''
 states=t(['Установлено','Подтверждается','Гипотеза','Реконструкция','Опровергнуто'],['Established','Supported','Hypothesis','Reconstruction','Refuted'])
 rows=[
 (1,'bttp',t('Две строки на листе 56v','Two lines on folio 56v'),t('110 страниц, 26 бифолиев и проверка моделей ASTRA и Алекса Бушара.','110 pages, 26 bifolia and a test of the ASTRA and Bouchard models.')),
 (0,'overview#binding',t('Пергамент датируется 1404–1438 годами','The parchment dates to 1404–1438'),t('Радиоуглеродный анализ четырех образцов дает этот диапазон с вероятностью 95 %. Дата нанесения текста остается неизвестной.','Radiocarbon dating of four samples gives this range at 95% confidence. The writing itself remains undated.')),
 (1,'report#pavia',t('Начала абзацев выделяются выбором слов','Paragraph openings have a distinctive vocabulary'),t('В двух транскрипциях проверили 757 и 529 начал. Первые три слова ни разу не повторились подряд в другом абзаце. Внутри абзацев такие повторы есть.','We checked 757 and 529 openings in two transcriptions. No opening triple recurred in another paragraph. Internal triples did recur.')),
 (2,'logic#ideas467',t('Писцы могли объединять отдельные материалы','Scribes may have combined separate sources'),t('Павийский сборник показывает, как в один том попадали разные версии консультации. У Войнича такой дубль пока не найден.','A Pavia collection preserves two versions of one consultation. We have yet to find such a duplicate in the Voynich manuscript.')),
 (3,'logic#f96r',t('Как могла выглядеть статья о растении','A possible herbal entry'),t('Для листа 96 собрали рисунок, предполагаемые характеристики и связи с подписями. Название растения и значения чисел остаются открытыми.','The reconstruction for folio 96 brings together a plant, candidate properties and related labels. The species and numerical values remain unknown.')),
 (4,'appendix#selection',t('Все пары на f17v совпадают','Every pair on f17v matches'),t('В первом подсчете совпали 82 пары из 82. После учета начала строки в выборку вошли еще 25 пар. Ни одна из них не совпала.','The original count was 82 matches in 82 pairs. Accounting for line beginnings added 25 pairs. None of the additions matched.'))]
 buttons=''.join(f'<button data-status="{i}" aria-pressed="{str(i==-1).lower()}">{label}</button>' for i,label in enumerate([t('Все','All')]+states,-1))
 findings=''.join(f'<a href="{url(path)}" data-kind="{i}"><small>{states[i]}</small><div><h3>{headline}</h3><p>{text}</p></div>{arrow}</a>' for i,path,headline,text in rows)
 hero+=f'''<section class="block" id="results"><div class="rowtitle"><h2>{t("Результаты исследований","Research findings")}</h2>{link("report#results",t("Научный отчет","Research report")+arrow,"quiet")}</div>
 <p class="note">{t("Основной текст пока не переведен. Выберите статус, чтобы отделить наблюдения от предположений.","The main text remains untranslated. Filter by status to distinguish observations from proposed interpretations.")}</p>
 <div class="filters">{buttons}</div><div class="findings">{findings}</div></section>'''
 resources=[('cards',t('30 карточек','30 object cards'),t('Подписи, рисунки и перекрестные ссылки','Labels, drawings and cross-references')),('entries',t('148 записей','148 entries'),t('Абзацы со звездами в последней тетради','Starred paragraphs in the final quire')),('lexicon',t('Словарь','Dictionary'),t('Раздел, писец и варианты прочтения','Section, hand and variant readings')),('logic',t('Логика книги','Manuscript logic'),t('Объекты, свойства и предполагаемые меры','Objects, properties and possible measures'))]
 hero+=f'''<section class="block" id="catalog"><h2>{t("Справочник","Reference tools")}</h2><div class="resources">'''+''.join(link(k,f'<h3>{label} ↗</h3><p>{desc2}</p>') for k,label,desc2 in resources)+'</div></section>'
 hero+=f'''<section class="historyPromo"><img loading="lazy" src="pavia/pg41.jpg" alt="{t('Подпись де Лонгиса','Colophon of de Longis')}"><div><span class="kicker">1435 — 1969</span><h2>{t("Павия, Прага и Рим","Pavia, Prague and Rome")}</h2><p>{t("Кто переписывал медицинские тексты в Павии? Когда сама рукопись Войнича появляется в письмах? Две карты разделяют историю медицины и историю владения книгой.","Who copied medical texts in Pavia? When does the Voynich manuscript appear in letters? Two maps separate the history of medicine from the history of ownership.")}</p>{link("history",t("Карты и хронология","Maps and chronology")+arrow,"quiet")}</div></section>'''
 guide=old.select_one('#guide')
 guide.select_one('#results').decompose()
 topics=guide.select_one('#topics').extract()
 words=guide.select_one('#lex520').extract()
 hero+=f'''<div class="edition dossier">{words}{topics}<section id="lab"><h2>{t("Лаборатория","Laboratory")}</h2><p>{link('evidence',t('Исследования по темам','Studies by topic'))}　·　{link('archive',t('Архив 1–421','Archive 1–421'))}　·　{link(repo+'/tree/main/experiments',t('Код и таблицы','Code and tables'))}</p>{old.select_one('.examples')}</section>
 <details class="notes"><summary>{t("Обзор гипотезы и план исследований","Hypothesis and research agenda")}</summary>{guide.decode_contents()}</details></div>
 <aside class="fiction-link">{link("literature",t("Апокрифы","Apocrypha"))}<span>{t("Художественные рассказы о вымышленной мастерской XV века.","Fiction set in an imaginary fifteenth-century workshop.")}</span></aside></div>'''
 standalone('home',title,hero,desc)
def history():
 title=t('История книги и медицины','The manuscript and medical history')
 desc=t('Место изготовления рукописи Войнича неизвестно. В Италии сохранились медицинские книги, с которыми ее можно сравнить. Первые документальные следы самой рукописи ведут в Прагу.','We do not know where the Voynich manuscript was made. Italian medical books provide comparisons. The earliest documentary traces of the manuscript itself lead to Prague.')
 data=[
 ('italy',t('Врачи и переписчики','Physicians and copyists'),t('Северная Италия','Northern Italy'),[
 (8.47,44.68,'1435',t('Акви','Acqui'),t('По поручению маркиза Монферрата Гвайнери изучал местные воды. В 1435 году он сопровождал маркиза на источники.','Guaineri studied the waters for the Marquis of Monferrato. In 1435 he accompanied the marquis to the springs.'),'pavia'),
 (9.16,45.18,'1449–1452',t('Павия','Pavia'),t('Два студента подписали медицинские тексты, сохранившиеся в одном томе. Ученичество у Гвайнери остается открытым вопросом.','Two students signed medical texts now bound together. Whether they studied under Guaineri remains open.'),'pavia'),
 (11.88,45.41,t('XV век','15th c.'),t('Падуя','Padua'),t('Бартоломео Монтанджана различал направленную струю и обмывание после процедуры. Сравните с фигурами в бассейнах на листах Войнича.','Bartolomeo Montagnana distinguished a directed jet from a rinse after treatment. Compare the figures in Voynich pools.'),'baths'),
 (7.68,45.07,'1916',t('Турин','Turin'),t('Джованни Карбонелли опубликовал факсимиле консультаций из сборника H.II.16 Туринской национальной университетской библиотеки.','Giovanni Carbonelli published facsimiles of the consultations preserved in Turin, National University Library, H.II.16.'),'pavia')]),
 ('europe',t('Владельцы и письма','Owners and letters'),t('История владения','Provenance'),[
 (14.42,50.08,'1608–1639',t('Прага','Prague'),t('На первом листе сохранилось имя Якуба Горчицкого из Тепенца. В 1639 году Георг Бареш писал Кирхеру о книге с рисунками растений и звезд.','The first leaf bears the name of Jacobus de Tepenecz. In 1639 Georg Baresch wrote to Kircher about a book with drawings of plants and stars.'),'appendix#accounts'),
 (12.50,41.9,t('1660-е','1660s'),t('Рим','Rome'),t('Ян Марек Марци отправил книгу Афанасию Кирхеру. В письме он пересказал историю о 600 дукатах. Свидетелем сделки Марци не был.','Jan Marek Marci sent the book to Athanasius Kircher. His letter relays the story of 600 ducats. Marci did not witness the sale.'),'logic#rudolf'),
 (12.68,41.81,'1912',t('Фраскати','Frascati'),t('Вильфрид Войнич приобрел рукопись у иезуитов на вилле Мондрагоне близ Фраскати. Его имя закрепилось за книгой.','Wilfrid Voynich acquired the book from the Jesuits at Villa Mondragone near Frascati. The manuscript came to bear his name.'),'https://collections.library.yale.edu/catalog/2002046')])]
 body=f'''<div class="wrap chron"><div class="kicker">ASTRA　 /　 Beinecke MS 408</div><h1>{title}</h1><p>{desc}</p>
 <div class="epoch"><b>1404–1438</b>{link("overview#binding",t('Датировка пергамента по четырем образцам. Дата письма неизвестна.','Parchment dated from four samples. The date of writing is unknown.'))}</div>
 <div class="filters">'''+''.join(f'<button data-map="{k}" aria-pressed="{str(i==0).lower()}">{label}</button>' for i,(k,label,_,_) in enumerate(data))+'</div>'
 for i,(k,_,title2,events) in enumerate(data):
  x,y,w,h=(5,46.8,9,4.2) if not i else (2,52,21,13)
  pins='';items=''
  for j,(lon,lat,date,name,copy,ref) in enumerate(events):
   ident=k+str(j)
   pins+=f'<button data-pin="{ident}" aria-label="{name}" style="left:{100*(lon-x)/w:.3f}%;top:{100*(y-lat)/h:.3f}%"><span>{name}</span></button>'
   items+=f'<details id="{ident}" {"open" if j==0 else ""}><summary><small>{date}</small>{name}</summary><p>{copy} {link(ref,t("Подробнее","Details")+" ↗")}</p></details>'
  body+=f'''<section class="atlas" id="{k}"><div><h2>{title2}</h2><div class="map" style="background-image:url({k}.svg)">{pins}</div><small>{t("Выберите место на карте или дату в списке.","Select a place on the map or a date in the list.")} · <a href="https://www.naturalearthdata.com/">Natural Earth</a></small></div><div>{items}</div></section>'''
 body+=f'''<div class="epoch"><b>1969</b>{link("https://collections.library.yale.edu/catalog/2002046",t("Нью-Хейвен. Ханс Краус передал рукопись Йельскому университету. Открыть каталог Бейнеке ↗","New Haven. Hans Kraus gave the manuscript to Yale University. Open the Beinecke catalogue ↗"))}</div><div class="go">{link("pavia",t("Сборник из Павии","The Pavia volume")+arrow,"quiet")}{link("appendix#accounts",t("Письма и счета","Letters and accounts")+arrow,"quiet")}</div></div>'''
 standalone('history',title,body,desc)
for lang,s,root in [('ru','.ru','ru.html'),('en','','index.html')]:
 ru=lang=='ru'
 def t(a,b):return a if ru else b
 landing(BeautifulSoup((D/root).read_text(),'html.parser'))
 history()
 standalone('bttp',*bttp.build(t,s))
 pages=('report','overview','logic','appendix','pavia','archive','cards','lexicon','literature','share','entries','baths','evidence')
 for k in pages+('seventh-spring',):
  p=D/url(k)
  page=p.read_text()
  if '<div class="mast">' in page:
   # Some pages already have the reader shell when just the fiction is rebuilt.
   page=re.sub(r'<div class="mast">.*?</button></div></div>', head(k), page, count=1, flags=re.S)
   p.write_text(page)
   continue
  if k in ('entries','baths','evidence'):
   page=page.replace('<style>', '<link rel="stylesheet" href="reader.css"><style>',1)
   if k=='entries':
    page=re.sub('<header><p>.*?</p>',head(k)+'<header>',page,1)
   else:page=re.sub('<nav>.*?</nav>',head(k),page,1)
  else:
   page=re.sub('<header>.*?</header>',head(k),page,1,flags=re.S)
   page=page.replace('</head>','<link rel="stylesheet" href="reader.css"></head>')
  js='<script defer src="reader.js"></script>'
  page=page.replace('</body>',js+'</body>') if '</body>' in page else page+js
  assert page.count('class="mast"')==1,k
  p.write_text(page)
