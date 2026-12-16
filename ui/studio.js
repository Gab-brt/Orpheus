'use strict';
const center=$('center'),mb=n=>Math.round(n/1048576)+' Mo';
let busy16=false;
function dialog16(title,body){
 center.innerHTML='<div class="bar"><h2>'+esc(title)+'</h2><button id="leave16">Fermer</button></div><section>'+body+'</section><p role="status" id="msg16" class="note"></p>';
 $('leave16').onclick=()=>center.close();
 if(!center.open)center.showModal();
 center.scrollTop=0
}
center.oncancel=e=>{if(busy16)e.preventDefault()};
const message16=t=>$('msg16').textContent=t;
async function post16(path,data={},headers=null){
 const r=await fetch(path,{method:'POST',headers:{'X-Orpheus':'1',...headers},body:headers?data:JSON.stringify(data)});
 const res=await r.json();if(!r.ok||res.error)throw Error(res.error||'Opération impossible.');return res
}
async function task16(text,fn){
 if(busy16)return;
 busy16=true;
 const nodes=[...center.querySelectorAll('button:not(:disabled),select:not(:disabled),input:not(:disabled)')];
 nodes.forEach(el=>el.disabled=true);
 message16(text);
 try{await Promise.all([writes,saving]);if(unsaved.size)throw Error('Enregistre tes corrections avant de continuer.');await fn()}
 catch(e){message16(e.message)}
 finally{busy16=false;nodes.forEach(el=>el.disabled=false)}
}
const act16=(id,text,fn)=>$(id).onclick=()=>task16(text,fn);
async function settings16(){
 const d=await get('system'),c=d.config,g=d.device;
 const row=h=>esc(h.date)+' · '+esc(h.quality)+' · '+h.mode.toUpperCase()+' · '+h.seconds+' s'+(h.fallback?' · reprise CPU':'')+esc(h.error?' · '+h.error:'');
 dialog16('Moteur et stockage',
 '<article><b>'+esc(g.name||'Processeur local')+'</b><p>'+(g.total?g.used+' / '+g.total+' Mo vidéo utilisés · GPU '+g.usage+' %<br>':'')+d.ram+' Mo de RAM disponibles · '+(d.installed?'Modules CUDA installés':'Calcul sur processeur')+'</p>'+
 '<label><input id="gpu16" type="checkbox" '+(c.gpu?'checked':'')+'>Utiliser le GPU si disponible</label>'+
 '<div class="pair"><label>Budget vidéo<select id="mem16">'+[2048,3072,4096,4608,5120,6144,7168].map(n=>'<option value="'+n+'">'+n+' Mo</option>').join('')+'</select></label><label>Analyse<select id="q16">'+$('quality').innerHTML+'</select></label></div>'+
 '<small>Budget par moteur, hors pilotes. Reprise automatique sur processeur si nécessaire. Studio croise trois détections.</small></article>'+
 '<h3>Première ouverture d’un morceau</h3><div class="pair"><label>Vitesse (%)<input type="number" id="speed16" min="25" max="100" value="'+c.speed+'"></label><label>Volume (%)<input type="number" id="vol16" min="0" max="100" value="'+c.volume+'"></label></div>'+
 '<details><summary>Stockage · '+mb(d.space)+'</summary><p>Pour déplacer les morceaux, indique un nouveau dossier local. La copie d’origine est conservée.</p><label>Musique<input id="music16" value="'+esc(d.music)+'"></label><label>Archives<input id="archives16" value="'+esc(d.archives)+'"></label></details>'+
 '<label><input type="checkbox" id="auto16" '+(c.autoBackup?'checked':'')+'>Sauvegarder avant chaque import</label><button class="primary" id="cfg16">Enregistrer les réglages</button>'+
 '<h3>Sauvegarde et restauration</h3><p>Morceaux, partitions, playlists, préférences et progression. Une copie est faite avant chaque restauration ou remplacement.</p>'+
 '<div class="row16"><button id="copy16">Créer une copie</button><select id="copies16" aria-label="Archives">'+d.copies.map(n=>'<option>'+esc(n)+'</option>').join('')+'</select><button id="restore16" '+(d.copies.length?'':'disabled')+'>Restaurer</button></div>'+
 '<details><summary>Modèles et diagnostic</summary><div id="models16">'+Object.entries(d.models).map(([k,n])=>'<p>'+esc(k)+' · '+mb(n)+'</p>').join('')+'</div><div class="row16"><button id="check16">Vérifier</button><button id="repair16">Installer / réparer</button><button id="bench16">Test de calcul</button></div><p>Les versions sont fixées par Orpheus. Seuls les fichiers absents ou altérés sont téléchargés. Le test utilise les réglages enregistrés.</p></details>'+
 '<details><summary>Dernières analyses · '+d.history.length+'</summary><p>'+d.history.map(row).join('<br>')+'</p></details>');
 $('leave16').textContent='Retour';$('leave16').onclick=()=>settings17('Moteur et GPU');
 $('mem16').value=c.memory;$('q16').value=c.quality;
 act16('cfg16','Enregistrement…',async()=>{
   await post16('saveConfig',{gpu:$('gpu16').checked,memory:+$('mem16').value,quality:$('q16').value,speed:+$('speed16').value,volume:+$('vol16').value,music:$('music16').value,archives:$('archives16').value,autoBackup:$('auto16').checked});
   defaults16=await get('config');$('quality').value=defaults16.quality;await settings16();message16('Réglages enregistrés.')
 });
 act16('copy16','Vérification de la copie…',async()=>{
   const r=await post16('backup');await settings16();message16('Copie vérifiée · '+r.name)
 });
 act16('restore16','Restauration…',async()=>{
   if(!confirm('Revenir au contenu de cette sauvegarde ? La bibliothèque actuelle sera archivée.'))return message16('');
   if(current){closePlayer17();await saving}
   await post16('restore',{name:$('copies16').value});location.reload()
 });
 for(const [id,path] of [['check16','verify'],['repair16','repair']])act16(id,'Vérification des empreintes…',async()=>{
   const r=await post16(path);
   $('models16').innerHTML=Object.entries(r).map(([n,ok])=>'<p>'+esc(n)+(ok?' · vérifié':' · à réparer')+'</p>').join('');
   message16(Object.values(r).every(Boolean)?'Les quatre modèles sont prêts.':'Utilise Installer / réparer.')
 });
 act16('bench16','Test en cours…',async()=>{const r=await post16('benchmark');message16('20 produits matriciels · '+r.mode.toUpperCase()+' · '+r.ms+' ms')})
}
$('settings').onclick=settings16;
async function proposal(id){
 if(current?.id===id){closePlayer17();await saving}
 const d=await get('compare/'+id),song=songs.find(s=>s.id===id);
 const summary=(item,name,btn)=>'<article><b>'+name+'</b><p class="stat">'+item.hits+' frappes</p><p>'+item.bpm+' BPM · '+item.bars+' mesures<br>'+item.sections+' sections'+(item.uncertain==null?'':' · '+item.uncertain+' à vérifier')+'</p><button id="'+btn+'">Écouter et voir</button></article>';
 dialog16(song.title,(d.new?
 '<div class="pair">'+summary(d.old,'Actuelle','old16')+summary(d.new,'Proposition','new16')+'</div>'+
 '<p>La nouvelle analyse devient la référence. Les variantes existantes ('+d.variants.length+') gardent leurs propres notes et leur grille. Vérifie leur calage. Recalculer les frappes réinitialise leurs validations.</p>'+
 '<div class="row16"><button id="accept16" class="primary">Sauvegarder et remplacer</button><button id="drop16">Écarter la proposition</button></div>':
 '<h3>Nouvelle analyse</h3><p>Orpheus utilise la piste originale de la session. Pour la meilleure qualité, sélectionne le fichier source de la même édition.</p><input type="file" id="source16" accept=".wav,.mp3,.ogg,.flac,.m4a,.aac"><label>Mode<select id="mode16">'+$('quality').innerHTML+'</select></label>'+
 ['Séparation audio','Frappes et techniques','Tempo et grille','Structure et repères'].map((t,i)=>'<label><input type="checkbox" name="part16" value="'+'ants'[i]+'" checked>'+t+'</label>').join('')+
 '<p>Décoche les éléments à conserver. Les repères manuels seront remplacés si la structure est cochée. Tu pourras comparer avant de décider.</p><button class="primary" id="run16">Lancer l’analyse</button><progress hidden id="work16"></progress>'));
 if(d.new){
   for(const kind of ['old','new'])$(kind+'16').onclick=()=>{center.close();openSong(id,kind)};
   act16('accept16','Sauvegarde et installation…',async()=>{
     const r=await post16('accept',{id});songs=await get('catalog');draw();center.close();alert('Analyse mise à jour. Copie conservée dans '+r.name)
   });
   act16('drop16','Suppression de la proposition…',async()=>{await post16('discard',{id});center.close()});
   return
 }
 $('mode16').value=$('quality').value;
 act16('run16','Préparation du morceau…',async()=>{
   const file=$('source16').files[0],flags=[...center.querySelectorAll('[name=part16]:checked')].map(e=>e.value).join('');
   if(!flags)throw Error('Choisis au moins un élément.');
   $('work16').hidden=false;
   const tick=setInterval(async()=>{
     const {status}=await get('status');
     if($('work16')&&!$('work16').hidden&&status)message16(({TRANSCRIPTION:'Transcription des frappes',CROSS:'Deuxième séparation',TEMPO:'Vérification du tempo',ENCODAGE:'Préparation de la comparaison',RETRY:'Nouvel essai sur processeur'})[status]||status)
   },900);
   try{await post16('reanalyze/'+id,file||null,{'X-Flags':flags,'X-Quality':$('mode16').value,'X-Name':encodeURIComponent(file?.name||'')})}
   finally{clearInterval(tick);$('work16').hidden=true}
   await proposal(id)
 })
}
