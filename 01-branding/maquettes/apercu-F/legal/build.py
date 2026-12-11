# -*- coding: utf-8 -*-
"""Assemble les pages légales simulées (mentions, confidentialité, CGV) à partir des fragments *.frag.html."""
import re, pathlib
HERE = pathlib.Path(__file__).parent
OUT = HERE.parent
MAJ = "9 décembre 2026"

def todo(s):  # [[texte]] -> élément à compléter
    return re.sub(r"\[\[(.+?)\]\]", r'<mark class="todo">\1</mark>', s)

def nbsp(s):
    s = re.sub(r"(\d) (€|%|h\b|min\b|jours|mois|ans\b)", "\\1\u00a0\\2", s)
    s = re.sub(r"(\d) (\d{3})\b", "\\1\u00a0\\2", s)
    return s

TPL = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Robin Borreil</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="img/favicon-96.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Onest:wght@400;500;600;700&display=swap" rel="stylesheet">
<script>(function(){{var t=null,l=null;try{{t=localStorage.getItem('rb-theme');l=localStorage.getItem('rb-lang')}}catch(e){{}}
if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t);window.__rbLang=l;if(l==='en')document.documentElement.lang='en';}})();</script>
<style>
:root{{color-scheme:light;--ink:#111114;--paper:#FFFFFF;--body:#33333D;--muted:#5A5A66;--line:#E6E6EA;--soft:#F4F4F1;--or:#FF5A1F;--todo:#FFE7A3;--todo-ink:#4A3500}}
html[data-theme=dark]{{color-scheme:dark;--ink:#F3F1EC;--paper:#111114;--body:#D2D2DA;--muted:#A3A3AE;--line:#2E2E36;--soft:#1D1D23;--todo:#5A4300;--todo-ink:#FFE7A3}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--paper);color:var(--body);font:17px/1.65 'Onest',system-ui,sans-serif}}
a{{color:var(--ink)}}
.wrap{{max-width:820px;margin:0 auto;padding-inline:24px}}
.note{{background:var(--ink);color:var(--paper);font-size:13px;text-align:center;padding:8px 16px}}
header{{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--line)}}
.top{{display:flex;align-items:center;gap:12px;min-height:68px}}
.top img{{width:40px;height:40px;border-radius:10px;display:block}}
.back{{margin-left:auto;font-weight:600;font-size:15px;text-decoration:none;padding:10px 16px;border-radius:999px;background:var(--soft);color:var(--ink)}}
.theme{{width:42px;height:42px;border-radius:50%;border:0;background:var(--soft);color:var(--ink);display:grid;place-items:center;cursor:pointer}}
.theme .sun{{display:none}}html[data-theme=dark] .theme .sun{{display:block}}html[data-theme=dark] .theme .moon{{display:none}}
main{{padding:48px 0 72px}}
h1{{font-family:'Unbounded',system-ui,sans-serif;font-weight:700;font-size:clamp(30px,5vw,44px);line-height:1.1;letter-spacing:-.02em;color:var(--ink);margin:0}}
.maj{{color:var(--muted);font-size:14px;margin:12px 0 0}}
.sim{{margin:28px 0 8px;padding:16px 18px;border-radius:16px;background:var(--soft);border-left:4px solid var(--or);font-size:15px}}
.sim strong{{color:var(--ink)}}
.toc{{margin:28px 0 0;padding:18px 22px;border:1px solid var(--line);border-radius:16px;font-size:15px}}
.toc ol{{margin:6px 0 0;padding-left:20px;columns:2;column-gap:28px}}
.toc li{{break-inside:avoid;margin:2px 0}}
h2{{font-family:'Unbounded',system-ui,sans-serif;font-weight:600;font-size:20px;line-height:1.25;color:var(--ink);margin:44px 0 10px;scroll-margin-top:90px}}
h3{{font-size:17px;color:var(--ink);margin:22px 0 6px}}
p{{margin:0 0 12px}}
ul,ol{{margin:0 0 14px;padding-left:22px}}
li{{margin:4px 0}}
dl{{display:grid;grid-template-columns:minmax(150px,30%) 1fr;gap:8px 18px;margin:0 0 16px}}
dt{{font-weight:600;color:var(--ink)}}dd{{margin:0}}
.tbl{{overflow-x:auto;margin:6px 0 18px}}
table{{border-collapse:collapse;width:100%;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}}
th{{color:var(--ink);background:var(--soft);font-weight:600}}
mark.todo{{background:var(--todo);color:var(--todo-ink);padding:1px 6px;border-radius:6px;font-weight:600}}
.box{{padding:16px 18px;border-radius:16px;background:var(--soft);margin:8px 0 16px}}
.form{{border:2px dashed var(--line);border-radius:16px;padding:18px;margin:10px 0 16px}}
footer{{border-top:1px solid var(--line);padding:24px 0 40px;font-size:14px;color:var(--muted)}}
footer nav{{display:flex;flex-wrap:wrap;gap:18px;margin-top:8px}}
footer a[aria-current]{{font-weight:700;text-decoration:none}}
html[lang=en] .L-fr,html:not([lang=en]) .L-en,html[lang=en] .t-fr,html:not([lang=en]) .t-en{{display:none}}
.lang{{display:flex;background:var(--soft);border-radius:999px;padding:3px}}
.lang button{{border:0;background:transparent;font:600 13px 'Onest',sans-serif;min-width:38px;height:36px;border-radius:999px;cursor:pointer;color:var(--muted)}}
.lang button[aria-pressed=true]{{background:var(--ink);color:var(--paper)}}
.lang button:focus-visible,.theme:focus-visible{{outline:3px solid var(--or);outline-offset:2px}}
@media (max-width:640px){{dl{{grid-template-columns:1fr;gap:2px 0}}dd{{margin-bottom:10px}}.toc ol{{columns:1}}.back{{padding:9px 12px;font-size:14px}}main{{padding-top:32px}}}}
@media print{{header,.note,footer nav,.theme{{display:none}}body{{background:#fff;color:#000}}}}
</style>
</head>
<body>
<div class="note"><span class="t-fr">Aperçu de maquette, version F : pages légales simulées, à faire relire avant publication.</span><span class="t-en">Mock-up preview, version F: simulated legal pages, to be reviewed before publication.</span></div>
<header><div class="wrap top">
<a href="index.html" aria-label="Robin Borreil, retour à l'accueil"><img src="img/logo-rb.png" alt="" width="40" height="40"></a>
<a class="back" href="index.html"><span class="t-fr">← Retour au site</span><span class="t-en">← Back to site</span></a>
<div class="lang" role="group" aria-label="Langue / Language"><button type="button" data-lang="fr" aria-pressed="true" lang="fr">FR</button><button type="button" data-lang="en" aria-pressed="false" lang="en">EN</button></div>
<button type="button" class="theme" id="theme" aria-label="Changer de thème"><svg class="moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
</div></header>
<main class="wrap">
<div lang="fr" class="L-fr">
<h1>{title}</h1>
<p class="maj">Dernière mise à jour : {maj}</p>
<div class="sim"><strong>Simulation.</strong> Ce texte est un modèle rédigé à partir des informations connues (micro-entreprise, offres et prix du catalogue). Les éléments <mark class="todo">surlignés</mark> sont à compléter. À faire relire par un juriste avant toute mise en ligne.</div>
{toc}
{body}
</div>
<div lang="en" class="L-en">
<h1>{title_en}</h1>
<p class="maj">Last updated: {maj_en}</p>
<div class="sim"><strong>Simulation.</strong> This text is a template based on known information (micro-enterprise, offers and prices from the catalogue). <mark class="todo">Highlighted</mark> items are to be completed. To be reviewed by a lawyer before going live. This English version is a translation provided for convenience: in case of discrepancy, the French version prevails.</div>
{toc_en}
{body_en}
</div>
</main>
<footer><div class="wrap">
<div><span class="t-fr">© 2026 Robin Borreil EI · Prix HT, TVA non applicable, art. 293 B du CGI</span><span class="t-en">© 2026 Robin Borreil EI · Prices excl. VAT, VAT not applicable, art. 293 B of the French tax code</span></div>
<nav aria-label="Pages légales"><a href="mentions-legales.html"{c1}><span class="t-fr">Mentions légales</span><span class="t-en">Legal notice</span></a><a href="confidentialite.html"{c2}><span class="t-fr">Confidentialité</span><span class="t-en">Privacy</span></a><a href="cgv.html"{c3}><span class="t-fr">Conditions générales de vente</span><span class="t-en">Terms and conditions</span></a><a href="index.html"><span class="t-fr">Accueil</span><span class="t-en">Home</span></a></nav>
</div></footer>
<script>
(function(){{var th=document.getElementById('theme');th.addEventListener('click',function(){{var t=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',t);try{{localStorage.setItem('rb-theme',t)}}catch(e){{}}}});
var T={{fr:document.title,en:'{title_en} · Robin Borreil'}};
function setLang(l){{document.documentElement.lang=l;document.title=T[l];document.querySelectorAll('.lang button').forEach(function(b){{b.setAttribute('aria-pressed',String(b.dataset.lang===l))}});th.setAttribute('aria-label',l==='en'?'Change theme':'Changer de thème');try{{localStorage.setItem('rb-lang',l)}}catch(e){{}}}}
document.querySelectorAll('.lang button').forEach(function(b){{b.addEventListener('click',function(){{setLang(b.dataset.lang)}})}});
setLang(window.__rbLang==='en'?'en':'fr');
function jump(){{if(location.hash&&document.documentElement.lang==='en'){{var h=location.hash.slice(1),t=document.getElementById(h.indexOf('en-')===0?h:'en-'+h);if(t)t.scrollIntoView()}}
else if(location.hash.indexOf('#en-')===0){{var f=document.getElementById(location.hash.slice(4));if(f)f.scrollIntoView()}}}}
if(document.readyState==='complete')jump();else addEventListener('load',function(){{setTimeout(jump,0)}});}})();
</script>
</body>
</html>
"""

PAGES = [("mentions-legales", "Mentions légales", "Legal notice"), ("confidentialite", "Politique de confidentialité", "Privacy policy"), ("cgv", "Conditions générales de vente", "Terms and conditions of sale")]
MAJ_EN = "9 December 2026"

def mktoc(body, label):
    heads = re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', body)
    if len(heads) <= 4: return ""
    return f'<nav class="toc" aria-label="{label}"><strong>{label}</strong><ol>' + "".join(f'<li><a href="#{a}">{re.sub(r"^[0-9]+\. ", "", t)}</a></li>' for a, t in heads) + "</ol></nav>"

for i, (slug, title, title_en) in enumerate(PAGES):
    body = (HERE / f"{slug}.frag.html").read_text(encoding="utf-8")
    body_en = (HERE / f"{slug}.en.frag.html").read_text(encoding="utf-8")
    toc_en = mktoc(body_en, "Contents")
    heads = re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', body)
    toc = ""
    if len(heads) > 4:
        toc = '<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol>' + "".join(f'<li><a href="#{a}">{re.sub(r"^[0-9]+\. ", "", t)}</a></li>' for a, t in heads) + "</ol></nav>"
    cur = ['', '', '']; cur[i] = ' aria-current="page"'
    html = TPL.format(title=title, maj=MAJ, toc=toc, body=nbsp(todo(body)), title_en=title_en, maj_en=MAJ_EN, toc_en=toc_en, body_en=todo(body_en), c1=cur[0], c2=cur[1], c3=cur[2])
    (OUT / f"{slug}.html").write_text(html, encoding="utf-8")
    print(slug, len(html))
