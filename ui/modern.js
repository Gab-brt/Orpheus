'use strict';
Object.assign(paths,{home:'M3 10 12 2l9 8v11h-7v-7h-4v7H3Z',heart:'M12 21 3 12C-2 5 7 0 12 6 17 0 26 5 21 12Z',gear:'M12 9a3 3 0 1 0 .1 0M9 3l3-1 3 1 1 2 4 2 1 3-1 2 1 4-2 2-3 1-2 3h-4l-2-3-3-1-2-2 1-4-1-2 1-3 4-2Z',grid:'M3 3h7v7H3ZM14 3h7v7h-7ZM3 14h7v7H3ZM14 14h7v7h-7Z',rows:'M3 5H21M3 12H21M3 19H21'});
const known17=[
 [/hotel california/i,'Hotel California','Eagles',635770200],
 [/back to black/i,'Back to Black','Amy Winehouse',1440856219],
 [/billie jean/i,'Billie Jean','Michael Jackson',269572838],
 [/mr\.? blue sky/i,'Mr. Blue Sky','Electric Light Orchestra',1054525002]
];
function meta(s){
 const m=db.tags?.[s.id]||{},match=known17.find(([re])=>re.test(s.title)),[title,artist]=originalMeta(s);
 return [m.title||match?.[1]||title,m.artist||match?.[2]||artist,m.album??(s.localCover?s.id:match?.[3])]
}
const fav=id=>db.favorites?.includes(id),song17=id=>songs.find(s=>s.id===id);
function cover17(s){
 const album=meta(s)[2];
 return album&&/^(?:\d+|[a-f0-9]{24})$/.test(album)?`<img src="covers/${album}.jpg" alt="" onerror="this.replaceWith(fallback17('${s.id}'))">`:art(s)
}
function fallback17(id){const el=document.createElement('span');el.innerHTML=art(song17(id));return el.firstChild}
function card17(s){
 const [title,artist]=meta(s);
 return `<article class="card" data-track="${s.id}"><button class="cover" data-open="${s.id}" aria-label="Ouvrir ${esc(title)}">${cover17(s)}<span class="play">${icon('play')}</span></button><div class="info"><button data-open="${s.id}" class="title">${esc(title)}</button><p>${esc(artist)}</p></div><div class="spec">♩ ${s.bpm} BPM　 ·　 ${time(s.duration)}</div><div class="line"><button class="heart" data-fav="${s.id}" aria-pressed="${!!fav(s.id)}" title="Favori">${icon('heart')}</button><button data-options="${s.id}" title="Options du morceau">•••</button></div></article>`
}
const top17=document.querySelector('main header');
top17.insertAdjacentHTML('beforeend',`<div id="views"><button title="Galerie">${icon('grid')}</button><button title="Liste">${icon('rows')}</button></div>`);
Array.from($('views').children).forEach((el,i)=>el.onclick=()=>{db.listMode=!!i;persist();draw()});
function draw(){
 const list=db.lists.find(l=>l.id===view),home=view==='home',learn=view==='learn';
 const side=(key,title,id)=>`<button data-tab="${esc(id)}" class="${id===view?'active':''}">${icon(key)}<b>${esc(title)}</b></button>`;
 $('nav').innerHTML=side('home','Accueil','home')+side('library','Bibliothèque','library')+side('heart','Favoris','fav')+side('book','Apprendre','learn')+'<div class="cap">Playlists<button class="plus" data-new title="Créer une playlist">+</button></div>'+db.lists.map(l=>side('list',l.name,l.id)).join('')+(!db.lists.length?'<button data-new>＋ Créer une playlist</button>':'');
 top17.hidden=home;$('views').hidden=learn;$('search').placeholder=learn?'Rechercher un exercice':'Rechercher un morceau, un artiste, un BPM…';
 Array.from($('views').children).forEach((el,i)=>el.classList.toggle('selected',!!i===!!db.listMode));
 const q=$('search').value.toLowerCase().trim();
 if(learn)return course(q);
 const recent=(db.recent||[]).map(song17).filter(Boolean);
 let items=songs.filter(s=>(!list||list.songs.includes(s.id))&&(view!=='fav'||fav(s.id))&&[...meta(s).slice(0,2),s.bpm,s.title].join(' ').toLowerCase().includes(q));
 if(home){
  const first=recent[0]||items.find(s=>/hotel california/i.test(s.title))||items[0],lesson=lessons.find(x=>!db.passed.includes(x.id));
  const hero=first?meta(first):[],r=db.resume?.[first?.id];
  const cards=recent.length?recent:items;
  $('content').innerHTML=`<div class="section"><h1>Bonjour${db.appearance?.name?' '+esc(db.appearance.name):''}.</h1><button data-import class="primary">＋　Importer</button></div>`+
  (first?`<div class="hero"><div class="blur">${cover17(first)}</div><div class="heroText"><div class="cap">${r?'Reprendre ma session':'À jouer'}</div><h1>${esc(hero[0])}</h1><p>${esc(hero[1])}　·　${r?'Mesure '+r.bar+'　·　'+r.speed+' %':first.bpm+' BPM'}</p><button class="primary" data-open="${first.id}" data-resume="1">${icon('play')} ${r?'Reprendre':'Jouer'}</button></div><div class="sleeve">${cover17(first)}</div></div>
  <div class="section"><h2>${recent.length?'Récemment joués':'Dans ta bibliothèque'}</h2><button data-tab="library">Tout voir →</button></div><div class="grid compact">${cards.slice(0,4).map(card17).join('')}</div>`:'<div class="empty">Importe ton premier fichier audio ou une session HTML Orpheus.</div>')+
  (lesson?`<button class="continue17" data-open="${lesson.id}">${icon('book')} Apprendre　·　${esc(lesson.title)}　→</button>`:'');
  return
 }
 const sorts=[['added','Ajout récent'],['title','Titre'],['artist','Artiste'],['bpm','Tempo'],['duration','Durée'],['recent','Dernière écoute']];
 const by=db.sort||'added';
 if(by!=='added')items.sort((a,b)=>['title','artist'].includes(by)?meta(a)[+(by==='artist')].localeCompare(meta(b)[+(by==='artist')],'fr'):by==='recent'?(recent.includes(a)?recent.indexOf(a):1e6)-(recent.includes(b)?recent.indexOf(b):1e6):a[by]-b[by]);
 $('content').innerHTML=`<div class="section"><h1>${list?esc(list.name):view==='fav'?'Favoris':'Ma bibliothèque'}</h1>${list?'<button data-edit>Modifier</button>':''}<select id="sort17" aria-label="Trier">${sorts.map(([v,t])=>`<option value="${v}" ${by===v?'selected':''}>${t}</option>`).join('')}</select></div>
 <p>${items.length} titre(s)　·　${Math.round(items.reduce((a,s)=>a+s.duration,0)/60)} min</p>`+
 (items.length?`<div class="grid ${db.listMode?'rows17':''}">${items.map(card17).join('')}</div>`:'<div class="empty">'+(list?'<button data-edit>Ajouter des morceaux</button>':view==='fav'?'Clique sur le cœur d’un morceau pour le retrouver ici.':'Aucun morceau à afficher.')+'</div>')+
 '<p class="hint17">Dépose ici tes fichiers audio ou tes sessions HTML.</p>';
 $('sort17').onchange=e=>{db.sort=e.target.value;persist();draw()}
}
function options17(id){
 const s=song17(id),[title,artist,album]=meta(s);
 dialog16(title,`<div class="row16"><button id="lists17">Playlists</button><button id="again17">Réanalyser</button></div>
 <h3>Informations du morceau</h3><label>Titre<input id="title17" maxlength="160" value="${esc(title)}"></label><label>Artiste<input id="artist17" maxlength="120" value="${esc(artist)}"></label>
 <button id="save17" class="primary">Enregistrer</button>
 <h3>Pochette</h3><p>La recherche envoie uniquement ces mots au catalogue Apple. L’image choisie est conservée sur ce PC.</p>
 <label><input id="query17" value="${esc(artist+' '+title)}"><button id="find17">Rechercher</button></label>
 <div id="choices17"></div>${album?'<button id="forget17">Retirer la pochette</button>':''}`);
 $('again17').onclick=()=>proposal(id);
 $('lists17').onclick=()=>{center.close();edit(null,id)};
 function commit(a){
   db.tags??={};db.tags[id]={title:$('title17').value.trim(),artist:$('artist17').value.trim(),album:a};
   persist();draw();center.close()
 }
 $('save17').onclick=()=>commit(album);
 if($('forget17'))$('forget17').onclick=()=>commit(0);
 act16('find17','Recherche…',async()=>{
   const r=await post16('albums',{term:$('query17').value});
   message16(r.length?'Clique sur l’album pour utiliser sa pochette.':'Aucun album trouvé.');
   $('choices17').replaceChildren(...r.map(x=>{
     const b=document.createElement('button');b.textContent=x.title+' · '+x.artist;
     b.onclick=()=>task16('Téléchargement…',async()=>{await post16('artwork',{id:x.id});commit(x.id)});return b
   }))
 })
}
document.addEventListener('contextmenu',e=>{const el=e.target.closest('[data-track]');if(el){e.preventDefault();options17(el.dataset.track)}});
document.addEventListener('click',e=>{
 const d=e.target.closest('button')?.dataset;if(!d)return;
 if(d.fav){db.favorites=fav(d.fav)?db.favorites.filter(v=>v!==d.fav):[...db.favorites||[],d.fav];persist();draw()}
 if(d.options)options17(d.options)
});
document.ondragover=e=>e.preventDefault();
document.ondrop=e=>{
 e.preventDefault();if(!$('session').hidden||center.open||$('import').disabled||!e.dataTransfer.files.length)return;
 $('files').files=e.dataTransfer.files;$('files').dispatchEvent(new Event('change'))
};
$('settings').innerHTML=icon('gear')+' Réglages';
$('settings').onclick=()=>settings17();
function apply17(){
 const a=db.appearance||{},b=document.body;b.dataset.theme=a.theme||'dark';
 b.style.setProperty('--orange',a.accent||'#ff793d');b.classList.toggle('still',a.motion===false);
 document.querySelector('main').style.zoom=(a.scale||100)/100;
 $('frame').contentWindow?.apply17?.(a)
}
window.prefs17=()=>db.appearance||{};
window.title17=id=>song17(id)?meta(song17(id)).slice(0,2).join(' · '):'';
window.resume17=id=>db.resume?.[id]?.pos||0;
window.mark17=(id,pos,bar,speed)=>{db.resume??={};db.resume[id]={pos,bar,speed};persist()};
function expand17(){$('session').classList.remove('mini');$('mini17').hidden=true}
function closePlayer17(){
 $('frame').contentWindow?.deck17?.close();$('frame').srcdoc='';$('session').hidden=true;current=null;expand17()
}
$('back').after(Object.assign(document.createElement('button'),{id:'min17',textContent:'↘ Réduire'}));
$('min17').onclick=()=>{
 if($('frame').dataset.compare||current.tip)return back();
 $('session').classList.add('mini');$('mini17').hidden=false;draw()
};
document.body.insertAdjacentHTML('beforeend','<div id="mini17" hidden><button id="expand17"></button><button id="toggle17">▶</button><input id="scrub17" type="range" min="0" step=".1" aria-label="Position"><span id="clock17"></span><button id="exit17">×</button></div>');
$('expand17').onclick=expand17;$('exit17').onclick=back;
$('exit17').insertAdjacentHTML('beforebegin','<input id="volMini" type="range" min="0" max="100" aria-label="Volume général" title="Volume général">');
$('volMini').oninput=e=>deck17()?.volume(+e.target.value);
const deck17=()=>$('frame').contentWindow?.deck17;
$('toggle17').onclick=()=>deck17()?.toggle();
$('scrub17').oninput=e=>deck17()?.seek(+e.target.value);
setInterval(()=>{
 if($('mini17').hidden||!deck17())return;
 const [t,len,on,volume]=deck17().state();$('volMini').value=volume;
 $('toggle17').textContent=on?'Ⅱ':'▶';$('scrub17').max=len;$('scrub17').value=t;
 $('clock17').textContent=time(t)+' / '+time(len);$('expand17').textContent='↗　'+meta(current)[0]
},250);

