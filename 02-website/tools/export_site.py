# -*- coding: utf-8 -*-
"""Conversion ponctuelle de la maquette apercu-F en site de production (02-website/site/).

Ce script n'est PAS nécessaire pour maintenir le site : une fois exporté, le dossier
02-website/site/ est la source, modifiée à la main. Il ne sert qu'à refaire l'export
si la maquette évolue beaucoup (attention : il écrase alors les retouches manuelles).
"""
import json, re, shutil, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "01-branding/maquettes/apercu-F"
FONTS = ROOT / "03-commercial/print-sources/fonts"
OUT = ROOT / "02-website/site"
PUB = OUT / "public"

TITLE_FR = "Robin Borreil — Partenaire numérique des petites entreprises, Pays basque"
TITLE_EN = "Robin Borreil — Digital partner for small businesses, Basque Country"
DESC = ("Site internet, fiche Google et outils simples pour les artisans, commerçants et petites "
        "entreprises du Pays basque. Appel de 15 minutes, puis visite gratuite à Bayonne, Anglet ou Biarritz.")

FONT_FACES = "\n".join(
    f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;"
    f"src:url('../fonts/{slug}-latin-{w}-normal.woff2') format('woff2')}}"
    for fam, slug, ws in [("Unbounded", "unbounded", (500, 600, 700)), ("Onest", "onest", (400, 500, 600, 700))]
    for w in ws)


def die(msg):
    sys.exit("ERREUR : " + msg)


def replace_once(s, old, new, label):
    if s.count(old) != 1:
        die(f"{label} : motif trouvé {s.count(old)} fois")
    return s.replace(old, new)


# ---------------------------------------------------------------- accueil
def export_index():
    s = (SRC / "index.html").read_text(encoding="utf-8")
    head, body = s.split("</head>", 1)

    # CSS
    css = re.search(r"<style>(.*?)</style>", head, re.S).group(1)
    css = re.sub(r"^\s*/\*.*?\*/\s*", "", css, count=1, flags=re.S)  # notes de conception
    css = ("/* Feuille de style du site robinborreil.fr — voir README.md, section « Couleurs ». */\n"
           + FONT_FACES + "\n" + css.strip() + "\n"
           + "/* Champ piège anti-robots du questionnaire, et message d'envoi réussi. */\n"
           + ".hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}\n"
           + ".warn.ok{border-color:var(--mi);background:color-mix(in srgb,var(--mi) 30%,transparent)}\n")
    (PUB / "css/site.css").write_text(css, encoding="utf-8")

    early = re.search(r"<script>\(function\(\)\{var t=null.*?</script>", head, re.S).group(0)
    new_head = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE_FR}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://robinborreil.fr/">
