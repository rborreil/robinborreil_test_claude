# Suivi de projet

Mis à jour le 18/12/2026.

## Décisions validées

| Date | Décision | Détail |
| --- | --- | --- |
| 24/11/2026 | Zone | Basé au Pays basque. Intervention à distance dans toute la France. Déplacements possibles en Île-de-France, à Bordeaux, Toulouse et Montpellier. |
| 24/11/2026 | Cibles prioritaires | Artisans du bâtiment ; restauration, hébergement et conciergeries ; indépendants et cabinets. Les autres secteurs sont servis sans page dédiée. |
| 24/11/2026 | Offre d'entrée | Diagnostic numérique à 290 € HT, déductible d'une prestation signée sous 60 jours. |
| 24/11/2026 | Abonnements | Socle 49 €, Essentiel 99 €, Évolution 249 €, Partenaire 490 € HT/mois, à temps inclus. Prix à valider sur les premiers clients. |
| 24/11/2026 | Direction artistique | A, « Atelier » : éditoriale, chaleureuse, avec l'exigence d'accessibilité de la direction B. |
| 24/11/2026 | Technique | Astro en sortie statique, contenus en Markdown, formulaires via un service tiers, pas de backend. |
| 24/11/2026 | Ordre de production | Vague 1 : ce qui sert à prospecter. Vague 2 : formations, bibliothèque de solutions, documentation. |
| 24/11/2026 | Dépôt | Nouveau dépôt Git dédié. |
| 24/11/2026 | TVA | Franchise en base : prix HT et mention « TVA non applicable, art. 293 B du CGI ». |
| 24/11/2026 | Formation | Pas de NDA. Démarrage par un atelier pilote. Déclaration d'activité dans les 3 mois suivant la première convention. |
| 25/11/2026 | Revue critique (à confirmer) | Accroche « Plus de clients, moins de temps perdu. » ; entrée par une visite gratuite de 45 min, bilan à 290 € facultatif ; 4 produits (Google 390 €, site dès 1 290 €, Gagner du temps 590 €, ateliers) ; abonnements 49 € et 149 € plus sur mesure (remplace 99/249/490) ; 2 secteurs prioritaires ; programme pilote IA. Voir `00-strategy/revue-critique.md`. |
| 02/12/2026 | Interventions ponctuelles et zone | Grille unique : 50 € (jusqu'à 30 min, dossier connu), 150 € (jusqu'à 2 h), 300 € la demi-journée, 550 € la journée (TJM). Elle remplace le taux de 85 €/h. Zone affichée dans l'accroche. « Formation continue » au lieu de « reconversion ». |
| 06/12/2026 | Références | Deux clients réels : Jeu Formation (site) et La Canaillerie (transfert d'hébergement et reprise du dossier web, pas de site). Les autres sites sont présentés comme « projets de démonstration ». La Quincaillerie n'est pas affichée. Programme pilote élargi au pack Google et aux sites. |
| 08/12/2026 | Zone de la visite gratuite | Visite gratuite de 45 min sur place uniquement à Bayonne, Anglet, Biarritz (BAB) ; en visio ailleurs. Hors BAB, la venue sur place passe par le bilan payant. Lieu par défaut : chez le client ; coworking ou salle louée pour les ateliers collectifs. |
| 08/12/2026 | Appel de cadrage et lieu de visite | Appel de 15 min (prise d'info) avant la visite de 45 min. Visite chez le client ou dans un café/restaurant au BAB ; visio si pas d'autre possibilité. |
| 09/12/2026 | Bouton principal et accroche | Bouton « Être rappelé (15 min) » (le premier pas réel est l'appel) ; accroche : « On s'appelle 15 minutes, je viens voir comment vous travaillez… » ; « restaurants » remplacé par « commerçants ». Le mot « cadrage » reste interne. |
| 09/12/2026 | Langues et thème | Site en français + version anglaise (sélecteur FR/EN) et mode sombre. Espagnol abandonné ; basque seulement si Robin le parle. Stratégie locale d'abord (BAB, Pays basque) ; Europe à distance acceptée au cas par cas, non affichée. Sur le vrai site : pages /en/ distinctes pour le référencement. |
| 11/12/2026 | Forme juridique | Robin exerce en entreprise individuelle (EI) relevant du régime fiscal et social de la micro-entreprise. La micro-entreprise est un régime, pas une forme juridique : écrire « entrepreneur individuel (EI) » (obligatoire) et préciser le régime à part. |
| 11/12/2026 | Site de production | Le site est livré en HTML/CSS/JS statiques (02-website/site/), sans Astro, pour rester modifiable à la main. Formulaire : fonction Netlify existante (SMTP OVH), reCAPTCHA retiré au profit d'un champ piège et d'un délai minimal. Polices hébergées sur le site. |
| 12/12/2026 | Pages légales finalisées | Siège affiché : Anglet (64600), sans adresse personnelle. Immatriculation RNE. APE 62.01Z (à confirmer sur l'avis Insee). Hébergeur Netlify, contact support@netlify.com. Messagerie OVHcloud (UE). Facturation : Abby, offre gratuite, plateforme agréée de facturation électronique. Aucun cookie ni mesure d'audience. Barème d'annulation des ateliers validé. Pas d'assurance RC Pro : non obligatoire pour l'activité, aucune mention. Pas de clause d'attribution de compétence (nulle face à des clients non commerçants). |
| 12/12/2026 | RGPD du formulaire | Mention d'information sous le formulaire de rappel, avec lien vers la politique de confidentialité ; case reformulée en « J'ai pris connaissance… » (base légale : demande de la personne, pas le consentement). Registre des traitements tenu dans 06-operations/rgpd/, revue chaque décembre. |
| 16/12/2026 | Espacement des sections | Espace entre sections porté à 128 px (ordinateur), 104 px (tablette), 80 px (mobile), réglable par la variable --gap de site.css. Appliqué au site, à la maquette apercu-F et à l'aperçu. |
| 17/12/2026 | Réalisation Avenir En Héritage | Troisième client réel : association à La Rochelle, audit SEO, accessibilité et performances de son site (analyse Lighthouse). Carte ajoutée aux réalisations, illustrée par un visuel maison (style F, sans score) ; source : 01-branding/illustrations/avenir-en-heritage.html. La photo de groupe n'est pas utilisée. |
| 17/12/2026 | Zone de déplacement | Montpellier retiré (trop loin). Déplacements : Pays basque, Île-de-France, Bordeaux et Toulouse ; à distance partout en France. Remplace la décision du 24/11/2026 sur ce point. |
| 17/12/2026 | Réalisation IA anonymisée | Carte « Boutique de vêtements en ligne · Indépendante · Bayonne » : réglages de ChatGPT (instructions, préférences de réponse, paramètres), puis conseil régulier. Cliente anonymisée pour le moment. Visuel maison : 01-branding/illustrations/ia-boutique-vetements.html. Les entrepreneurs individuels qui achètent pour leur activité sont des professionnels : pas d'offre aux particuliers pour l'instant. |
| 17/12/2026 | Réalisations : clients d'abord | Le carrousel ne montre que les clients réels. Les 7 projets de démonstration sont rangés derrière le bouton « Voir les projets de démonstration (7) », avec la mention qu'aucun n'a été commandé par un client. |
| 18/12/2026 | Réservation Calendly | Lien simple (pas d'intégration, donc pas de cookies) vers calendly.com/robin-borreil-web/15min : dans le message de confirmation du formulaire et dans le bloc Contact du pied de page. Le bouton principal reste « Être rappelé (15 min) ». Calendly ajouté à la page de confidentialité et au registre RGPD. |

## Avancement

| Phase | Statut |
| --- | --- |
| 0. Audit de l'existant | Fait (page publique uniquement ; code source non consulté) |
| 1. Stratégie, offres, architecture éditoriale | Fait (v1) : positionnement, secteurs, catalogue interne, abonnements, architecture éditoriale |
| 2. Identité visuelle et design system | Planche v1 en attente de validation (01-branding/direction-atelier.md) |
| 3. Site | À faire |
| 4. Tests, SEO, accessibilité | À faire |
| 5. Plaquettes | À faire |
| 7a. Kit de prospection | À faire |
| 6. Formations | Vague 2 |
| 7b. Bibliothèque de solutions | Vague 2 |
| 8. Documentation et feuille de route | Vague 2 |

## Informations encore attendues

- Nom du dépôt GitHub créé, pour y pousser ce travail.
- Ville affichée au Pays basque (fiche Google, données structurées).
- Réalisations et témoignages utilisables, avec l'accord des clients.
- Nombre de clients en maintenance à 49 € et à 119 €, et choix de migration.
- Expérience réelle en IA et automatisation, et outils maîtrisés.
- Photos authentiques, et attachement ou non au logo actuel.
- Capacité hebdomadaire et objectif de chiffre d'affaires.
