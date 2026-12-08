import sys
from playwright.sync_api import sync_playwright
src,pdf=sys.argv[1],sys.argv[2]
foot='<div style="width:100%;font-size:8px;color:#55555F;padding:0 16mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Robin Borreil · Mise en pratique et formation client · document interne</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.goto(__import__('pathlib').Path(src).resolve().as_uri()); pg.wait_for_timeout(800); pg.evaluate("document.fonts.ready")
    pg.emulate_media(media='print')
    pg.pdf(path=pdf,format='A4',print_background=True,display_header_footer=True,header_template='<div></div>',footer_template=foot,margin={'top':'16mm','bottom':'18mm','left':'16mm','right':'16mm'})
    b.close()
