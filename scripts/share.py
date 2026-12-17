from html import escape
from urllib.parse import urlencode

def share(tr, home, file):
    url='https://github.com/Valery35/voynich-structure-research'+tr('', '/blob/main/README.ru.md')
    slogan=tr('ASTRA. 600 years of debugging.', 'ASTRA. 600 лет отладки.')
    ending=tr('Will write for food. Since 1423.', 'Пишем за еду. С 1423 года.')
    facebook=[
        tr("I've been reading other people's code since the days of punched cards. Now I've made it back to the 15th century.",
           'Чужой код я читал еще во времена перфокарт. Теперь добрался до XV века.'),
        tr("The Voynich manuscript. A medieval startup. Hungry young men willing to take on anything. A physician writes the technical specifications in a doctor's handwriting. The scribes implement whatever they can make out.",
           'Рукопись Войнича. Средневековый стартап. Голодные юноши берутся за все. Лекарь составляет техническое задание почерком врача. Писцы реализуют его в меру своего понимания.'),
        tr('Then the cybersecurity team gets involved.', 'Потом подключаются специалисты по информационной безопасности.'),
        tr('Six hundred years of confidentiality. Even the client was locked out.', 'Конфиденциальность обеспечена на 600 лет. Включая заказчика.'),
        tr("And punched cards hadn't even been invented yet.", 'А ведь даже перфокарт еще не было.'),
        slogan,ending]
    x=[
        tr('The Voynich manuscript. A medieval startup.', 'Рукопись Войнича. Средневековый стартап.'),
        tr("Specs in a doctor's handwriting. Developers working for food. Security delivered 600 years of confidentiality. Even the client was locked out.",
           'ТЗ написано почерком врача. Разработчики работают за еду. Безопасники обеспечили конфиденциальность на 600 лет. Даже от заказчика.'),
        slogan,ending]
    text='\n\n'.join(x)
    assert len(text)+2+23<=280
    def post(key,name,paras,link,action):
        pieces=[]
        for i,para in enumerate(paras):
            body=escape(para)
            if key=='fb' and i==3:body=f'<strong>{body}</strong>'
            if para==ending:body=f'<em>{body}</em>'
            pieces.append(f'<p>{body}</p>')
        return f"""<h2 id="{key}">{name}</h2><section>{''.join(pieces)}<p><a href="{url}">{url}</a></p></section>
        <div class="actions"><button type="button" class="button" data-copy="{key}" aria-live="polite">{tr('Copy text and link','Скопировать текст и ссылку')}</button><a href="{escape(link)}" target="_blank" rel="noopener">{action} ↗</a></div>"""
    fb_link='https://www.facebook.com/sharer/sharer.php?'+urlencode({'u':url})
    x_link='https://twitter.com/intent/tweet?'+urlencode({'text':text+'\n','url':url})
    return f"""<article><div class="eyebrow">ASTRA · {tr('Humour','Юмор')}</div>
    <h1>{tr('Social posts','Тексты для публикаций')}</h1>
    <a href="#fb">Facebook</a> · <a href="#x">X / Twitter</a>
    {post('fb','Facebook',facebook,fb_link,tr('Open Facebook','Открыть Facebook'))}
    <p><small>{tr('Facebook opens the link. Paste the copied text into the post.', 'Facebook откроет ссылку. Вставьте скопированный текст в поле публикации.')}</small></p>
    {post('x','X / Twitter',x,x_link,tr('Open draft in X','Открыть текст в X'))}</article>
    <script>
    for (const b of document.querySelectorAll('[data-copy]')) b.onclick=async()=>{{
      const section=document.getElementById(b.dataset.copy).nextElementSibling;
      const text=Array.from(section.children,p=>p.textContent).join('\\n\\n');
      try{{await navigator.clipboard.writeText(text);b.textContent='{tr("Copied","Скопировано")}'}}
      catch{{window.getSelection().selectAllChildren(section);b.textContent='{tr("Use Ctrl+C","Нажмите Ctrl+C")}' }}
    }};
    function keepPlatform(){{document.querySelectorAll('.langs a').forEach(a=>a.hash=location.hash)}}
    addEventListener('hashchange',keepPlatform);keepPlatform()
    </script>"""
