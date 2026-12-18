/* Scripts du site robinborreil.fr : menu, questionnaire de rappel, carrousel,
   animations, langue et thème. Voir README.md. */

/* ---- Menu mobile et questionnaire de rappel ---- */
{
const $=q=>document.querySelector(q);
const b=$('#burger'),d=$('#drawer'),h=document.querySelector('.rb header');
const setMenu=o=>{b.setAttribute('aria-expanded',String(o));b.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu');d.hidden=!o;};
b.addEventListener('click',()=>setMenu(b.getAttribute('aria-expanded')!=='true'));
d.addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false);});
const onS=()=>h.classList.toggle('scrolled',window.scrollY>8);window.addEventListener('scroll',onS,{passive:true});onS();

let tt;const toast=$('#toast');
const say=m=>{toast.textContent=m;toast.hidden=false;clearTimeout(tt);tt=setTimeout(()=>toast.hidden=true,4200);};
document.addEventListener('click',e=>{const a=e.target.closest('a[data-soon]');if(!a)return;if(a.getAttribute('href')==='#')e.preventDefault();say(a.dataset.soon);});

const Q=[
{k:'secteur',t:'Quelle est votre activité ?',o:['Artisan, bâtiment','Restaurant, hébergement, conciergerie','Commerce','Indépendant, cabinet, conseil','Autre (PME, association…)']},
{k:'site',t:'Votre site internet aujourd\'hui :',o:['Je n\'en ai pas','Il existe, mais il ne m\'apporte rien','Il fonctionne correctement']},
{k:'google',t:'Votre fiche Google (horaires, avis, photos) :',o:['Je n\'en ai pas, ou je ne l\'ai jamais regardée','Elle existe, mais elle est peu remplie','Elle est à jour, avec des avis']},
{k:'temps',t:'Qu\'est-ce qui vous prend le plus de temps ?',o:['Les devis et les relances','Répondre aux mêmes questions','L\'administratif et les documents','Rien de particulier']},
{k:'lieu',t:'Si une visite a du sens, vous préférez :',o:['Chez moi (Bayonne, Anglet, Biarritz)','Dans un café (Bayonne, Anglet, Biarritz)','En visio']}
];
const A={};let i=0,lastFocus=null;
const ov=$('#ov'),body=$('#dlg-body'),bar=$('#bar'),stepn=$('#stepn');
const esc=v=>String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const total=Q.length+1;
function render(){
  bar.style.width=Math.round(Math.min(i,total)/total*100)+'%';
  if(i<Q.length){
    const q=Q[i];stepn.textContent='Question '+(i+1)+' sur '+Q.length;
    body.innerHTML='<h2 id="dlg-t">'+q.t+'</h2><fieldset class="opts"><legend class="step-n" style="position:absolute;left:-9999px">'+q.t+'</legend>'+
      q.o.map((o,j)=>'<label class="opt"><input type="radio" name="'+q.k+'" value="'+j+'"'+(A[q.k]===j?' checked':'')+'>'+o+'</label>').join('')+
      '</fieldset><p class="err" id="err" aria-live="polite"></p><div class="nav2">'+(i>0?'<button type="button" class="btn btn-ghost" id="prev">Retour</button>':'<span></span>')+
      '<button type="button" class="btn" id="next">Continuer</button></div>';
    body.querySelectorAll('input').forEach(r=>r.addEventListener('change',()=>{A[q.k]=+r.value;setTimeout(()=>{i++;render();},160);}));
    $('#next').addEventListener('click',()=>{if(A[q.k]===undefined){$('#err').textContent='Choisissez une réponse pour continuer.';return;}i++;render();});
    const p=$('#prev');if(p)p.addEventListener('click',()=>{i--;render();});
    (body.querySelector('input:checked')||body.querySelector('input')).focus();
  }else if(i===Q.length){
    stepn.textContent='Dernière étape';
    body.innerHTML='<h2 id="dlg-t">Où puis-je vous joindre ?</h2><form id="f" novalidate>'+
      '<div class="fld"><label for="f-n">Prénom et nom</label><input id="f-n" autocomplete="name" required><span class="err" id="e-n"></span></div>'+
      '<div class="fld"><label for="f-e">Email</label><input id="f-e" type="email" autocomplete="email" required><span class="err" id="e-e"></span></div>'+
      '<div class="fld"><label for="f-t">Téléphone (facultatif)</label><input id="f-t" type="tel" autocomplete="tel"><span class="err" id="e-t"></span></div>'+
      '<div class="fld"><label for="f-c">Entreprise et commune</label><input id="f-c" autocomplete="organization"><span class="err"></span></div>'+
      '<div class="hp" aria-hidden="true"><label for="f-w">Site web</label><input id="f-w" tabindex="-1" autocomplete="off"></div>'+
      '<label class="chk"><input type="checkbox" id="f-ok"><span>J\'ai pris connaissance de l\'utilisation de mes données, décrite ci-dessous.</span></label><p class="err" id="e-ok"></p>'+
      '<p class="fnote">Vos données servent uniquement à vous rappeler au sujet de votre demande. Elles ne sont ni revendues, ni utilisées pour de la prospection, et sont conservées 3 ans au plus. Pour en savoir plus et exercer vos droits : <a href="confidentialite.html" target="_blank" rel="noopener">politique de confidentialité</a>.</p>'+
      '<div class="nav2"><button type="button" class="btn btn-ghost" id="prev">Retour</button><button type="submit" class="btn">Envoyer ma demande</button></div></form>';
    $('#prev').addEventListener('click',()=>{i--;render();});
    $('#f').addEventListener('submit',e=>{
      e.preventDefault();let ok=true;
      const n=$('#f-n').value.trim(),em=$('#f-e').value.trim(),t=$('#f-t').value.trim();
      $('#e-n').textContent=n?'':'Indiquez votre nom.';ok=ok&&!!n;
      const ev=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em);$('#e-e').textContent=ev?'':'Indiquez une adresse email valide.';ok=ok&&ev;
      const tv=!t||/^[+0-9 .()-]{9,}$/.test(t);$('#e-t').textContent=tv?'':'Ce numéro semble incomplet.';ok=ok&&tv;
      $('#e-ok').textContent=$('#f-ok').checked?'':'Cette case est nécessaire pour traiter votre demande.';ok=ok&&$('#f-ok').checked;
      if(!ok){const f=body.querySelector('.err:not(:empty)');if(f)(f.previousElementSibling||f).focus();return;}
      A.nom=n;A.email=em;A.tel=t;A.ent=$('#f-c').value.trim();A.hp=$('#f-w').value;i++;render();
    });
    $('#f-n').focus();
  }else{
    stepn.textContent='Votre orientation';
    const R=reco();
    body.innerHTML='<h2 id="dlg-t" tabindex="-1">Merci '+esc(A.nom.split(' ')[0])+'. Voici ce que je regarderai en priorité.</h2>'+
      R.map(r=>'<div class="reco"><h3>'+r[0]+'</h3><p>'+r[1]+'</p><p class="pr">'+r[2]+'</p></div>').join('')+
      '<div class="warn" id="sendst" role="status">Envoi de votre demande…</div>'+
      '<div class="nav2"><button type="button" class="btn btn-ghost" id="restart">Recommencer</button><button type="button" class="btn" id="close2">Fermer</button></div>';
    $('#restart').addEventListener('click',()=>{for(const k in A)delete A[k];i=0;render();});
    $('#close2').addEventListener('click',closeD);
    $('#dlg-t').focus();
    send();
  }
}
function send(){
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
      if(res.ok&&!document.getElementById('cal')){const p=document.createElement('p');p.id='cal';p.className='cal';
        p.innerHTML='Vous préférez choisir votre créneau ? <a href="https://calendly.com/robin-borreil-web/15min" target="_blank" rel="noopener">Réservez directement</a>';
        st.after(p);}
    });
}
function reco(){
  const r=[];const sec=A.secteur;
  if(A.google!==2)r.push(['Être trouvé sur Google',sec===1?'Pour un restaurant ou un hébergement : horaires de saison justes, photos, réponses aux avis. C\'est souvent le levier le plus rapide.':'Catégories, photos, services et avis : c\'est souvent là que le client vous choisit, avant même votre site.','390 € HT']);
  if(A.site!==2)r.push([A.site===0?'Un site simple qui inspire confiance':'Faire travailler votre site',sec===0?'Centré sur vos réalisations, avec une demande de devis complète : travaux, commune, photos.':'Court, rapide sur mobile, avec un seul objectif : vous amener des demandes.','dès 1 290 € HT']);
  if(A.temps!==3)r.push(['Gagner du temps',A.temps===0?'Demandes de devis structurées, modèles prêts, relance automatique à J+7.':A.temps===1?'Une base de réponses prêtes, en plusieurs langues si besoin, et des réponses aux avis préparées.':'Un assistant configuré sur vos modèles, sans données clients, et une automatisation simple.','590 € HT']);
  if(r.length===0)r.push(['Un œil extérieur','Tout semble en place : la visite servira à repérer les petits réglages qui comptent, ou à vous confirmer que tout va bien.','Visite gratuite']);
  return r.slice(0,3);
}
function openD(e){if(e)e.preventDefault();if(!window.__rbOpened)window.__rbOpened=Date.now();lastFocus=document.activeElement;setMenu(false);ov.hidden=false;document.body.classList.add('lock');if(i>Q.length)i=0;render();}
function closeD(){ov.hidden=true;document.body.classList.remove('lock');if(lastFocus)lastFocus.focus();}
document.querySelectorAll('[data-diag]').forEach(a=>a.addEventListener('click',openD));
$('#dlg-x').addEventListener('click',closeD);
ov.addEventListener('click',e=>{if(e.target===ov)closeD();});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'){if(!ov.hidden)closeD();else if(!d.hidden){setMenu(false);b.focus();}}
  if(e.key==='Tab'&&!ov.hidden){const f=[...ov.querySelectorAll('button,input,[href]')].filter(x=>!x.disabled);const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus();}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus();}}
});
if(location.hash==='#prediagnostic')openD();
}

