/**
 * Automatisation « Demandes de devis » — Google Forms + Google Sheets + Gmail
 * Robin Borreil · version 1 · à coller dans Extensions > Apps Script du tableau de réponses.
 *
 * Ce que fait le script :
 *  1. À chaque réponse au formulaire : statut « Nouveau », accusé de réception au prospect, alerte à l'entreprise.
 *  2. Quand l'entreprise passe le statut à « Devis envoyé » : la date est notée automatiquement.
 *  3. Chaque matin : relance des devis envoyés depuis 7 jours sans changement de statut (une seule fois).
 *  4. Quand le statut passe à « Terminé » : demande d'avis Google au client (une seule fois).
 */

// ---------- 1. Réglages : à adapter pour chaque client ----------
const CONFIG = {
  feuille: 'Réponses au formulaire 1',      // nom exact de l'onglet des réponses
  entreprise: 'Couverture Exemple',          // nom affiché comme expéditeur
  signature: 'Jean\nCouverture Exemple\n06 00 00 00 00',
  emailAlerte: 'contact@exemple.fr',         // qui reçoit les alertes et les réponses
  lienAvis: 'https://g.page/r/XXXXXXXX/review', // lien « Demander des avis » de la fiche Google
  joursRelance: 7,                           // délai avant relance d'un devis
  heureRelance: 9                            // heure d'envoi des relances (fuseau du projet)
};

// Titres de colonnes : doivent correspondre exactement aux titres des questions et des colonnes ajoutées.
const COL = {
  nom: 'Prénom et nom',
  email: 'E-mail',
  tel: 'Téléphone',
  commune: 'Commune',
  travaux: 'Type de travaux',
  statut: 'Statut',
  dateDevis: 'Date devis',
  relance: 'Relance envoyée',
  avis: 'Avis demandé'
};

// ---------- 2. Installation (à exécuter une fois, à la main) ----------
function installer() {
  const ss = SpreadsheetApp.getActive();
  supprimerDeclencheurs_();
  ScriptApp.newTrigger('aLaReception').forSpreadsheet(ss).onFormSubmit().create();
  ScriptApp.newTrigger('aLaModification').forSpreadsheet(ss).onEdit().create();
  ScriptApp.newTrigger('relancerLesDevis').timeBased().everyDays(1).atHour(CONFIG.heureRelance).create();
}

// Mettre en pause : supprime les déclencheurs. Pour reprendre, relancer installer().
function pause() {
  supprimerDeclencheurs_();
}

// ---------- 3. Réception d'une demande ----------
function aLaReception(e) {
  const sh = e.range.getSheet();
  const c = colonnes_(sh);
  const ligne = e.range.getRow();
  const val = (titre) => sh.getRange(ligne, c[titre]).getValue();
  const prenom = prenom_(val(COL.nom));

  sh.getRange(ligne, c[COL.statut]).setValue('Nouveau');

  try {
    MailApp.sendEmail({
      to: val(COL.email),
      subject: 'Votre demande de devis – ' + CONFIG.entreprise,
      body: 'Bonjour ' + prenom + ',\n\n' +
            'Merci pour votre demande concernant : ' + val(COL.travaux) + ' à ' + val(COL.commune) + '.\n' +
            'Je l\'ai bien reçue et je vous recontacte sous 48 heures ouvrées.\n' +
            'Vous pouvez répondre à ce mail pour m\'envoyer des photos.\n\n' + CONFIG.signature,
      name: CONFIG.entreprise,
      replyTo: CONFIG.emailAlerte
    });
  } catch (err) {
    MailApp.sendEmail(CONFIG.emailAlerte, 'Accusé de réception non envoyé (adresse à vérifier)',
      'Demande de ' + val(COL.nom) + ' (' + val(COL.tel) + ') : ' + err.message);
  }

  MailApp.sendEmail(CONFIG.emailAlerte,
    'Nouvelle demande : ' + val(COL.travaux) + ' – ' + val(COL.commune),
    val(COL.nom) + ' · ' + val(COL.tel) + ' · ' + val(COL.email) + '\n\n' +
    'Tableau de suivi : ' + SpreadsheetApp.getActive().getUrl());
}

