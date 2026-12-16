'use strict';
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const paths={library:'M4 4v16M9 4v16M14 5l6 14',book:'M12 6Q6 2 2 5v14q5-3 10 1 5-4 10-1V5q-5-3-10 1v14',list:'M3 5h16M3 11h9M3 17h6M19 11v7a3 2 0 1 1-3-2h3l0-5 3 1',search:'M20 20l-5-5M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0',add:'M3 5h17M3 11h9M3 17h7M18 12v10m-5-5h10',play:'M8 5L19 12 8 19Z',next:'M4 12h16m-6-6 6 6-6 6'};
function icon(key){return '<svg width="20" height="20" viewBox="0 0 24 24" fill="'+(key==='play'?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[key]+'"/></svg>'}
$('glass').innerHTML=icon('search');
let songs=[],lessons=[],view='home',current=null,db={lists:[],passed:[]},saving=Promise.resolve();
const isTour17=window!==top && window.frameElement?.id==='visitScreen';
const persist=()=>{
 if(isTour17)return Promise.resolve();
 const body=JSON.stringify(db);
 saving=saving.then(()=>fetch('prefs',{method:'POST',headers:{'X-Orpheus':'1'},body,keepalive:new Blob([body]).size<64000})).then(r=>{if(!r.ok)throw Error()}).catch(()=>alert('Sauvegarde impossible. Vérifie que le moteur local fonctionne.'));
};
let defaults16={};
window.readPlayer=id=>({speed:defaults16.speed,master:defaults16.volume,...db.appearance?.initial,...db.players?.[id]});
window.writePlayer=(id,settings)=>{
 db.players??={};
 db.players[id]=settings;
 persist()
};
// La file reste vivante lorsque le lecteur est fermé.
let writes=Promise.resolve(),pending=0;
const unsaved=new Map();
window.storeScore=(id,state)=>{
 if(isTour17)return Promise.resolve();
 const body=JSON.stringify(state);
 unsaved.set(id,body);pending++;
 const task=writes.then(async()=>{
   const r=await fetch('score/'+id,{method:'POST',headers:{'X-Orpheus':'1'},body});
   if(!r.ok)throw Error('Échec de sauvegarde');
   if(unsaved.get(id)===body)unsaved.delete(id)
 }).finally(()=>pending--);
 writes=task.catch(()=>{});
 return task
};
window.loadScore=async id=>{
 if(isTour17)return {};
 await writes;
 if(unsaved.has(id))return JSON.parse(unsaved.get(id));
 const r=await fetch('score/'+id);
 if(!r.ok)throw Error('Partitions indisponibles');
 return r.json()
};
window.addEventListener('beforeunload',e=>{
 if(pending||unsaved.size){e.preventDefault();e.returnValue=true}
});

const levelNames=['Les fondamentaux','Premiers rythmes','Coordination','Indépendance et rudiments','Mise en pratique'];
const time=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
function art(s){
 let n=parseInt(s.id.slice(-5),16);
 let palette=[['#ffb363','#db5131','#3d1921'],['#c4c6ff','#7170d7','#242241'],['#a3ece0','#177373','#0d2b37'],['#ffb9cf','#b74e7f','#452540']][n%4];
 let [a,b,c]=palette,p='';
 if(/back to black/i.test(s.title)){
   a='#dfd0b9';b='#706862';c='#161619';
   p='<rect width="480" height="296" fill="#222124"/><path fill="'+a+'" d="M55 0H330L80 300H-195Z"/>';
   for(let i=0;i<32;i++)p+='<ellipse cx="273" cy="142" rx="'+(212-i*5)+'" ry="'+(241-i*6)+'" transform="rotate(42 273 142)" fill="'+c+'" stroke="'+a+'" stroke-width="1.6"/>';
   p+='<circle cx="273" cy="142" r="44" fill="#ef6644"/><circle cx="273" cy="142" r="7" fill="#171719"/>';
 }else{
   if(/hotel california/i.test(s.title))[a,b,c]=['#ffd279','#e65132','#38192b'];
   p='<defs><linearGradient id="sun'+s.id+'" x2="0" y2="1"><stop stop-color="'+b+'"/><stop offset="1" stop-color="'+a+'"/></linearGradient></defs><rect width="480" height="296" fill="url(#sun'+s.id+')"/><circle cx="'+(155+n%142)+'" cy="142" r="97" fill="'+a+'"/>';
   for(let j=0;j<6;j++){
     let d='M0 300';
     for(let i=0;i<=480;i+=8)d+=' L'+i+' '+(155+j*24+32*Math.sin(i/73+n+j)+9*Math.sin(i/27+j)+4*Math.cos(i/13+n));
     p+='<path d="'+d+'L480 300Z" fill="'+c+'" opacity="'+(.25+j*.145)+'"/>'
   }
 }
 return '<svg class="art" viewBox="0 0 480 296" aria-hidden="true">'+p+'</svg>'
}
function originalMeta(s){
 let a=s.title.replace(/\s*\((Official Audio|Lyrics|Official Video)\)\s*$/i,'').split(' - ');
 return a.length>1?[a.slice(1).join(' - '),a[0]]:[a[0],'Session locale']
}
function openView(v){view=v;$('search').value='';draw();window.scrollTo(0,0)}
function course(q){
 const next=lessons.find(x=>!db.passed.includes(x.id));
 let html='<div class="cap">École de batterie</div><h1>Apprentissage</h1><div class="course"><div><div class="cap">'+db.passed.length+' / '+lessons.length+' exercices validés</div><h2>'+esc(next?next.title:'Parcours terminé')+'</h2><progress max="20" value="'+db.passed.length+'"></progress></div>'+(next?'<button class="primary" data-open="'+next.id+'">'+(db.passed.length?'Continuer':'Commencer')+' →</button>':'')+'</div>';
 for(let i=1;i<=5;i++){
   let all=lessons.filter(s=>s.level===i),visible=all.filter(s=>s.title.toLowerCase().includes(q));
   if(!visible.length)continue;
   html+='<details '+(q||i===(next?.level||1)?'open':'')+'><summary><span>0'+i+'</span>'+levelNames[i-1]+'<small>'+all.filter(s=>db.passed.includes(s.id)).length+' / 4</small></summary>'+visible.map(s=>{
     let pass=db.passed.includes(s.id);
     return '<button class="lesson" data-open="'+s.id+'"><span class="badge '+(pass?'passed':'')+'">'+(pass?'✓':lessons.indexOf(s)+1)+'</span>'+esc(s.title)+'<small>'+s.bpm+' BPM</small>'+icon('next')+'</button>'
   }).join('')+'</details>'
 }
 $('content').innerHTML=html
}
function edit(id,assign){
 const target=db.lists.find(l=>l.id===id);
 const options=assign?db.lists:songs;
 $('modalTitle').textContent=assign?'Ajouter aux playlists':target?'Modifier la playlist':'Nouvelle playlist';
 const choice=options.map(x=>'<label><input type="checkbox" value="'+x.id+'" '+((assign?x.songs.includes(assign):target?.songs.includes(x.id))?'checked':'')+'>'+esc(assign?x.name:x.title)+'</label>').join('');
 const name='<input type="text" maxlength="60" placeholder="'+(assign?'Nouvelle playlist':'Nom de la playlist')+'" value="'+esc(target?.name||'')+'" '+(assign?'':'required')+'>';
 $('fields').innerHTML=assign?choice+name:name+choice;
 if(target){
  const remove=document.createElement('button');
  remove.type='button';remove.textContent='Supprimer la playlist';
  remove.onclick=()=>{
   if(!confirm('Supprimer cette playlist ? Les morceaux resteront dans la bibliothèque.'))return;
   db.lists=db.lists.filter(l=>l.id!==id);persist();$('dialog').close();openView('library')
  };
  $('fields').append(remove)
 }
 $('form').onsubmit=e=>{
   e.preventDefault();
   const title=$('fields').querySelector('[type=text]').value.trim();
   const ids=Array.from($('fields').querySelectorAll('input:checked'),x=>x.value);
   if(!title&&!assign)return;
   if(title&&db.lists.some(l=>l.id!==id&&l.name.toLowerCase()===title.toLowerCase())){alert('Ce nom existe déjà.');return}
   if(assign)for(const l of db.lists){l.songs=l.songs.filter(k=>k!==assign);if(ids.includes(l.id))l.songs.push(assign)}
   if(title){
     const l=target||{id:'p'+Date.now()};l.name=title;l.songs=assign?[assign]:ids;
     if(!target)db.lists.push(l);
     if(!assign)view=l.id
   }
   persist();$('dialog').close();$('search').value='';draw()
 };
 $('dialog').showModal()
}
const playerSource=fetch('player.html').then(r=>r.text());
async function openSong(id,compare='',resume=false){
 if(current&&current.id===id&&!compare&&!$('frame').dataset.compare){expand17();return}
 if(current)closePlayer17();
 $('frame').dataset.resume=resume?'1':'';
 if(!compare&&song17(id)){db.recent=[id,...(db.recent||[]).filter(k=>k!==id)].slice(0,30);persist()}
 expand17();
 $('frame').dataset.compare=compare;$('min17').hidden=!!compare;
 current=lessons.concat(songs).find(s=>s.id===id);if(!current)return;
 $('session').hidden=false;
 $('context').textContent=compare?(compare==='new'?'Proposition':'Analyse actuelle')+' · consultation seule · '+meta(current)[0]:current.tip||'Ma bibliothèque  /  '+meta(current)[0];
 $('done').hidden=!current.tip;
 $('done').textContent=db.passed.includes(id)?'Validé ✓  ·  Annuler':'Valider l’exercice';
 $('frame').dataset.track=id;
 $('frame').srcdoc=await playerSource;
 $('frame').focus()
}
function back(){
 const compare=$('frame').dataset.compare,id=current?.id;
 closePlayer17();draw();if(compare)proposal(id)
}
$('done').onclick=()=>{let id=current.id;db.passed=db.passed.includes(id)?db.passed.filter(k=>k!==id):[...db.passed,id];persist();back()};
$('back').onclick=back;
$('cancel').onclick=()=>$('dialog').close();
$('search').oninput=()=>draw();
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return;
 const d=b.dataset;
 if(d.tab)openView(d.tab);
 if(d.open)openSong(d.open,'',d.resume==='1');
 if(d.new!==undefined)edit();
 if(d.edit!==undefined)edit(view);
 if(d.rean)proposal(d.rean);
 if(d.assign)edit(null,d.assign);
 if((d.import!==undefined||b.id==='import')&&!$('import').disabled)$('files').click()
});
let batch='',status='',results=[],percent=0;
function receive(m){
 if(m.songs){songs=m.songs;draw();return}
 const p=$('progress');
 if(m.start){
  if(m.index===1)results=[];
  $('import').disabled=true;batch=m.index+' / '+m.total+' · '+m.start;percent=2;status='Préparation du fichier'
 }
 if(m.status){
   const parts=m.status.match(/(\d+) \/ (\d+) s/);
   if(parts&&percent<72){percent=Math.round(5+64*parts[1]/parts[2]);status=m.status.includes('détaillée')?'HTDemucs FT · séparation détaillée':'Séparation de la batterie'}
   const step={CROSS:[80,'Vérification croisée'],RETRY:[3,'Nouvel essai sur processeur'],SESSION:[35,'Import de la session'],TRANSCRIPTION:[72,'Transcription des frappes'],TEMPO:[87,'Détection du tempo'],ENCODAGE:[95,'Préparation du lecteur']}[m.status];
   if(step)[percent,status]=step
 }
 if(m.failed)results.push(m.failed+' · '+m.reason);
 if(m.added)results.push(m.added+' · '+(m.duplicate?'Déjà dans la bibliothèque':'Ajouté'));
 p.hidden=false;
 if(m.finished){
   $('import').disabled=false;
   p.innerHTML='<div style="max-height:40vh;overflow:auto">'+results.map(esc).join('<br>')+'</div><button>Fermer</button>';
   p.querySelector('button').onclick=()=>p.hidden=true
 }else p.innerHTML='<b>'+esc(batch)+'</b><p>'+esc(status)+' · '+percent+' %</p><progress max="100" value="'+percent+'"></progress>'
}
const get=async path=>(await fetch(path)).json();
document.addEventListener('DOMContentLoaded',()=>{
Promise.all(isTour17?[get('practice/index.json'),[],{lists:[],passed:[]},{speed:100,volume:85,quality:'studio'}]:[get('practice/index.json'),get('catalog'),get('prefs'),get('config')]).then(data=>{
 [lessons,songs,db,defaults16]=data;$('quality').value=defaults16.quality;apply17();draw();window.startTour17?.()
}).catch(()=>{$('content').textContent='Rouvre Orpheus depuis le Bureau pour retrouver ta bibliothèque.'});
});
if(!isTour17)setInterval(()=>get('status').then(m=>{if(m.status&&$('import').disabled)receive(m)}).catch(()=>{}),1500);
$('files').onchange=async e=>{
 const files=Array.from(e.target.files);e.target.value='';
 if(!files.length)return;
 const quality=$('quality').value; $('quality').disabled=true;
 for(const [i,file] of files.entries()){
   receive({start:file.name,index:i+1,total:files.length});
   try{
    const r=await fetch('import',{method:'POST',body:file,headers:{'X-Quality':quality,'X-Name':encodeURIComponent(file.name),'X-Orpheus':'1'}});
    const data=await r.json();
    if(data.error)throw Error(data.error);
    receive({added:file.name,duplicate:data.duplicate});
    receive({songs:await get('catalog')})
   }catch(error){receive({failed:file.name,reason:error.message})}
 }
 $('quality').disabled=false;receive({finished:true})
};
window.addEventListener('beforeunload',e=>{if($('import').disabled){e.preventDefault();e.returnValue=true}});

