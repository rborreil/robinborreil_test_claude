# Registre des activités de traitement

Robin Borreil, entrepreneur individuel (EI), micro-entreprise. SIRET 933 650 194 00014. Siège : Anglet (64600).
Contact pour les données personnelles : contact@robinborreil.fr. Pas de délégué à la protection des données (non obligatoire).

Créé le 12/12/2026. **À relire une fois par an** et à chaque nouvel outil (voir « Revue annuelle » en bas).

Ce registre est exigé par l'article 30 du RGPD. Il est interne : on ne le publie pas, on le présente à la CNIL si elle le demande. Il reprend la structure du modèle simplifié de la CNIL. La version publique destinée aux visiteurs est la page `confidentialite.html` du site ; les deux doivent rester cohérentes.

## Partie 1 — Traitements dont je suis responsable

### 1. Demandes de rappel et prospects

| Rubrique | Contenu |
| --- | --- |
| Finalité | Rappeler les personnes qui le demandent, préparer l'appel de 15 min et la visite éventuelle, envoyer une proposition |
| Base légale | Mesures précontractuelles prises à la demande de la personne (art. 6.1.b) |
| Personnes concernées | Dirigeants et salariés d'entreprises, indépendants qui remplissent le formulaire, appellent ou écrivent |
| Données | Prénom et nom, e-mail, téléphone (facultatif), entreprise et commune, réponses aux 5 questions, échanges ultérieurs |
| Source | Formulaire « Être rappelé » du site, téléphone, e-mail, rencontres |
| Destinataires | Robin Borreil uniquement |
| Sous-traitants | Netlify (transmission du formulaire), OVHcloud (messagerie), Calendly (réservation de l'appel, si la personne choisit ce lien) |
| Transferts hors UE | Netlify, Inc. et Calendly, LLC (États-Unis) : cadre UE–États-Unis de protection des données (Data Privacy Framework) |
| Durée de conservation | 3 ans après le dernier contact de la personne, puis suppression |
| Sécurité | HTTPS, aucun stockage sur le site, boîte mail protégée par mot de passe unique et double authentification |

### 1 bis. Prospection B2B (entreprises que je contacte)

| Rubrique | Contenu |
| --- | --- |
| Finalité | Contacter des entreprises locales susceptibles d'être intéressées par mes offres (appel, visite, e-mail professionnel) |
| Base légale | Intérêt légitime (art. 6.1.f) : prospection d'entreprises sur une offre en rapport avec leur activité |
| Personnes concernées | Dirigeants d'entreprises et entrepreneurs individuels |
| Données | Nom ou dénomination, nom commercial, activité, commune, date de création, statut du contact, notes d'échange. Aucune donnée personnelle hors activité professionnelle |
| Source | Données publiques : annuaire des entreprises (recherche-entreprises.api.gouv.fr), Google Maps, sites des entreprises |
| Destinataires | Robin Borreil uniquement |
| Outil | Tableau « Prospects BAB » (Claude, Anthropic) |
| Information des personnes | Au premier contact : qui je suis, d'où vient leur coordonnée, droit de s'opposer à tout moment |
| Durée de conservation | 3 ans après le dernier contact ; suppression immédiate en cas d'opposition |
| Sécurité | Accès réservé, tableau non partagé |

### 2. Gestion des clients (devis, missions, abonnements)

| Rubrique | Contenu |
| --- | --- |
| Finalité | Établir les devis, réaliser les prestations, suivre les abonnements, assurer le support |
| Base légale | Exécution du contrat (art. 6.1.b) |
| Personnes concernées | Clients et leurs interlocuteurs |
| Données | Identité, coordonnées, entreprise, éléments du projet, accès confiés (fiche Google, hébergement, outils), historique des interventions |
| Destinataires | Robin Borreil ; sous-traitants ponctuels annoncés au client (photographe, traducteur) |
| Sous-traitants | OVHcloud (messagerie), Abby (devis), gestionnaire de mots de passe pour les accès |
| Transferts hors UE | Aucun prévu |
| Durée de conservation | Durée de la relation, puis 3 ans ; accès confiés restitués ou supprimés à la fin de la mission |
| Sécurité | Accès stockés uniquement dans le gestionnaire de mots de passe, jamais par e-mail ni dans un document partagé |

### 3. Facturation et comptabilité

| Rubrique | Contenu |
| --- | --- |
| Finalité | Émettre et recevoir les factures, tenir le livre des recettes, déclarations Urssaf |
| Base légale | Obligation légale (art. 6.1.c) |
| Personnes concernées | Clients, fournisseurs |
| Données | Identité, coordonnées de facturation, montants, dates, moyens de paiement |
| Destinataires | Administration fiscale et Urssaf sur demande ; plateforme agréée de facturation électronique |
| Sous-traitants | Abby (plateforme agréée, données hébergées en France) |
| Transferts hors UE | Aucun |
| Durée de conservation | 10 ans (Code de commerce) |
| Sécurité | Compte Abby protégé par mot de passe unique et double authentification |

### 4. Fonctionnement du site robinborreil.fr

| Rubrique | Contenu |
| --- | --- |
| Finalité | Afficher le site et le protéger (journaux techniques de l'hébergeur) |
| Base légale | Intérêt légitime (art. 6.1.f) |
| Personnes concernées | Visiteurs du site |
| Données | Adresse IP, page demandée, date et heure, navigateur |
| Destinataires | Robin Borreil (tableau de bord Netlify) |
| Sous-traitants | Netlify |
| Transferts hors UE | Netlify, Inc. (États-Unis) : Data Privacy Framework |
| Durée de conservation | Selon la politique de conservation de Netlify |
| Cookies | Aucun. Stockage local du thème et de la langue, à la demande du visiteur, exempté de consentement |

## Partie 2 — Traitements réalisés pour le compte de mes clients (je suis sous-traitant)

L'article 30.2 du RGPD demande aussi de recenser ces traitements. Une ligne par client concerné, à compléter à chaque mission qui touche aux données des clients de mon client.

| Client (responsable) | Traitement | Données | Outils | Début | Fin et sort des données |
| --- | --- | --- | --- | --- | --- |
| *exemple : Couverture Exemple (fictif)* | *Automatisation des demandes de devis* | *Nom, e-mail, téléphone, commune, type de travaux de ses prospects* | *Google Forms, Sheets, Apps Script sur le compte du client* | *JJ/MM/AAAA* | *Accès retiré à la fin ; données restent chez le client, purge à 3 ans par le script* |

Rappels pour ces missions (repris des CGV, article 14) : instructions écrites du client ; outils ouverts au nom du client ; aucune donnée de ses clients dans un outil d'IA sans son accord ; information du client sans délai en cas d'incident.

## Sous-traitants et contrats de traitement (DPA)

| Prestataire | Rôle | Accord de traitement des données | Vérifié le |
| --- | --- | --- | --- |
| Netlify, Inc. | Hébergement, formulaire | DPA de Netlify (intégré à ses conditions) : à télécharger et archiver | |
| OVHcloud | Messagerie | Annexe « traitement de données » des conditions OVHcloud : à archiver | |
| Calendly, LLC | Réservation de l'appel de 15 min | DPA de Calendly, version du 01/06/2026, intégré à ses conditions : fiche `dpa/calendly.md` | 18/12/2026 |
| Abby | Devis, factures | Conditions générales d'Abby (section données) : à archiver | |
| Gestionnaire de mots de passe | Accès clients | Conditions de l'éditeur choisi | |

Classer une copie PDF de chaque accord dans un dossier « RGPD » privé (pas dans ce dépôt).

## Demandes d'exercice des droits

| Date de réception | Personne | Demande (accès, suppression…) | Réponse envoyée le (délai : 1 mois) |
| --- | --- | --- | --- |
| | | | |

## Violations de données

Toute perte ou fuite de données (boîte mail piratée, ordinateur volé, envoi au mauvais destinataire) est notée ici, même sans suite. Si elle présente un risque pour les personnes : notification à la CNIL sous 72 h (notifications.cnil.fr) et, si le risque est élevé, information des personnes.

| Date | Ce qui s'est passé | Données et personnes concernées | Mesures prises | Notifiée à la CNIL ? |
| --- | --- | --- | --- | --- |
| | | | | |

## Revue annuelle (chaque mois de décembre)

- [ ] Supprimer les demandes de rappel et échanges de prospects sans contact depuis plus de 3 ans (boîte mail OVH, notes, tableaux)
- [ ] Supprimer les données des anciens clients sans relation depuis plus de 3 ans (hors factures, gardées 10 ans)
- [ ] Vérifier que les accès des missions terminées ont été restitués ou supprimés
- [ ] Mettre à jour la liste des sous-traitants et archiver les accords nouveaux ou modifiés
- [ ] Vérifier que la page confidentialité du site correspond toujours à ce registre
- [ ] Mettre à jour la date en tête de ce document
