# Site robinborreil.fr

Site vitrine en HTML, CSS et JavaScript simples : **aucune étape de construction**. On modifie un fichier, on l'envoie sur GitHub, Netlify publie.

## Contenu du dossier

```
netlify.toml                  réglages Netlify (dossier publié, en-têtes)
package.json                  une seule dépendance : nodemailer, pour l'envoi du formulaire
netlify/functions/contact.js  reçoit le questionnaire « Être rappelé » et l'envoie par e-mail
public/                       tout ce qui est en ligne
  index.html                  page d'accueil (textes en français)
  mentions-legales.html       pages légales (français ET anglais dans le même fichier)
  confidentialite.html
  cgv.html
  404.html                    page « introuvable »
  css/site.css                styles de l'accueil
  css/legal.css               styles des pages légales et de la 404
  js/site.js                  menu, questionnaire, carrousel, animations, langue, thème
  js/i18n-en.js               traductions anglaises de l'accueil
  js/legal.js                 langue et thème des pages légales
  fonts/                      polices Unbounded et Onest (hébergées ici, sans Google Fonts)
  img/                        logo, portrait, captures des réalisations
  _redirects                  redirections des anciennes adresses
  robots.txt, sitemap.xml
```

## Remplacer l'ancien site

1. Dans le dépôt GitHub `rborreil/portfolio`, supprimer tout le contenu actuel (garder l'historique Git), puis copier le contenu de ce dossier à la racine.
2. Dans Netlify, **Site configuration → Build & deploy → Build settings** :
   - Build command : vide
   - Publish directory : `public`
   - Functions directory : `netlify/functions`
3. **Site configuration → Environment variables** : les variables de l'ancien formulaire restent valables, rien à changer :
   `SMTP_HOST`, `SMTP_PORT`, `SMTP_SECURE`, `SMTP_USER`, `SMTP_PASS`, `MAIL_FROM`, `MAIL_TO`.
   `RECAPTCHA_SECRET` ne sert plus : vous pouvez la supprimer.
4. Pousser sur GitHub. Après la publication, faire le test du formulaire (plus bas).

Avant la mise en ligne, compléter les zones surlignées en jaune des pages légales (voir « Pages légales »).

## Modifier un texte de l'accueil

Ouvrir `public/index.html` et changer le texte directement.

**Version anglaise.** Le site traduit la page à l'affichage à partir de `public/js/i18n-en.js`. Chaque ligne associe un texte français **exact** à sa traduction :

```js
"Plus de clients, moins de temps perdu.": "More customers, less time wasted.",
```

Si vous changez un texte français dans `index.html`, changez aussi la même clé (à gauche) dans `i18n-en.js`, et sa traduction (à droite). Sinon, ce texte restera en français dans la version anglaise : rien ne casse, mais la traduction manque. Les espaces multiples et retours à la ligne ne comptent pas ; les apostrophes et la ponctuation, si.

La version anglaise n'a pas de pages séparées : Google ne voit que le français. C'est voulu (le site vise d'abord le Pays basque).

## Les endroits à mettre à jour souvent

| Quoi | Où |
| --- | --- |
| Prix des offres | `index.html`, section `id="offres"` ; et les mêmes montants dans `i18n-en.js` ; et l'article 3 des CGV (`cgv.html`, français et anglais) |
| Ajouter une réalisation | `index.html`, section `id="realisations"` : copier un bloc `<a class="case" href="…">` (ou `<article class="case">` pour une carte sans lien, comme La Canaillerie), changer image, nom, texte, lien. Mettre l'image dans `img/` (format WebP, environ 1200 px de large). Un site qui n'est pas une commande de client garde le badge « Projet de démonstration ». |
| Questions fréquentes | `index.html`, section `id="faq"` : un bloc `<details>` par question |
| Téléphone, e-mail | Chercher `07 77 89 01 03`, `+33777890103` et `contact@robinborreil.fr` dans tous les fichiers de `public/` |
| Questions du formulaire | `js/site.js`, tableau `const Q=[…]` en haut du questionnaire |
| Recommandations affichées à la fin | `js/site.js`, fonction `reco()` |

## Couleurs et polices

En haut de `css/site.css`, la ligne `:root{…}` contient les couleurs : `--ink` (encre), `--or` (orange), `--li` (lilas), `--mi` (menthe), `--soft` (fond gris clair). Le mode sombre redéfinit ces couleurs dans le bloc `html[data-theme=dark]`.

## Pages légales

Chaque page contient le texte français puis le texte anglais (blocs `<div class="L-fr">` et `<div class="L-en">`). Modifier les deux.

Les éléments à compléter sont surlignés : `<mark class="todo">…</mark>`. Pour les retrouver :

```bash
grep -n 'mark class="todo"' public/*.html
```

Il faut au minimum : l'adresse de domiciliation, le code APE, le type d'immatriculation (RNE seul ou RNE et RCS), le téléphone de Netlify, l'assurance responsabilité civile professionnelle, le logiciel de facturation. Remplacer chaque `<mark class="todo">…</mark>` par le texte définitif, sans les balises. Faire relire les CGV par un juriste.

## Formulaire « Être rappelé »

Le questionnaire envoie les réponses à `/.netlify/functions/contact`, qui les transmet par e-mail à l'adresse `MAIL_TO`. Pas de reCAPTCHA (il imposerait un bandeau cookies) : les robots sont filtrés par un champ piège invisible et un délai minimal de 4 secondes.

**Test après chaque mise en ligne :** remplir le questionnaire sur le vrai site avec votre adresse, vérifier la réception du mail (et le dossier spam). Si l'envoi échoue, le visiteur voit votre téléphone et votre e-mail ; les erreurs sont lisibles dans Netlify, **Logs → Functions → contact**.

## Tester sur son ordinateur

Ouvrir `public/index.html` dans un navigateur suffit pour vérifier l'affichage (le formulaire n'enverra rien). Pour tester aussi le formulaire : `npm install`, puis `npx netlify dev`.

## Sauvegarde et retour en arrière

Chaque modification est conservée par Git. Pour revenir à une version précédente : dans Netlify, **Deploys**, choisir une ancienne publication et cliquer **Publish deploy**.
