"""Playwright test. Serve docs/ with python -m http.server 3487 --directory docs
or pass a deployed site URL as the first argument.
"""
import shutil
import sys
from playwright.sync_api import sync_playwright, expect

ROOT = sys.argv[1].rstrip('/') if len(sys.argv) > 1 else 'http://127.0.0.1:3487'


def check(page, width, height):
    page.set_viewport_size(dict(width=width, height=height))
    page.goto(ROOT + '/seventh-spring.ru.html#part-5')
    for lang in ('ru', 'en'):
        other = 'en' if lang == 'ru' else 'ru'
        expect(page.locator('html')).to_have_attribute('lang', lang)
        page.evaluate('document.fonts.ready')
        # Exercise the actual cascade and layout, including the shared reader CSS.
        anchors = page.locator('article h2 a[id], article h3 a[id]')
        ids = anchors.evaluate_all('nodes => nodes.map(n => n.id)')
        assert ids and 'ch-5-7' in ids
        link = page.locator(f'.mast .langs a[lang="{other}"]')
        for anchor in ids:
            page.evaluate("id => document.getElementById(id).scrollIntoView()", anchor)
            expect(link).to_be_in_viewport()
            expect(link).to_have_js_property('hash', '#' + anchor)
        link.click()
        expect(page.locator('html')).to_have_attribute('lang', other)
        assert page.url.endswith('#ch-5-7'), page.url
        expect(page.locator('h3:has(#ch-5-7)')).to_be_in_viewport()
        print(width, lang, len(ids), 'anchors and final chapter OK')

    page.locator('a[href="#contents"]').last.click()
    page.locator('a[href="#part-5"]').click()
    for lang in ('en', 'ru'):
        link = page.locator(f'.mast .langs a[lang="{lang}"]')
        expect(link).to_have_js_property('hash', '#part-5')
        link.click()
        expect(page.locator('html')).to_have_attribute('lang', lang)
        assert page.url.endswith('#part-5'), page.url
        expect(page.locator('h2:has(#part-5)')).to_be_in_viewport()
    print(width, 'contents and Part Five round trip OK')


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        for size in [(1280, 800), (390, 844)]:
            tab = browser.new_page()
            check(tab, *size)
            tab.close()
        browser.close()