/* ---- Carrousel des réalisations ---- */
{
const t=document.getElementById('track'),p=document.getElementById('cprev'),n=document.getElementById('cnext');
const step=()=>{const c=t.querySelector('.case');return c?c.getBoundingClientRect().width+16:300;};
const upd=()=>{p.disabled=t.scrollLeft<4;n.disabled=t.scrollLeft+t.clientWidth>=t.scrollWidth-4;};
p.addEventListener('click',()=>t.scrollBy({left:-step()}));
n.addEventListener('click',()=>t.scrollBy({left:step()}));
t.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();t.scrollBy({left:step()});}if(e.key==='ArrowLeft'){e.preventDefault();t.scrollBy({left:-step()});}});
t.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',upd);upd();
}
/* ---- Projets de démonstration : afficher / masquer ---- */
{
const b=document.querySelector('.more'),d=document.getElementById('demos');
if(b&&d)b.addEventListener('click',()=>{const open=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!open));d.hidden=open;});
}


/* ---- Apparition des blocs au défilement ---- */
(function(){
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var root=document.querySelector('.rb'); root.classList.add('anim');
  var groups=['.section .h2','.chat .b','.bento .tile','.list .r','.steps','.steps li','.track','#a-propos .avatar','#faq details','#visite .cta'];
  var els=[];
  groups.forEach(function(sel){
    document.querySelectorAll(sel).forEach(function(el,i){
      if(el.closest('.hero')||el.classList.contains('rv')) return;
      el.classList.add('rv');
      var delay=Math.min(i,6)*90;
      if(el.classList.contains('b')) delay=i*420+(el.classList.contains('me')?700:0);
      el.style.transitionDelay=delay+'ms'; els.push(el);
    });
  });
  // bulle « Robin écrit… » avant la réponse
  var me=document.querySelector('.chat .b.me'), typing;
  if(me){typing=document.createElement('span');typing.className='typing';typing.setAttribute('aria-hidden','true');typing.innerHTML='<i></i><i></i><i></i>';typing.style.display='none';me.parentNode.insertBefore(typing,me);}
  function show(el){
    el.classList.add('in');
    if(el===me){return;}
    if(typing&&el.classList.contains('b')&&el.nextElementSibling===typing){
      setTimeout(function(){typing.style.display='inline-flex';},parseInt(el.style.transitionDelay)+500);
      setTimeout(function(){typing.style.display='none';},parseInt(me.style.transitionDelay));
    }
  }
  if(!('IntersectionObserver' in window)){els.forEach(show);return;}
  var io=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){show(e.target);io.unobserve(e.target);}});},{threshold:.15,rootMargin:'0px 0px -40px 0px'});
  els.forEach(function(el){io.observe(el);});
  setTimeout(function(){els.forEach(function(el){if(el.getBoundingClientRect().top<innerHeight)show(el);});},2500);
})();