// ---------- 4. Changement de statut ----------
function aLaModification(e) {
  const sh = e.range.getSheet();
  if (sh.getName() !== CONFIG.feuille) return;
  const c = colonnes_(sh);
  if (e.range.getColumn() !== c[COL.statut] || e.range.getRow() === 1) return;

  const ligne = e.range.getRow();
  const statut = e.range.getValue();

  if (statut === 'Devis envoyé' && !sh.getRange(ligne, c[COL.dateDevis]).getValue()) {
    sh.getRange(ligne, c[COL.dateDevis]).setValue(new Date());
  }

  if (statut === 'Terminé' && !sh.getRange(ligne, c[COL.avis]).getValue()) {
    const email = sh.getRange(ligne, c[COL.email]).getValue();
    const prenom = prenom_(sh.getRange(ligne, c[COL.nom]).getValue());
    MailApp.sendEmail({
      to: email,
      subject: 'Merci pour votre confiance – ' + CONFIG.entreprise,
      body: 'Bonjour ' + prenom + ',\n\n' +
            'Merci encore pour votre confiance. Si vous avez une minute, votre avis m\'aide beaucoup à me faire connaître :\n' +
            CONFIG.lienAvis + '\n\n' + CONFIG.signature,
      name: CONFIG.entreprise,
      replyTo: CONFIG.emailAlerte
    });
    sh.getRange(ligne, c[COL.avis]).setValue(new Date());
  }
}

// ---------- 5. Relances quotidiennes ----------
function relancerLesDevis() {
  const sh = SpreadsheetApp.getActive().getSheetByName(CONFIG.feuille);
  const c = colonnes_(sh);
  const donnees = sh.getDataRange().getValues();
  const maintenant = new Date();

  for (let i = 1; i < donnees.length; i++) {
    const r = donnees[i];
    const statut = r[c[COL.statut] - 1];
    const dateDevis = r[c[COL.dateDevis] - 1];
    const dejaRelance = r[c[COL.relance] - 1];
    if (statut !== 'Devis envoyé' || !dateDevis || dejaRelance) continue;

    const jours = (maintenant - new Date(dateDevis)) / 86400000;
    if (jours < CONFIG.joursRelance) continue;

    const prenom = prenom_(r[c[COL.nom] - 1]);
    const dateTexte = Utilities.formatDate(new Date(dateDevis), Session.getScriptTimeZone(), 'dd/MM/yyyy');
    MailApp.sendEmail({
      to: r[c[COL.email] - 1],
      subject: 'Votre devis – ' + CONFIG.entreprise,
      body: 'Bonjour ' + prenom + ',\n\n' +
            'Je me permets de revenir vers vous au sujet du devis envoyé le ' + dateTexte +
            ' pour : ' + r[c[COL.travaux] - 1] + '.\n' +
            'Avez-vous des questions, ou souhaitez-vous en parler de vive voix ?\n\n' + CONFIG.signature,
      name: CONFIG.entreprise,
      replyTo: CONFIG.emailAlerte
    });
    sh.getRange(i + 1, c[COL.relance]).setValue(new Date());
  }
}

// ---------- 6. Données : purge des demandes de plus de 3 ans (à lancer une fois par an) ----------
function purgerAnciennesDemandes() {
  const sh = SpreadsheetApp.getActive().getSheetByName(CONFIG.feuille);
  const donnees = sh.getDataRange().getValues();
  const limite = new Date();
  limite.setFullYear(limite.getFullYear() - 3);
  for (let i = donnees.length - 1; i >= 1; i--) {
    const horodateur = donnees[i][0];
    if (horodateur instanceof Date && horodateur < limite) sh.deleteRow(i + 1);
  }
}

// ---------- Outils internes ----------
function colonnes_(sh) {
  const titres = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0];
  const index = {};
  titres.forEach((t, i) => { index[String(t).trim()] = i + 1; });
  Object.keys(COL).forEach((k) => {
    if (!index[COL[k]]) throw new Error('Colonne introuvable : « ' + COL[k] + ' ». Vérifier les titres.');
  });
  return index;
}

function prenom_(nomComplet) {
  return String(nomComplet || '').trim().split(/\s+/)[0] || 'Madame, Monsieur';
}

function supprimerDeclencheurs_() {
  ScriptApp.getProjectTriggers().forEach((t) => ScriptApp.deleteTrigger(t));
}
