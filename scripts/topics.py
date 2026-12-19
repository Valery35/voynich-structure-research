"""Research index shared by the website and both GitHub introductions."""
topics=[
('overview','binding','Пергамент и сборка','Parchment and binding','Как складывали листы?','How were the leaves folded?','Радиоуглеродный анализ датирует пергамент 1404–1438 годами. Дата первой сборки неизвестна.','Radiocarbon dating places the parchment in 1404–1438. The date of the first binding is unknown.'),
('report','compilation','Писцы и мастерская','Scribes and workshop','Был ли у пяти писцов общий оригинал?','Did five scribes share an exemplar?','На f81r и f108r совпадают три слова. Этого мало, чтобы отличить копирование от работы по общей инструкции.','Three words match on f81r and f108r. That cannot distinguish copying from following shared instructions.'),
('entries','guide','Структура записей','Entry structure','Где начинается новая статья?','Where does an entry begin?','У 129 из 148 записей границы совпадают в двух транскрипциях и внутри нет еще одной отмеченной звезды.','In 129 of 148 entries the boundaries agree across transcriptions and no extra star is marked inside.'),
('lexicon','desk573','Слова и подписи','Words and labels','Что можно узнать по одному слову?','What can one word tell us?','У cpheor совпали четыре чтения по четырем адресам. Три принадлежат первому писцу, одно — третьему. Значение остается открытым.','Both transcriptions agree at all four cpheor loci, three in Hand 1 and one in Hand 3. Its meaning is open.'),
('report','numbers','Числа и меры','Numbers and measures','Четыре штриха означают четыре единицы?','Do four strokes mean four units?','На f77r.33 видны четыре штриха и росчерк. Шкала доз и степеней пока не подтверждена.','Four strokes and a flourish are visible on f77r.33. A scale of doses or degrees remains unconfirmed.'),
('baths','','Медицина и купальни','Medicine and bathing','Зачем направлять струю на человека в ванне?','Why direct a jet at someone already in a bath?','У Монтанджаны направленная струя и обмывание после процедуры описаны отдельно. Рисунок сам по себе не определяет назначение воды.','Montagnana distinguishes a directed jet from a rinse after treatment. An image alone cannot identify the purpose of the water.'),
('report','calendar','Календарь и зодиак','Calendar and zodiac','Почему диаграмм двенадцать, а месяцев десять?','Why twelve diagrams but ten months?','Овен и Телец занимают по две диаграммы. На них повторяются приписанные позднее названия апреля и мая.','Aries and Taurus each occupy two diagrams. The later month names for April and May occur twice.'),
('lexicon','language573','Язык и Currier A/B','Language and Currier A/B','Можно ли отделить язык от почерка и темы?','Can we separate language from hand and subject?','У третьего писца в записях со звездами все 80 строк группы A приходятся на f58. Для вывода о языке одного листа мало.','In Hand 3’s starred entries all 80 lines of A come from f58. One leaf cannot establish the language.')]
def build(ru):
 j=0 if ru else 1
 suffix='.ru.html' if ru else '.html'
 html=[];md=[]
 for i,(page,anchor,*x) in enumerate(topics,1):
  url=page+suffix+('#'+anchor if anchor else '')
  html.append(f'<a href="{url}"><small>{i:02}　{x[j]}</small><strong>{x[2+j]}</strong><span>{x[4+j]}</span></a>')
  md.append(f'| [{x[j]}](https://astra-voynich.burblingblock8.chatgpt.site/{url}) | {x[2+j]} |')
 return ''.join(html),'\n'.join(md)