/* ---- Langue (FR/EN) et thème (clair/sombre) ---- */
(function(){
var D=window.RB_EN||{}, P=window.RB_EN_PATTERNS||[], L=0, I={fr:-1,en:0};
var orig=new WeakMap(), oattr=new WeakMap(), ATTR=['aria-label','alt','data-soon','title','placeholder'];
function tr(t){var k=t.replace(/\s+/g,' ').trim();if(!k||L<0)return null;var v=D[k];if(v!==undefined)return v;
  for(var i=0;i<P.length;i++){var m=k.match(new RegExp(P[i][0]));if(m)return P[i][1].replace(/\\(\d)/g,function(_,n){return m[n]})}return null}
function doText(n){if(!orig.has(n))orig.set(n,n.nodeValue);var o=orig.get(n);if(L<0){n.nodeValue=o;return}
  var t=tr(o);if(t!==null){var lead=o.match(/^\s*/)[0],trail=o.match(/\s*$/)[0];n.nodeValue=lead+t+trail}else n.nodeValue=o}
function doEl(e){var m=oattr.get(e);if(!m){m={};ATTR.forEach(function(a){if(e.hasAttribute(a))m[a]=e.getAttribute(a)});oattr.set(e,m)}
  for(var a in m){var t=L<0?null:tr(m[a]);e.setAttribute(a,t!==null?t:m[a])}}
function walk(root){var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT|NodeFilter.SHOW_ELEMENT),n=root;
  do{if(n.nodeType===3){var p=n.parentElement;if(p&&!p.closest('script,style'))doText(n)}else if(n.nodeType===1&&ATTR.some(function(a){return n.hasAttribute(a)}))doEl(n)}while(n=w.nextNode())}
var busy=false,obs;
function apply(lang){L=I[lang]===undefined?-1:I[lang];document.documentElement.lang=lang;walk(document.body);if(obs)obs.takeRecords();
  document.title=L<0?'Robin Borreil — Partenaire numérique des petites entreprises, Pays basque':'Robin Borreil — Digital partner for small businesses, Basque Country';
  document.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.lang===lang))});
  try{localStorage.setItem('rb-lang',lang)}catch(e){}}