<meta property="og:type" content="website">
<meta property="og:title" content="Robin Borreil — Plus de clients, moins de temps perdu">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="https://robinborreil.fr/">
<meta property="og:locale" content="fr_FR">
<link rel="icon" type="image/png" href="img/favicon-96.png">
<link rel="preload" href="fonts/unbounded-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/onest-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"ProfessionalService","name":"Robin Borreil",
"description":"Partenaire numérique des petites entreprises : site internet, fiche Google, outils simples.",
"url":"https://robinborreil.fr/","telephone":"+33777890103","email":"contact@robinborreil.fr",
"areaServed":["Bayonne","Anglet","Biarritz","Pays basque","France"],
"address":{{"@type":"PostalAddress","addressRegion":"Pyrénées-Atlantiques","addressCountry":"FR"}},
"founder":{{"@type":"Person","name":"Robin Borreil"}}}}
</script>
<!-- Lit le thème et la langue choisis avant l'affichage, pour éviter un flash. -->
{early}
"""
    head = new_head

    # Bandeau de maquette, liens « à venir »
    body = re.sub(r'<div class="note">.*?</div>\n', "", body, count=1)
    body = replace_once(body, '<a href="#" data-soon="La page Ateliers (programmes, dates, fiches PDF) arrive avec le site.">Ateliers</a>\n',
                        '<a href="#faq">Questions</a>\n', "nav Ateliers")
    body = replace_once(body, '<a href="#" data-soon="La page Ateliers (programmes, dates, fiches PDF) arrive avec le site." class="item">Ateliers <span aria-hidden="true">→</span></a>\n',
                        "", "tiroir Ateliers")
    if "data-soon" in body.split("<script>", 1)[0]:
        die("il reste un lien data-soon dans la page")

    # Scripts
    scripts = re.findall(r"<script>(.*?)</script>", body, re.S)
    if len(scripts) != 4:
        die(f"4 scripts attendus, {len(scripts)} trouvés")
    main_js, carousel_js, anim_js, i18n_js = scripts

    # Questionnaire : envoi réel
    main_js = replace_once(main_js,
        "      '<div class=\"warn\"><strong>Aperçu de maquette :</strong> rien n\\'a été envoyé. Sur le vrai site, je reçois votre demande et je vous appelle sous 48 h ouvrées pour un premier échange de 15 minutes.</div>'+\n",
        "      '<div class=\"warn\" id=\"sendst\" role=\"status\">Envoi de votre demande…</div>'+\n", "bloc maquette")
    main_js = replace_once(main_js, "    $('#dlg-t').focus();\n  }\n}",
        "    $('#dlg-t').focus();\n    send();\n  }\n}", "appel send()")
    main_js = replace_once(main_js, "      A.nom=n;A.email=em;A.tel=t;A.ent=$('#f-c').value.trim();i++;render();",
        "      A.nom=n;A.email=em;A.tel=t;A.ent=$('#f-c').value.trim();A.hp=$('#f-w').value;i++;render();", "honeypot")
    main_js = replace_once(main_js,
        "'<label class=\"chk\"><input type=\"checkbox\" id=\"f-ok\">",
        "'<div class=\"hp\" aria-hidden=\"true\"><label for=\"f-w\">Site web</label><input id=\"f-w\" tabindex=\"-1\" autocomplete=\"off\"></div>'+\n      '<label class=\"chk\"><input type=\"checkbox\" id=\"f-ok\">", "champ piège")
    main_js = replace_once(main_js, "function reco(){", SEND_JS + "\nfunction reco(){", "fonction send")
    main_js = replace_once(main_js, "function openD(e){if(e)e.preventDefault();",
        "function openD(e){if(e)e.preventDefault();if(!window.__rbOpened)window.__rbOpened=Date.now();", "horodatage")

    # Langue : dictionnaire dans un fichier à part, lisible
    m = re.search(r"var D=(\{.*?\}), P=(\[.*?\]), L=0", i18n_js, re.S)
    D = json.loads(m.group(1)); P = json.loads(m.group(2))
    D = {k: v[0] for k, v in D.items()}
    D.update(EXTRA_EN)
    for k in ["Aperçu de maquette, version F : photos à venir, le formulaire n'envoie rien.", "Aperçu de maquette :",
              "rien n'a été envoyé. Sur le vrai site, je reçois votre demande et je vous appelle sous 48 h ouvrées pour un premier échange de 15 minutes.",
              "La page Ateliers (programmes, dates, fiches PDF) arrive avec le site.", "Les guides pratiques seront publiés avec le site.",
              "Page Artisans : arrive avec le site.", "Page Restaurants et hébergements : arrive avec le site.",
              "Rédigée dès réception du statut juridique et du SIRET.", "Rédigées dès réception du statut juridique et du SIRET.",
              "Rédigées à partir des conditions des abonnements, après relecture juridique."]:
        D.pop(k, None)
    lines = ["/* Traductions anglaises de la page d'accueil.",
             "   Clé = le texte français EXACT de index.html ; valeur = sa traduction.",
             "   Si vous modifiez un texte français dans index.html, modifiez aussi sa clé ici,",
             "   sinon ce texte restera en français dans la version anglaise. Voir README.md. */",
             "window.RB_EN = {"]
    items = list(D.items())
    for n, (k, v) in enumerate(items):
        lines.append(f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" + ("," if n < len(items) - 1 else ""))
    lines.append("};")
    lines.append("/* Textes qui contiennent une partie variable (numéro de question, prénom). */")
    lines.append("window.RB_EN_PATTERNS = [")
    for n, (a, b) in enumerate(P):
        lines.append(f"  [{json.dumps(a, ensure_ascii=False)}, {json.dumps(b[0], ensure_ascii=False)}]" + ("," if n < len(P) - 1 else ""))
    lines.append("];")
    (PUB / "js/i18n-en.js").write_text("\n".join(lines) + "\n", encoding="utf-8")

    i18n_js = i18n_js[:m.start()] + "var D=window.RB_EN||{}, P=window.RB_EN_PATTERNS||[], L=0" + i18n_js[m.end():]
    i18n_js = i18n_js.replace("I={fr:-1,en:0}", "I={fr:-1,en:0}")
    i18n_js = replace_once(i18n_js, "var v=D[k];if(v)return v[L];", "var v=D[k];if(v!==undefined)return v;", "lecture D")
    i18n_js = re.sub(r"return P\[i\]\[1\]\[L\]", "return P[i][1]", i18n_js)
    if "P[i][1]" not in i18n_js:
        die("motif P[i][1] introuvable")
    i18n_js = replace_once(i18n_js, "document.title=L<0?'Robin Borreil — Aperçu F':'Robin Borreil — Preview F';",
                           f"document.title=L<0?'{TITLE_FR}':'{TITLE_EN}';", "titre")

    site_js = ("/* Scripts du site robinborreil.fr : menu, questionnaire de rappel, carrousel,\n"
               "   animations, langue et thème. Voir README.md. */\n\n"
               "/* ---- Menu mobile et questionnaire de rappel ---- */\n" + main_js.strip() +
               "\n\n/* ---- Carrousel des réalisations ---- */\n" + carousel_js.strip() +
               "\n\n/* ---- Apparition des blocs au défilement ---- */\n" + anim_js.strip() +
               "\n\n/* ---- Langue (FR/EN) et thème (clair/sombre) ---- */\n" + i18n_js.strip() + "\n")
    (PUB / "js/site.js").write_text(site_js, encoding="utf-8")

    body = re.sub(r"<script>.*?</script>\n?", "", body, flags=re.S)
    body = body.replace("</body>", '<script src="js/i18n-en.js"></script>\n<script src="js/site.js"></script>\n</body>')
    (PUB / "index.html").write_text(head + "</head>" + body, encoding="utf-8")


SEND_JS = r"""function send(){
  const st=$('#sendst');
  const R={};Q.forEach(q=>{R[q.t]=q.o[A[q.k]]});
  const data={type:'rappel',nom:A.nom,email:A.email,tel:A.tel,entreprise:A.ent,reponses:R,consentement:true,
    website:A.hp||'',delai:Date.now()-(window.__rbOpened||Date.now()),langue:document.documentElement.lang};
  fetch('/.netlify/functions/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
    .then(r=>r.json().then(j=>({ok:r.ok&&j.ok})))
    .catch(()=>({ok:false}))
    .then(res=>{
      st.classList.toggle('ok',res.ok);
      st.textContent=res.ok?'Votre demande est bien envoyée. Je vous appelle sous 48 h ouvrées pour un premier échange de 15 minutes.'
        :'L\'envoi n\'a pas fonctionné. Appelez-moi au 07 77 89 01 03 ou écrivez à contact@robinborreil.fr.';
    });
}"""

EXTRA_EN = {
    "Envoi de votre demande…": "Sending your request…",
    "Votre demande est bien envoyée. Je vous appelle sous 48 h ouvrées pour un premier échange de 15 minutes.":
        "Your request has been sent. I'll call you within 2 working days for a first 15-minute chat.",
    "L'envoi n'a pas fonctionné. Appelez-moi au 07 77 89 01 03 ou écrivez à contact@robinborreil.fr.":
        "Sending failed. Call me on +33 7 77 89 01 03 or write to contact@robinborreil.fr.",
    "Questions": "FAQ",
    "Site web": "Website",
}


# ---------------------------------------------------------------- pages légales
def export_legal():
    css_done = False
    for name in ["mentions-legales", "confidentialite", "cgv"]:
        s = (SRC / f"{name}.html").read_text(encoding="utf-8")
        css = re.search(r"<style>(.*?)</style>", s, re.S).group(1)
        if not css_done:
            (PUB / "css/legal.css").write_text("/* Pages légales — voir README.md. */\n" + FONT_FACES + "\n" + css.strip() + "\n.lead-note{color:var(--muted);font-size:14px;margin:12px 0 0}\n", encoding="utf-8")
            css_done = True
        s = re.sub(r"<style>.*?</style>", '<link rel="stylesheet" href="css/legal.css">', s, flags=re.S)
        s = re.sub(r'<link rel="preconnect"[^>]*>\n<link href="https://fonts.googleapis.com[^>]*>\n', "", s)
        s = s.replace('<meta name="robots" content="noindex">\n', "")
        s = re.sub(r'<div class="note">.*?</div>\n', "", s, count=1, flags=re.S)
        s = re.sub(r'<div class="sim"><strong>Simulation\.</strong> (?:Ce texte|Version).*?</div>\n', "", s, flags=re.S)
        s = re.sub(r'<div class="sim"><strong>Simulation\.</strong> (?:This text|Preview).*?</div>\n',
                   '<p class="lead-note">This English version is a translation provided for convenience. In case of discrepancy, the French version prevails.</p>\n', s, flags=re.S)
        js = re.findall(r"<script>(.*?)</script>", s, re.S)
        if len(js) != 2:
            die(f"{name} : 2 scripts attendus")
        if name == "mentions-legales":
            (PUB / "js/legal.js").write_text("/* Pages légales : thème et langue. Le titre anglais est lu dans <html data-title-en>. */\n" +
                js[1].strip().replace("en:'Legal notice · Robin Borreil'", "en:document.documentElement.dataset.titleEn") + "\n", encoding="utf-8")
        title_en = re.search(r"en:'([^']*)'", js[1]).group(1)
        s = s.replace('<html lang="fr">', f'<html lang="fr" data-title-en="{title_en}">', 1)
        s = s.replace("<script>" + js[1] + "</script>", '<script src="js/legal.js"></script>')
        s = s.replace("<!DOCTYPE html>", "<!DOCTYPE html>", 1)
        if "Simulation" in s or "googleapis" in s:
            die(f"{name} : reste de maquette")
        (PUB / f"{name}.html").write_text(s, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(PUB)
    for d in ["css", "js", "fonts", "img"]:
        (PUB / d).mkdir(parents=True, exist_ok=True)
    for f in (SRC / "img").iterdir():
        shutil.copy(f, PUB / "img" / f.name)
    for f in FONTS.glob("*.woff2"):
        shutil.copy(f, PUB / "fonts" / f.name)
    export_index()
    export_legal()
    for f in (pathlib.Path(__file__).parent / "fichiers-fixes").iterdir():
        shutil.copy(f, PUB / f.name)
    print("Export terminé :", PUB)


if __name__ == "__main__":
    main()
