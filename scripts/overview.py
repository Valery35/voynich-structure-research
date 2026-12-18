"""Shared opening for the bilingual site and GitHub README files."""
from pathlib import Path

def overview(lang,home,file):
    ru=lang=='ru'
    def tr(en,rus):return rus if ru else en
    suffix=tr('','.ru')
    idea=tr('ASTRA proposes that the Voynich manuscript had no single original. Fifteenth-century scribes assembled an illustrated medical guide from separate notes, encoding the material as they laid it out on parchment.',
            'По гипотезе ASTRA, у рукописи Войнича не было единого оригинала. Писцы XV века составляли иллюстрированное медицинское руководство из разрозненных записей и сразу кодировали их на пергаменте.')
    premise=tr('How can we tell whether two entries concern the same plant? We trace recurring labels, compare the order of information and check which patterns survive a change of hand.',
            'Как узнать, что две записи относятся к одному растению? Мы ищем повторяющиеся подписи, сравниваем порядок сведений и проверяем, что сохраняется при смене почерка.')
    parts=[
      ('logic',f'research/{lang}/logic.md',tr('The Logic of the Manuscript','Логика манускрипта'),tr('How was the book organized?','Как устроена книга?'),
       tr('A reconstructed entry links a plant drawing, repeated labels and proposed numerical values. Switch between two readings to see where II becomes III.',
          'В статье о растении соединены рисунок, повторяющиеся обозначения и предполагаемые числа. Смена транскрипции показывает, где II превращается в III.')),
      ('report',f'research/{lang}/astra-1.md',tr('Research report','Научный отчет'),tr('What can we verify?','Что можно проверить?'),
       tr('The evidence behind the reconstruction, from 25,864 recovered spaces to a simulation showing how three faulty tables can yield a consistent wrong answer. Includes sources, data and counterexamples.',
          'От 25 864 восстановленных пробелов до опыта с тремя копиями таблицы, в котором ошибка повторилась при проверке. Здесь собраны первоисточники, данные и контрпримеры.')),
      ('literature',f'stories/README{suffix}.md',tr('Essays and fiction','Эссе и художественный цикл'),tr('Who might have made it?','Кто мог ее сделать?'),
       tr('A physician brings a bundle of notes. The master takes the commission. By evening the five scribes have one question. How many times will they be paid for the same mint?',
          'Лекарь принес связку записок. Бартоломео взялся за книгу. К вечеру у пятерых писцов возник первый вопрос. Сколько раз им заплатят за одну и ту же мяту?'))]
    title=tr('Three ways into ASTRA','Три текста об одной рукописи')
    example=tr('Plant entry · f96r','Карточка растения · f96r')
    html=f'<section class="guide" id="guide"><h2>{title}</h2><p>{premise}</p><div>'
    md=[tr('# ASTRA · The Voynich Manuscript','# ASTRA · Рукопись Войнича'),
        tr('**English** · [Русский](README.ru.md)','**Русский** · [English](README.md)')+' · ['+tr('Project site','Сайт проекта')+']('+home+file('home')+') · Beinecke MS 408',idea,premise,'## '+title]
    for i,(name,path,heading,question,desc) in enumerate(parts,1):
        url=file(name)
        html+=f'<a href="{url}"><span class="eyebrow">0{i} / {heading}</span><h3>{question}</h3><span>{desc}</span><b aria-hidden="true">→</b></a>'
        md.extend([f'### 0{i} · [{heading}]({home}{url})',f'**{question}** {desc} [GitHub]({path})'])
        if name=='literature':
            md.append(tr('**Short comedy · 78 seconds**','**Короткометражная комедия · 78 секунд**')+' · [Русский]('+home+'literature.ru.html#film) · [English]('+home+'literature.html#film)')
        if name=='logic':
            md.append(f'['+tr('Explore 30 illustrated entries','Открыть 30 карточек с рисунками')+']('+home+file('cards')+')')
            md.append(f'[{example}]({home}{url}#f96r) · ['+tr('Compare II and III','Сравнить II и III')+f']({home}{url}#degrees)')
    html+='</div><a class="button" href="'+file('cards')+'">'+tr('Explore 30 illustrated entries','Открыть 30 карточек с рисунками')+' →</a></section>'
    md.append(f'[ASTRA 1.0.7](https://github.com/Valery35/voynich-structure-research/releases/tag/v1.0.7) · [Zenodo · DOI 10.5281/zenodo.25344700](https://doi.org/10.5281/zenodo.25344700) · [Facebook / X]({home}{file("share")})')
    page=Path(f'README{suffix}.md')
    tail=page.read_text().split('### '+tr('Independent verification','Независимая проверка'),1)[1]
    result='\n\n'.join(md)+'\n\n### '+tr('Independent verification','Независимая проверка')+tail
    if page.read_text()!=result:
        page.write_text(result)
    return idea,html,example
