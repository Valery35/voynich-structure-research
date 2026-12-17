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
        assert nav in page and '421.html' in page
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
        assert not re.search(r'перфокарт|punched cards|600 years of debugging|допрошен|interrogated and executed|Пасхе|by Easter|Matteo|Bartolomeo|Пишем за еду|stories/contract',text,re.I),p
    for p in [story,f'README{suffix}.md',f'research/{lang}/astra-1.md']:
        for link in re.findall(r'\]\(([^)#]+)',read(p)):
            if ':' not in link:assert (base/p).parent.joinpath(link).exists(),(p,link)
print('Editorial checks passed (RU, EN)')
