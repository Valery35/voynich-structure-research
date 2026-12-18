"""Regression checks for editorial decision 01. Manual review remains necessary."""
from pathlib import Path
import re
base=Path(__file__).resolve().parents[1]
def read(p):return (base/p).read_text()
for lang,suffix,home in [('ru','.ru','ru'),('en','','index')]:
    nav=f'literature{suffix}.html'
    story=f'stories/README{suffix}.md'
    intro=read(f'README{suffix}.md')
    assert story in intro and f'research/{lang}/astra-1.md' in intro
    assert '600 years of debugging' in read(story)
    for name in (home,'report'+suffix):
        page=read(f'docs/{name}.html')
        table = '421.html?ru' if lang == 'ru' else '421.html'
        assert nav in page and f'href="{table}"' in page, (name, table)
        assert (base/'docs/421.html').is_file()
    report = read(f'docs/report{suffix}.html')
    appendix = read(f'docs/appendix{suffix}.html')
    for section in ('copies','hands','errors','trial','selection','canon'):
        assert f'href="appendix{suffix}.html#{section}"' in report, (lang, section)
        assert f'id="{section}"' in appendix, (lang, section)
    assert 'startup'+suffix+'.html#ch3' in read('docs/report'+suffix+'.html')
    assert 'id="ch3"' in read('docs/startup'+suffix+'.html')
    assert 'essay.html#'+lang in read('docs/'+nav)
    for p in [f'README{suffix}.md',f'docs/report{suffix}.html',f'docs/{home}.html',
              *[f'research/{lang}/{f}.md' for f in ('astra-1','memory','production')]]:
        text=read(p)
        if p.endswith("production.md"):
            note=text.rsplit("\n---\n",1)[1]
            anchor=note.split("matteo"+suffix+".html#")[1].split(")")[0]
            assert 'id="'+anchor+'"' in read('docs/matteo'+suffix+'.html')
            text=text.replace('matteo'+suffix+'.html#'+anchor,'')
        assert not re.search(r'Воображаемая сцена|An imaginary scene|перфокарт|punched cards|600 years of debugging|допрошен|interrogated and executed|Пасхе|by Easter|Matteo|Bartolomeo|Пишем за еду|stories/contract',text,re.I),p
    for p in [story,f'README{suffix}.md',f'research/{lang}/astra-1.md']:
        for link in re.findall(r'\]\(([^)#]+)',read(p)):
            if ':' not in link:assert (base/p).parent.joinpath(link).exists(),(p,link)
print('Editorial checks passed (RU, EN)')

# Literary pages point to the matching report section instead of individual sources.
from urllib.parse import urlsplit
for suffix in ('.ru',''):
    report = 'report'+suffix+'.html'
    scientific = read('docs/'+report)
    for section in ('sources','copies','hands','errors','trial','selection','canon'):
        assert f'id="{section}"' in scientific, section
    for name in ('literature','play','story','startup','matteo','essay/ASTRA'):
        page=read('docs/'+name+('' if name=='essay/ASTRA' else suffix)+'.html')
        assert report+'#sources' in page, name
        for href in re.findall(r'href="([^"]+)"',page):
            url=urlsplit(href)
            if url.netloc:
                assert url.netloc=='astra-voynich.burblingblock8.chatgpt.site' or (
                    url.netloc=='github.com' and url.path.endswith(('/Valery35/voynich-structure-research','/AUTHORS.md','/BRAND.md','/docs','/essay/en.md','/essay/ru.md','/ASTRA-exam.zip'))
                ), (name,href)
            if url.path.endswith(report) and url.fragment:
                assert f'id="{url.fragment}"' in scientific,href
    for url in ('collections.library.yale.edu','getty.edu','voynich.nu/writing','voynich.nu/q03','github.com/OpenITI','journals.plos.org','2107.02858','1407.6639','letters.html#mm65','paper16.pdf','sources.html#wide'):
        assert url in scientific,url
print('Source and cross-reference checks passed (RU, EN)')