function settings17(tab='Apparence'){
 const a=db.appearance??={},init=a.initial??={};
 const fields={
 'Lecteur':[['showKit','Afficher la batterie',true],['waveform','Forme d’onde',true],['visual','Pulsation visuelle',false]],
 'Partition':[['colors','Notes colorées',false],['rows','Lignes',2,1,2],['span','Mesures par ligne',4,1,4],['zoom','Taille des notes (%)',100,85,125]],
 'Batterie virtuelle':[['preview','Anticiper les frappes',false],['lead','Anticipation (ms)',300,100,500],['scale','Taille (%)',100,60,100],['labels17','Noms des éléments',true]],
 'Audio':[['synth','Batterie guide',false],['guideGain','Volume du guide',58,0,100],['click','Volume du clic',48,0,100]],
 'Entraînement':[['metro','Métronome',false],['accent','Accentuer le premier temps',true],['recount','Décompte à chaque tour',false]]
 };
 const tabs=['Apparence',...Object.keys(fields),'Moteur et GPU','Stockage','Raccourcis'];
 dialog16('Réglages',`<div class="settings17"><div class="tabs17">${tabs.map(t=>`<button class="${t===tab?'active':''}">${t}</button>`).join('')}</div><div><h2>${tab}</h2><div id="settingsPane"></div></div></div>`);
 center.querySelectorAll('.tabs17 button').forEach(b=>b.onclick=()=>settings17(b.textContent));
 const pane=$('settingsPane');
 if(tab==='Apparence'){
 pane.innerHTML=`<h3>Thème de l’interface</h3><div id="themes">${['Sombre','Clair','Contraste'].map((t,i)=>`<button data-theme="${['dark','light','contrast'][i]}"><i></i>${t}</button>`).join('')}</div>
 <h3>Couleur d’accent</h3><div class="swatches">${['#ff793d','#fc719a','#b997ff','#68adff','#46d4c8','#86d778','#ffd052'].map(c=>`<button data-color="${c}" style="background:${c}" aria-label="${c}"></button>`).join('')}</div>
 <label>Prénom<input id="user17" maxlength="25"></label><label>Taille des menus<select id="ui17"><option>90</option><option>100</option><option>110</option><option>120</option></select> %</label><label><input id="anim17" type="checkbox">Animations</label>`;
 const change=(k,v)=>{a[k]=v;persist();apply17();draw();highlight()};
 function highlight(){
  pane.querySelectorAll('[data-theme]').forEach(b=>b.classList.toggle('active',b.dataset.theme===(a.theme||'dark')));
  pane.querySelectorAll('[data-color]').forEach(b=>b.textContent=b.dataset.color===(a.accent||'#ff793d')?'✓':'')
 }
 highlight();pane.querySelectorAll('[data-theme]').forEach(b=>b.onclick=()=>change('theme',b.dataset.theme));
 pane.querySelectorAll('[data-color]').forEach(b=>b.onclick=()=>change('accent',b.dataset.color));
 $('anim17').checked=a.motion!==false;$('anim17').onchange=e=>change('motion',e.target.checked);
 $('ui17').value=a.scale||100;$('ui17').onchange=e=>change('scale',+e.target.value);
 $('user17').value=a.name||'';$('user17').onchange=e=>change('name',e.target.value.trim())
 }else if(fields[tab]){
   pane.innerHTML='<p>Valeurs pour les titres ouverts pour la première fois. Les morceaux déjà personnalisés gardent leurs réglages.</p>';
   for(const [k,t,v,min,max] of fields[tab]){
     const label=document.createElement('label'),input=document.createElement('input');label.textContent=t;
     if(typeof v==='number'){input.type='number';input.min=min;input.max=max;input.value=init[k]??v}
     else{input.type='checkbox';input.checked=init[k]??v}
     input.onchange=()=>{if(input.type==='number'&&(!input.value||!input.checkValidity())){input.value=init[k]??v;return}init[k]=input.type==='checkbox'?input.checked:+input.value;persist()};
     label.append(input);pane.append(label)
   }
 }else if(tab==='Raccourcis'){
 pane.innerHTML='<p>Espace　Lecture ou pause</p><p>← / →　Reculer ou avancer de cinq secondes</p><p>A / B　Début et fin de boucle</p><p>L　Activer la boucle</p><p>M　Métronome</p><p>G　Guide</p><p>F　Mode Scène</p><p>Échap　Quitter le panneau ou l’édition</p>'
 }else{
   pane.innerHTML='<p>Analyse, modèles, diagnostic, emplacement des fichiers et copies de sauvegarde.</p><button class="primary">Ouvrir les réglages avancés</button>';
   pane.querySelector('button').onclick=async()=>{await settings16();if(tab==='Stockage'){const el=$('music16').closest('details');el.open=true;el.scrollIntoView()}}
 }
}
