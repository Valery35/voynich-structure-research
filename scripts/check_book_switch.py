"""Playwright test. Serve docs/ with python -m http.server 3487 --directory docs
or pass a deployed site URL as the first argument.
"""
import shutil
import sys
from playwright.sync_api import sync_playwright, expect

ROOT = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'http://127.0.0.1:3487'


def check(page, width, height):
    page.set_viewport_size(dict(width=width, height=height))
    page.goto(ROOT + '/seventh-spring.ru.html')
    ids = page.locator('article h2 a[id], article h3 a[id]').evaluate_all(
        'nodes => nodes.map(n => n.id)')
    assert len(ids) == 57 and ids[-1] == 'ch-7-7'
    for anchor in ids:
        if anchor.startswith('part-'):
            page.locator('a[href="#contents"]').last.click()
            page.locator(f'a[href="#{anchor}"]').click()
        else:
            page.evaluate("id => document.getElementById(id).scrollIntoView()", anchor)
        for lang in ('en', 'ru'):
            link = page.locator(f'.mast .langs a[lang="{lang}"]')
            expect(link).to_be_in_viewport()
            expect(link).to_have_js_property('hash', '#' + anchor)
            link.click()
            expect(page.locator('html')).to_have_attribute('lang', lang)
            assert page.url.endswith('#' + anchor), page.url
            page.evaluate('document.fonts.ready')
            heading = page.locator(f'article :is(h2,h3):has(#{anchor})')
            expect(heading).to_be_in_viewport()
            assert heading.bounding_box()['y'] >= page.locator('.mast').bounding_box()['height'] - 1, (width, lang, anchor)
        if anchor.endswith('-7'):
            print(width, anchor, 'round trip OK', flush=True)
    print(width, len(ids), 'round trips OK')


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        for size in [(1280, 800), (390, 844)]:
            tab = browser.new_page()
            check(tab, *size)
            tab.close()
        browser.close()
