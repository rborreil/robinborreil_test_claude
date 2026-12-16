# CLAUDE.md — Écosystème commercial de Robin Borreil

Dépôt de l'activité de Robin Borreil, partenaire numérique indépendant des petites entreprises (Pays basque, intervention dans toute la France). Il contient surtout des **documents** (stratégie, offres, supports commerciaux) et quelques maquettes HTML et scripts. Le plan du dépôt et le tableau « Par où commencer » sont dans `README.md`.

Langue de travail : **français**.

## Avant de travailler

- Lire `07-roadmap/suivi-projet.md` : c'est la **source de vérité des décisions** (prix, zone, offres, accroche). Une décision plus récente l'emporte sur un document plus ancien.
- Quand Robin valide une décision, l'ajouter au tableau « Décisions validées » de `07-roadmap/suivi-projet.md` (date au format JJ/MM/AAAA) et mettre à jour la date en tête.

## Règles non négociables

- **Honnêteté** : aucun faux témoignage, chiffre, client, certification ou résultat. Les seuls clients réels sont Jeu Formation (site), La Canaillerie (transfert d'hébergement et reprise du dossier web, **pas** de site) Avenir En Héritage (audit SEO, accessibilité et performances, **pas** de site) et une indépendante de Bayonne qui gère une boutique de vêtements en ligne (réglages de ChatGPT puis conseil régulier, client **anonymisé** à sa demande : ne jamais la nommer). Les autres réalisations sont des « projets de démonstration ». Toute démonstration fictive est signalée.
- **Prix** : toujours HT, avec « TVA non applicable, art. 293 B du CGI ». Ce sont des hypothèses de travail tant qu'ils ne sont pas marqués validés. Vérifier `03-commercial/offers/` avant toute diffusion.
- **Secrets** : aucune clé ni identifiant dans le dépôt.
- **Interne / client** : Markdown pour l'interne. Tout document destiné à un client est exporté (PDF, DOCX ou HTML) dans `exports/`.
- Typographie française : espace insécable entre un nombre et son unité (`290 €`, `15 min`) et dans les milliers (`1 290 €`). Les scripts de génération le font déjà.

## Organisation utile

- `00-strategy/` : positionnement, secteurs, acquisition, architecture éditoriale, revue critique.
- `03-commercial/offers/` : catalogue interne et abonnements (les prix de référence).
- `03-commercial/print-sources/` : sources HTML des PDF, style commun `print-base.css`, polices locales dans `fonts/`.
- `01-branding/maquettes/apercu-F/` : aperçu actuel du site (FR/EN, mode sombre, pages légales simulées). La direction visuelle F (Unbounded + Onest, orange, lilas, menthe) est celle des documents imprimables.
- `02-website/site/` : **le site en production** (HTML/CSS/JS statiques, sans construction, une fonction Netlify pour le formulaire). Il se modifie à la main ; voir `02-website/site/README.md`. `02-website/tools/export_site.py` l'a généré depuis la maquette et l'écraserait : ne le relancer qu'exprès.
- `05-solutions/` : fiches solutions réutilisables (ex. `automation/devis-google/`, Apps Script).
- Les dossiers qui ne contiennent qu'un `.gitkeep` sont des emplacements prévus, pas encore remplis.

## Régénérer les PDF

Depuis `03-commercial/print-sources/` (Python + Playwright Chromium) :

```bash
pip install playwright markdown && playwright install chromium
python3 render.py plaquette-offres.html ../../exports/plaquette-offres.pdf
python3 build_so.py   # reconstruit strategie-offres.html depuis les .md, à lancer après toute modification de stratégie ou d'offres
python3 render_so.py strategie-offres.html ../../exports/strategie-offres.pdf
```

Le tableau complet (quel script pour quel document) est dans `03-commercial/print-sources/README.md`. Après génération, contrôler la sortie « pages (n, hauteur, contenu max) » : un contenu plus haut que la page signale un débordement.

- Modifier les textes dans le HTML source (ou dans le Markdown pour `strategie-offres`), jamais dans le PDF.
- Toujours commiter le HTML source **et** le PDF régénéré ensemble.

## Pages légales de l'aperçu

Les pages `mentions-legales.html`, `confidentialite.html` et `cgv.html` de `apercu-F/` sont générées par `apercu-F/legal/build.py` à partir des fichiers `*.frag.html` (français) et `*.en.frag.html` (anglais, affichés par le sélecteur FR/EN). Modifier les deux fragments d'une même page, puis relancer le script. La syntaxe `[[texte]]` marque un élément à compléter (forme juridique, SIRET, etc.).