obs=new MutationObserver(function(ms){if(L<0)return;ms.forEach(function(m){
  if(m.type==='characterData'){orig.delete(m.target);doText(m.target)}
  m.addedNodes.forEach(function(n){if(n.nodeType===3){orig.delete(n);doText(n)}else if(n.nodeType===1)walk(n)});
  if(m.type==='attributes'&&ATTR.indexOf(m.attributeName)>=0){var e=m.target,mm=oattr.get(e)||{};mm[m.attributeName]=e.getAttribute(m.attributeName);oattr.set(e,mm);doEl(e)}
  if(m.type==='childList'&&m.target.nodeType===1&&m.addedNodes.length===1&&m.addedNodes[0].nodeType===3){}
});obs.takeRecords()});obs.observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:ATTR});
document.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){apply(b.dataset.lang)})});
var th=document.getElementById('theme');
function setTheme(t,save){document.documentElement.setAttribute('data-theme',t);var lab=t==='dark'?'Mode clair':'Mode sombre';
  th.setAttribute('aria-label',lab);var m=oattr.get(th);if(m){m['aria-label']=lab;doEl(th)}if(obs)obs.takeRecords();if(save)try{localStorage.setItem('rb-theme',t)}catch(e){}}
th.addEventListener('click',function(){setTheme(document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark',true)});
setTheme(document.documentElement.getAttribute('data-theme'));
apply(window.__rbLang);
})();
