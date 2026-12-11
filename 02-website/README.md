# 02-website

- `site/` : **le site robinborreil.fr prêt à déployer** (HTML, CSS et JS simples, sans étape de construction). C'est la source à modifier à la main. Mode d'emploi : `site/README.md`.
- `tools/export_site.py` : conversion ponctuelle de la maquette `01-branding/maquettes/apercu-F/` vers `site/`. À ne relancer que pour repartir de la maquette : il **écrase** `site/public/` (les retouches manuelles seraient perdues). `tools/fichiers-fixes/` contient les fichiers copiés tels quels (_redirects, robots.txt, sitemap.xml, 404.html).

Choix technique (11/12/2026) : HTML statique plutôt qu'Astro, pour que le site reste modifiable sans outil de construction.
