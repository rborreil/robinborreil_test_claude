"""Régénère strategie-offres.html depuis les fichiers Markdown du dépôt (à lancer depuis ce dossier)."""
import markdown,re,datetime
R='../../'
s=open('strategie-offres.html',encoding='utf-8').read()
docs=[('00-strategy/positionnement.md','Positionnement','t-or'),('03-commercial/offers/catalogue-interne.md','Offres et prix','t-ink'),('03-commercial/offers/abonnements.md','Abonnements','t-soft'),('00-strategy/acquisition.md','Acquisition','t-or'),('00-strategy/secteurs.md','Secteurs cibles','t-ink'),('00-strategy/revue-critique.md','Revue critique','t-soft'),('00-strategy/architecture-editoriale.md','Site internet','t-or')]
head=s.split('<section class="guide">',1)[0]
mois=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
d=datetime.date.today(); head=re.sub(r'(Rassemblé|Mis à jour) le [^·<]*?(?= depuis)',f'Mis à jour le {d.day} {mois[d.month-1]} {d.year}',head)
body=''
for i,(p,lab,cls) in enumerate(docs):
    t=open(R+p,encoding='utf-8').read(); title=t.splitlines()[0][2:].strip()
    h=markdown.markdown('\n'.join(t.splitlines()[1:]),extensions=['tables','sane_lists']).replace('<h2>','<h3>').replace('</h2>','</h3>')
    body+=f'<section class="guide"><div class="ghead {cls}"><span class="num">{i+1} · {lab}</span><h2>{title}</h2></div>{h}</section>'
segs=re.split(r'(<pre>.*?</pre>|<code>.*?</code>)',head+body+'</body></html>',flags=re.S)
pat=re.compile(r'(\d) (€|%|h\b|min\b|jours|ans\b|mois|pages)')
for i in range(0,len(segs),2):
    segs[i]=pat.sub('\\1\u00a0\\2',segs[i]); segs[i]=re.sub(r'(\d) (\d{3})\b','\\1\u00a0\\2',segs[i])
open('strategie-offres.html','w',encoding='utf-8').write(''.join(segs))
