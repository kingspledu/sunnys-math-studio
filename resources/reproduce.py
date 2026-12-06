"""Rebuild the web edition PDFs with locally bundled MathJax.
pip install playwright pypdf
python -m playwright install chromium
python resources/reproduce.py
"""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto((ROOT / 'index.html').as_uri())
    for mode, name, count in [('workbook', 'Sunnys_Math_3.1-5.6_Expanded_Workbook', 180), ('answers', 'Sunnys_Math_3.1-5.6_Answer_Key', 90)]:
        page.select_option('#mode', mode)
        page.click('#generate')
        page.wait_for_function("!document.querySelector('#print').disabled", timeout=180000)
        assert page.locator('.sheet').count() == count
        assert page.locator('mjx-merror').count() == 0
        overflow = page.evaluate("""() => [...document.querySelectorAll('.problem')].filter(e=>e.scrollHeight>e.clientHeight+2 || e.scrollWidth>e.clientWidth+2).map(e=>e.textContent)""")
        assert not overflow, overflow
        data=page.evaluate('records')
        assert len(data)==1800
        page.pdf(path=str(ROOT/'downloads'/(name+'.pdf')), prefer_css_page_size=True, print_background=True)
        assert len(PdfReader(ROOT/'downloads'/(name+'.pdf')).pages)==count
        page.screenshot(path=str(ROOT/'resources'/(mode+'-preview.png')),full_page=False)
        print(mode, count, 'pages; 1800 questions; no MathJax errors or overflowing questions')
    (ROOT/'resources'/'questions-seed-311056.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    browser.close()
