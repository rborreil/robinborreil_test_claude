/* Pages légales : thème et langue. Le titre anglais est lu dans <html data-title-en>. */
(function(){var th=document.getElementById('theme');th.addEventListener('click',function(){var t=document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',t);try{localStorage.setItem('rb-theme',t)}catch(e){}});
var T={fr:document.title,en:document.documentElement.dataset.titleEn};
function setLang(l){document.documentElement.lang=l;document.title=T[l];document.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.lang===l))});th.setAttribute('aria-label',l==='en'?'Change theme':'Changer de thème');try{localStorage.setItem('rb-lang',l)}catch(e){}}
document.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){setLang(b.dataset.lang)})});
setLang(window.__rbLang==='en'?'en':'fr');
function jump(){if(location.hash&&document.documentElement.lang==='en'){var h=location.hash.slice(1),t=document.getElementById(h.indexOf('en-')===0?h:'en-'+h);if(t)t.scrollIntoView()}
else if(location.hash.indexOf('#en-')===0){var f=document.getElementById(location.hash.slice(4));if(f)f.scrollIntoView()}}
if(document.readyState==='complete')jump();else addEventListener('load',function(){setTimeout(jump,0)});})();
