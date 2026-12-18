// Fonction Netlify : reçoit le questionnaire « Être rappelé » et l'envoie par e-mail.
// Variables d'environnement (réglées dans Netlify, jamais dans le code) :
//   SMTP_HOST, SMTP_PORT, SMTP_SECURE, SMTP_USER, SMTP_PASS, MAIL_FROM, MAIL_TO
// Anti-robots : champ piège « website » (doit rester vide) et délai minimal de remplissage.
// Pas de reCAPTCHA : il déposerait des cookies Google et imposerait un bandeau de consentement.

const nodemailer = require("nodemailer");

const DELAI_MIN_MS = 4000; // un humain met plus de 4 secondes à répondre aux 5 questions

function json(statusCode, payload) {
  return {
    statusCode,
    headers: { "Content-Type": "application/json; charset=utf-8" },
    body: JSON.stringify(payload),
  };
}

function esc(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function court(v, max) {
  return String(v || "").trim().slice(0, max);
}

exports.handler = async (event) => {
  if (event.httpMethod !== "POST") {
    return json(405, { ok: false, error: "Méthode non autorisée." });
  }

  let data;
  try {
    data = JSON.parse(event.body || "{}");
  } catch {
    return json(400, { ok: false, error: "Données illisibles." });
  }

  // Robots : on répond « ok » sans rien envoyer.
  if (data.website || Number(data.delai) < DELAI_MIN_MS) {
    return json(200, { ok: true });
  }

  const nom = court(data.nom, 120);
  const email = court(data.email, 200);
  const tel = court(data.tel, 40);
  const entreprise = court(data.entreprise, 200);
  const langue = data.langue === "en" ? "anglais" : "français";
  const reponses = data.reponses && typeof data.reponses === "object" ? data.reponses : {};

  if (!nom || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || data.consentement !== true) {
    return json(400, { ok: false, error: "Champs requis manquants." });
  }

  const lignes = Object.entries(reponses)
    .slice(0, 10)
    .map(([q, r]) => `<tr><td style="padding:4px 12px 4px 0;color:#5A5A66">${esc(court(q, 120))}</td><td style="padding:4px 0"><strong>${esc(court(r, 160))}</strong></td></tr>`)
    .join("");

  const html = `
    <h2 style="font-family:sans-serif">Demande de rappel (15 min)</h2>
    <p style="font-family:sans-serif">
      <strong>${esc(nom)}</strong><br>
      ${entreprise ? esc(entreprise) + "<br>" : ""}
      E-mail : <a href="mailto:${esc(email)}">${esc(email)}</a><br>
      Téléphone : ${tel ? `<a href="tel:${esc(tel.replace(/[^+0-9]/g, ""))}">${esc(tel)}</a>` : "non indiqué"}<br>
      Langue du site : ${langue}
    </p>
    <table style="font-family:sans-serif;font-size:14px;border-collapse:collapse">${lignes}</table>
    <p style="font-family:sans-serif;font-size:12px;color:#5A5A66">Consentement donné dans le formulaire. Données à supprimer 3 ans après le dernier contact.</p>`;

  // Diagnostic : une variable manquante est la cause la plus fréquente d'échec.
  const requises = ["SMTP_HOST", "SMTP_USER", "SMTP_PASS", "MAIL_FROM", "MAIL_TO"];
  const manquantes = requises.filter((k) => !process.env[k]);
  if (manquantes.length) {
    console.error("Variables d'environnement manquantes :", manquantes.join(", "));
    return json(500, { ok: false, error: "Envoi impossible." });
  }

  const transporter = nodemailer.createTransport({
    host: process.env.SMTP_HOST,
    port: Number(process.env.SMTP_PORT || 465),
    secure: String(process.env.SMTP_SECURE || "true") === "true",
    auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS },
  });

  try {
    await transporter.sendMail({
      from: process.env.MAIL_FROM,
      to: process.env.MAIL_TO,
      replyTo: email,
      subject: `Être rappelé : ${nom}${entreprise ? " (" + entreprise + ")" : ""}`,
      html,
    });
    return json(200, { ok: true });
  } catch (err) {
    // Le code (EAUTH, ECONNECTION, EENVELOPE…) dit si c'est le mot de passe, le serveur ou l'expéditeur.
    console.error("Envoi impossible :", err && err.code, err && err.message);
    return json(500, { ok: false, error: "Envoi impossible." });
  }
};
