# Automatisation des demandes de devis (Google)

Google Forms + Google Sheets + Gmail + Apps Script. Coût d'outils : 0 €.

- Réception : statut « Nouveau », accusé de réception au prospect, alerte à l'entreprise
- Statut « Devis envoyé » : date notée automatiquement
- Relance unique à J+7 si le statut n'a pas changé
- Statut « Terminé » : demande d'avis Google unique
- `pause()` / `installer()`, `purgerAnciennesDemandes()` (demandes de plus de 3 ans)

Procédure complète : `exports/recettes-techniques.pdf`, recette 4.

**État :** vérifié par simulation locale uniquement. À tester sur un vrai compte Google (recette 4, étape 6) avant la première livraison.
