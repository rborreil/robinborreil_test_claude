# Sources des documents imprimables

| Document | Source | PDF |
| --- | --- | --- |
| Plaquette des offres (6 pages A4) | `plaquette-offres.html` | `exports/plaquette-offres.pdf` |
| Guides d'intervention (13 pages, interne : déroulés courts) | `guides-intervention.html` | `exports/guides-intervention.pdf` |
| Manuel d'intervention (25 pages, interne : la matière) | `manuel-intervention.html` | `exports/manuel-intervention.pdf` |
| Mise en pratique et formation client (21 pages, interne : approche et programmes) | `formation-client.html` | `exports/formation-client.pdf` |
| Recettes techniques (27 pages, interne : pas à pas outils, réglages, code) | `recettes-techniques.html` | `exports/recettes-techniques.pdf` |
| Stratégie et offres (26 pages, interne : positionnement, offres, abonnements, acquisition, secteurs, revue critique, site) | `strategie-offres.html` | `exports/strategie-offres.pdf` |

Style commun : `print-base.css` (direction F : Unbounded + Onest, orange, lilas, menthe). Les polices sont incluses dans `fonts/` (licence SIL Open Font License), il n'y a donc aucune dépendance réseau.

## Régénérer un PDF

```
pip install playwright && playwright install chromium
python3 render.py plaquette-offres.html ../../exports/plaquette-offres.pdf
python3 render_flow.py manuel-intervention.html ../../exports/manuel-intervention.pdf
python3 render_fc.py formation-client.html ../../exports/formation-client.pdf
python3 render_rt.py recettes-techniques.html ../../exports/recettes-techniques.pdf
python3 build_so.py   # après modification des fichiers Markdown
python3 render_so.py strategie-offres.html ../../exports/strategie-offres.pdf
```

Les scripts supposent que les fichiers sont dans `/home/claude/print/` : adapter le chemin de `goto` si besoin.
Modifier les textes directement dans le HTML, puis régénérer. Vérifier les tarifs dans `03-commercial/offers/` avant chaque diffusion.
