import sys
from playwright.sync_api import sync_playwright
src,pdf=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':900,'height':1200})
    pg.goto(__import__('pathlib').Path(src).resolve().as_uri()); pg.wait_for_timeout(800)
    pg.evaluate("document.fonts.ready")
    over=pg.evaluate("""[...document.querySelectorAll('.page')].map((p,i)=>{const r=p.getBoundingClientRect();let m=0;p.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect();if(b.height>0)m=Math.max(m,b.bottom-r.top)});return [i+1,Math.round(r.height),Math.round(m)]})""")
    print('pages (n, hauteur, contenu max):',over)
    print('fonts:',pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+f.weight).join(', ')"))
    pg.emulate_media(media='print')
    pg.pdf(path=pdf,format='A4',print_background=True,prefer_css_page_size=True)
    b.close()
