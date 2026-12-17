from urllib.parse import quote

def share(tr, home, file):
    url=home+file('cards')+'#cheody'
    intro=tr('I’ve been reading other people’s code since the days of punched cards. In the Voynich manuscript, two lines caught my eye.',
             'Чужой код я читал еще во времена перфокарт. В рукописи Войнича меня зацепили две строки.')
    ask=tr('The edges stay put. What belongs in the middle? A property, an ingredient, or just a familiar turn of phrase?',
           'Края остались на месте. Что меняется в середине? Свойство, ингредиент или просто привычный оборот?')
    end=tr('In ASTRA I put 30 labels alongside the drawings and 541 lines from two transcriptions. You can switch readings, follow the same forms across folios and check where the pattern breaks. I’d love a counterexample. Which folio would you try next?',
           'В проекте ASTRA я собрал 30 подписей, фрагменты рисунков и 541 строку в двух транскрипциях. Можно переключать чтения и переходить с листа на лист. Особенно интересны контрпримеры. На каком листе вы бы проверили эту догадку?')
    case='f107v.26　qokain cheody qokain<br>f111v.16　qokain sheol qokain'
    x=tr('Two Voynich lines, one change.','Две строки рукописи Войнича. Одна замена.')+'\n\n'+case.replace('<br>','\n')+'\n\n'+tr('What goes in the middle? Compare 30 labels and 541 lines in ASTRA. Counterexamples welcome.','Что стоит в середине? В ASTRA можно сопоставить 30 подписей и 541 строку. Ищу контрпримеры.')
    assert len(x)+24<=280
    return f"""<article><div class="eyebrow">ASTRA · v1.0.7</div><h1>{tr('Share the illustrated index','Поделиться справочником')}</h1>
    <h2>Facebook</h2><section id="fb"><p>{intro}</p><p>{case}</p><p>{ask}</p><p>{end}</p><p>{url}</p></section>
    <div class="actions"><button type="button" class="button" id="copy">{tr('Copy text','Скопировать текст')}</button><a href="https://www.facebook.com/sharer/sharer.php?u={quote(url,safe='')}" target="_blank" rel="noopener">{tr('Open Facebook','Открыть Facebook')} ↗</a></div>
    <h2 id="x">X / Twitter</h2><p>{x.replace(chr(10),'<br>')}</p><a class="button" href="https://twitter.com/intent/tweet?text={quote(x,safe='')}&amp;url={quote(url,safe='')}" target="_blank" rel="noopener">{tr('Open draft in X','Открыть текст в X')} ↗</a></article>
    <script>document.getElementById('copy').onclick=async function(){{let el=document.getElementById('fb');try{{await navigator.clipboard.writeText(el.innerText);this.textContent='{tr("Copied","Скопировано")}'}}catch{{window.getSelection().selectAllChildren(el);this.textContent='{tr("Use Ctrl+C","Нажмите Ctrl+C")}'}}}}</script>"""
