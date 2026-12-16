'use strict';
(()=>{
 const id='a'.repeat(24);
 // La visite utilise les vrais écrans dans une fenêtre isolée, sans accès aux données du musicien.
 if(isTour17){
  window.startTour17=async()=>{
   try{
    const lesson=await get('practice/lesson19.json');
    window.demoSong17={...lesson,id,label:'Démonstration',title:'Orpheus - Rythme pop',sections:[[0,'Couplet'],[lesson.duration/2,'Refrain']],confidence:lesson.hits.map((_,i)=>i%3?95:52)};
    songs=[{id,title:demoSong17.title,bpm:lesson.bpm,duration:lesson.duration}];
    db.recent=[id];draw();window.ready17=true;
   }catch{window.ready17=false}
  };
  return;
 }
 // Écran, cible, titre, aide, présence dans le parcours court.
 const chapters={
 'Accueil et bibliothèque':[
  ['home','.hero','Reprendre un morceau','Clique sur la pochette pour ouvrir le lecteur. Après une première écoute, Reprendre te replace à la dernière position enregistrée, en pause.',1],
  ['library','#quality','Choisir la qualité','Avant un import audio, choisis Standard pour un essai rapide, Détaillée pour une séparation plus poussée ou Studio pour croiser les détections et repérer les frappes à vérifier.'],
  ['library','#import','Importer ta musique','Choisis un ou plusieurs fichiers audio, par exemple un MP3, ou une ancienne session HTML. Orpheus garde le résultat dans ta bibliothèque. Une session HTML conserve son analyse.',1],
  ['library','#searchBox','Retrouver un titre','Tape un titre, un artiste ou un tempo. Efface la recherche pour revoir tous tes morceaux.'],
  ['library','#views','Choisir la présentation','Passe des pochettes à la liste pour comparer plusieurs morceaux. Le menu de tri sous la barre de recherche change leur ordre.'],
  ['library','.card .line','Favoris et menu du morceau','Le cœur ajoute le titre aux favoris. Clique sur les trois points ou fais un clic droit sur la carte pour accéder au titre, à la pochette et à la réanalyse.'],
  ['options','#query17','Trouver une pochette','Vérifie les termes proposés avant de lancer la recherche en ligne. Seule ta requête part vers le catalogue Apple. Choisis ensuite la bonne pochette.'],
  ['options','#again17','Réanalyser un morceau','Pour profiter de Studio sur un ancien titre, choisis Réanalyser. Compare les deux partitions sur le même passage avant d’accepter la nouvelle analyse.'],
  ['library','[data-new]','Créer une playlist','Clique sur +, nomme ta playlist et coche les titres à regrouper. Retirer un morceau de la playlist le conserve dans la bibliothèque.'],
  ['learn','.course','Apprendre à ton rythme','Les exercices sont classés en cinq niveaux. Ouvre un chapitre, joue un exercice, puis choisis Valider l’exercice quand tu le maîtrises.',1]
 ],
 'Lecteur et batterie':[
  ['play','#play','Lancer la lecture','Appuie sur Espace ou sur le bouton de lecture. En pause, prends le temps de repérer la prochaine frappe sur la portée.',1],
  ['play','#sheet','Suivre la partition','Le trait suit la musique. Les notes alignées verticalement se jouent ensemble. Clique sur la portée pour revenir sur un temps précis.',1],
  ['play','#kit','Se repérer sur la batterie','Vue depuis ton siège, la batterie s’allume à chaque frappe. Pédale de charleston à gauche, grosse caisse à droite.',1],
  ['play','#wave','Se déplacer dans la musique','Clique ou fais glisser le curseur sur la forme d’onde. Les repères au-dessus permettent de rejoindre directement une section du morceau.'],
  ['play','#speed','Ralentir sans perdre le fil','Choisis par exemple 70 % pour décomposer un passage. La partition et les indications de la batterie restent synchronisées.',1],
  ['play','#guideToggle','Entendre les notes écrites','Le bouton Guide superpose une batterie synthétisée qui joue la partition active. Essaie-le avec la piste sans batterie pour entendre tes corrections.'],
  ['play','#console17','Ouvrir la table de mixage','Clique sur Mixage pour régler séparément la musique, la batterie et les aides sonores.'],
  ['play','#full','Utiliser tout l’écran','Passe en plein écran avec F. Pour parcourir ta bibliothèque sans fermer le morceau, utilise plutôt Réduire dans la barre du haut.']
 ],
 'Entraînement et boucles':[
  ['play','#train17','Ouvrir Entraînement','Passe de Jouer à Entraînement pour travailler un passage. Les onglets du panneau regroupent les réglages détaillés.',1],
  ['quick17','#first17','Répéter des mesures','Indique la première et la dernière mesure de ton passage. Commence par deux mesures à vitesse réduite avant d’allonger la boucle.'],
  ['loops','#markA','Poser les bornes A et B','Dans Boucles, place le curseur au début et appuie sur A, puis à la fin et appuie sur B. La touche L active ou désactive la répétition.',1],
  ['loops','#selectBars','Sélectionner sur la portée','Active la sélection puis clique sur les mesures qui délimitent le passage. Tout remet les bornes aux extrémités du morceau.'],
  ['loops','#loopName','Mémoriser une boucle','Donne un nom au passage, par exemple « Fill du refrain », puis enregistre-le pour le retrouver à la prochaine séance.'],
  ['quick17','#pre17','Prendre le départ','Le décompte te laisse le temps de prendre tes baguettes avant la lecture. Choisis sa durée ou désactive-le.'],
  ['quick17','#metro17','Garder le tempo','Active le métronome pour entendre la pulsation. Hors édition, M bascule le clic. Règle son volume dans le mixage.'],
  ['practice','#ramp','Accélérer progressivement','Dans Tempo, active l’accélération en boucle. Choisis un petit palier et une vitesse cible. Le tempo augmente après le nombre de répétitions choisi.'],
  ['adapt','#levelKeys','Adapter la difficulté','Dans Adapter, essaie un des cinq niveaux. Compare les notes de l’aperçu avec la version de départ avant d’enregistrer dans Simplifiée.',1],
  ['adapt','#autoLevel','Monter de niveau','Pour varier la difficulté à chaque série, active la montée automatique. Elle dépend du nombre de répétitions, sans évaluer ton jeu.'],
  ['display','#paper17','Rendre les notes lisibles','Dans Affichage, choisis le fond de la portée. Ajuste aussi le nombre de lignes, les mesures par ligne et la taille des notes.'],
  ['display','#preview','Anticiper une frappe','Active le contour lumineux, puis règle son avance en millisecondes. Le contour prépare le geste et la lumière pleine donne le moment de jouer.']
 ],
 'Mixage':[
  ['console','#presets17','Choisir ce que tu entends','Original joue le morceau complet. Écoute la batterie seule pour étudier un passage ou retire-la pour jouer toi-même.',1],
  ['console','.channel','Équilibrer une piste','Le curseur vertical règle le volume et le curseur horizontal la position gauche-droite. Pour entendre les pistes séparées, ajuste Musique ou Batterie.'],
  ['console','#consoleBody .channel:last-child','Couper ou isoler','Sur une tranche, M coupe la piste et S l’isole. Tu peux isoler plusieurs pistes. Fermer la console annule ces choix temporaires.'],
  ['console','#more17','Affiner le son','Réglages fins ouvre les contrôles détaillés du panneau Mixage. Baisse la batterie enregistrée si tu veux mieux entendre le guide.']
 ],
 'Éditeur et Studio':[
  ['play','#edit','Corriger la partition','Modifier ouvre l’éditeur. Pour un premier essai, mets le lecteur en pause juste avant la frappe à corriger.',1],
  ['note','#version','Protéger l’original','L’analyse originale reste disponible. Travaille dans Fidèle pour corriger, Simplifiée pour alléger ou Personnelle pour créer ta propre interprétation.'],
  ['note','#matrix','Éditer sur la grille','Repère la ligne de l’instrument et la colonne du temps. Utilise la grille ou clique directement sur la portée pour sélectionner une frappe.'],
  ['note','#addHit','Ajouter une frappe','Place le curseur, choisis l’instrument et ajoute la frappe. Ajuste ensuite la technique, la main ou le pied et l’intensité dans Note.'],
  ['range','#quantize','Corriger un passage','Vérifie les mesures choisies. Quantifier rapproche les frappes de la grille rythmique. Remplacer change un instrument sur cette plage.'],
  ['timing','#signature16','Régler la mesure','Dans Calage, choisis la signature correspondant au morceau. Un changement modifie la façon de regrouper les temps.'],
  ['timing','#anchorBar','Recaler un début de mesure','Si le trait se décale sur plusieurs mesures, associe le numéro d’une mesure à la seconde exacte de son premier temps. Vérifie ensuite les mesures voisines.'],
  ['studio16','#parts16','Parcourir la structure','Dans Entraînement puis Studio, choisis un couplet ou un refrain. Les repères estimés peuvent être corrigés.'],
  ['studio16','#reviewInfo','Vérifier les frappes incertaines','Après une analyse Studio, passe en revue les frappes signalées. Un doute du moteur est une invitation à écouter, pas une erreur certaine.'],
  ['studio16','#listen16','Écouter avant de corriger','Réécoute le passage au ralenti. Valide la frappe si elle est juste ou sélectionne la correction voulue.']
 ],
 'Réglages et raccourcis':[
  ['home','#settings','Personnaliser Orpheus','Réglages regroupe l’apparence, les préférences du lecteur, le moteur local et les sauvegardes. Retrouve cette visite juste au-dessus ou avec F1.',1],
  ['Apparence','#themes','Adapter l’apparence','Choisis un thème, une couleur et la taille des menus. Tu peux aussi réduire les animations.'],
  ['Lecteur','#settingsPane','Préparer les prochains morceaux','Les valeurs par défaut s’appliquent aux morceaux ouverts pour la première fois. Les titres déjà personnalisés gardent leurs réglages.'],
  ['Moteur et GPU','#settingsPane','Gérer le moteur local','Ouvre les réglages avancés pour vérifier le calcul sur carte graphique et les modèles installés.'],
  ['Stockage','#settingsPane','Sauvegarder la bibliothèque','Dans les réglages avancés, utilise Créer une copie avant une migration. Garde aussi le dossier ui/covers pour récupérer les pochettes.'],
  ['Raccourcis','#settingsPane','Retrouver les touches','Reviens dans Réglages puis Raccourcis pour revoir les commandes du lecteur. Pendant la visite, utilise les flèches pour naviguer et Échap pour quitter.']
 ]};
 const all=Object.values(chapters).flat(), short=all.filter(x=>x[4]);
 const group=step=>Object.keys(chapters).find(name=>chapters[name].includes(step));
 const dialog=document.createElement('dialog');
 dialog.id='visit17';dialog.setAttribute('aria-labelledby','visitTitle');
 dialog.innerHTML=`<div id="visitSpot" hidden></div><section id="visitBox">
 <div class="visitHead"><strong id="visitCap"></strong><button id="visitExit" aria-label="Quitter la visite" title="Quitter (Échap)">×</button></div>
 <div aria-live="polite"><h2 id="visitTitle"></h2><p id="visitText"></p></div>
 <div id="visitMenu"></div>
 <div id="visitNav"><progress id="visitBar"></progress><div><button id="visitIndex">Sommaire</button><button id="visitPrev">Retour</button><button id="visitNext">Suivant</button></div></div>
 </section>`;
 document.body.append(dialog);
 const box=$('visitBox'),spot=$('visitSpot'),menu=$('visitMenu'),next=$('visitNext');
 let route=[],index=0,frame,target,offset,busy=false,token=0;
 function title(cap,head,body){
  $('visitCap').textContent=cap;$('visitTitle').textContent=head;$('visitText').textContent=body;
  box.scrollTop=0;
 }
 function close(){
  token++;dialog.close();frame?.remove();frame=target=offset=null;
  db.guide17={seen:true,resume:db.guide17?.resume};persist()
 }
 function welcome(first=false,message=''){
  token++;target=offset=null;busy=false;spot.hidden=true;
  dialog.classList.add('overview');$('visitNav').hidden=true;menu.hidden=false;
  title('ORPHEUS  /  VISITE GUIDÉE',first?'Bienvenue dans Orpheus':'Que veux-tu découvrir ?',message||'Suis la visite sur un morceau de démonstration ou choisis une commande. Tes morceaux et tes réglages restent intacts.');
  const saved=db.guide17?.resume,resume=saved?.short?short:all;
  menu.innerHTML=`<div class="visitActions"><button id="visitStart">${first?'Commencer':'Les essentiels'} · ${short.length} étapes</button><button id="visitSkip">${first?'Passer':'Fermer'}</button></div>
  <input type="search" id="visitSearch" aria-label="Chercher dans la visite" placeholder="Chercher une commande…"><div id="visitList"></div>`;
  $('visitStart').onclick=()=>go(short,0);$('visitSkip').onclick=close;
  if(resume[saved?.index]){
   const b=document.createElement('button');b.textContent='Reprendre · '+resume[saved.index][2];
   b.onclick=()=>go(resume,saved.index);menu.querySelector('.visitActions').after(b)
  }
  const clean=s=>s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'');
  const search=$('visitSearch');
  function filter(){
   const q=clean(search.value.trim()),list=$('visitList');list.replaceChildren();
   for(const [name,steps] of Object.entries(chapters)){
    const matches=steps.filter(s=>clean(name+' '+s.slice(2,4).join(' ')).includes(q));
    if(!matches.length)continue;
    const details=document.createElement('details');details.open=!!q;
    details.innerHTML=`<summary>${name} <small>${matches.length}</small></summary>`;
    for(const step of matches){
     const b=document.createElement('button');b.textContent=step[2];b.onclick=()=>go(all,all.indexOf(step));details.append(b)
    }
    list.append(details)
   }
   if(!list.children.length)list.textContent='Aucun résultat. Essaie « boucle » ou « tempo ».'
  }
  search.oninput=filter;filter();$('visitStart').focus()
 }
 async function waitFor(test,stamp){
  for(let i=0;i<200;i++){
   if(token!==stamp)throw Error('Visite interrompue');
   if(test())return;
   await new Promise(resolve=>setTimeout(resolve,35))
  }
  throw Error('Chargement trop long')
 }
 async function scene(name,selector,stamp){
  if(!frame){
   frame=document.createElement('iframe');frame.id='visitScreen';frame.inert=true;frame.title='Démonstration';
   frame.src='index.html#visite';dialog.prepend(frame)
  }
  await waitFor(()=>frame.contentWindow.ready17,stamp);
  const win=frame.contentWindow,d=win.document,player=d.getElementById('frame');
  d.querySelectorAll('dialog[open]').forEach(x=>x.close());
  let root=d;
  const main=['home','learn','library','options'].includes(name),settings=/^[A-Z]/.test(name);
  d.getElementById('session').hidden=main||settings;
  if(main||settings){
   win.openView(settings?'home':name==='options'?'library':name);
   if(name==='options')win.options17(id);
   if(settings)win.settings17(name)
  }else{
   if(!player.contentWindow.demoView17)await win.openSong(id);
   await waitFor(()=>player.contentWindow.demoView17,stamp);
   player.contentWindow.demoView17(name);root=player.contentDocument
  }
  const node=root.querySelector(selector);
  if(!node)throw Error('Commande absente '+selector);
  for(let el=node.parentElement;el;el=el.parentElement)if(el.tagName==='DETAILS')el.open=true;
  node.scrollIntoView({block:'nearest',inline:'nearest',behavior:'instant'});
  await new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));
  if(stamp!==token)return;
  if(!node.getBoundingClientRect().width)throw Error('Commande masquée '+selector);
  target=node;offset=root===d?null:player
 }
 function position(){
  if(!target||!dialog.open)return;
  const r=target.getBoundingClientRect(),p=offset?.getBoundingClientRect();
  const x=r.left+(p?.left||0),y=r.top+(p?.top||0);
  const W=innerWidth,H=innerHeight,w=box.offsetWidth,h=box.offsetHeight;
  const left=Math.max(4,x-6),top=Math.max(4,y-6),right=Math.min(W-4,x+r.width+6),bottom=Math.min(H-4,y+r.height+6);
  Object.assign(spot.style,{left:left+'px',top:top+'px',width:right-left+'px',height:bottom-top+'px'});
  const clamp=(a,b)=>Math.max(10,Math.min(a,b-10));
  let bx=(left+right-w)/2,by=(top+bottom-h)/2;
  if(bottom+h+24<=H)by=bottom+14;
  else if(top>=h+24)by=top-h-14;
  else if(left>=w+24)bx=left-w-14;
  else if(W-right>=w+24)bx=right+14;
  else {bx=left>W-right?10:W-w-10;by=top>H-bottom?10:H-h-10}
  box.style.left=clamp(bx,W-w)+'px';box.style.top=clamp(by,H-h)+'px'
 }
 async function go(steps,i){
  if(busy||!steps[i])return;
  busy=true;const stamp=++token,step=steps[i];
  target=null;spot.hidden=true;menu.hidden=true;$('visitNav').hidden=false;
  next.disabled=true;title('DÉMONSTRATION','Préparation…','');
  dialog.classList.remove('overview');
  try{
   await scene(step[0],step[1],stamp);
   if(stamp!==token)return;
   route=steps;index=i;
   db.guide17={seen:true,resume:{short:steps===short,index}};
   title(group(step)+'  ·  '+(i+1)+' / '+route.length,step[2],step[3]);
   $('visitBar').max=route.length;$('visitBar').value=i+1;$('visitPrev').disabled=i===0;
   next.textContent=i===route.length-1?'Terminer':'Suivant';next.disabled=false;
   spot.hidden=false;position();next.focus()
  }catch(e){
   if(stamp===token){console.error(e);frame?.remove();frame=null;welcome(false,'Impossible d’ouvrir cette étape. Réessaie ou choisis une autre rubrique.')}
  }finally{if(stamp===token)busy=false}
 }
 function open(first=false){
  if(dialog.open)return;
  if(deck17()?.state()[2])deck17().toggle();
  dialog.showModal();welcome(first)
 }
 $('visitExit').onclick=close;$('visitIndex').onclick=()=>welcome();
 $('visitPrev').onclick=()=>go(route,index-1);
 next.onclick=()=>{if(index===route.length-1){db.guide17.resume=null;close()}else go(route,index+1)};
 dialog.oncancel=e=>{e.preventDefault();close()};
 dialog.onkeydown=e=>{
  e.stopPropagation();
  if(!target||busy)return;
  if(e.key==='ArrowRight')next.click();
  if(e.key==='ArrowLeft')$('visitPrev').click()
 };
 window.addEventListener('resize',()=>requestAnimationFrame(position));
 new ResizeObserver(position).observe(box);
 window.startTour17=()=>{
  $('visitHelp').onclick=$('visitReader').onclick=()=>open();
  document.addEventListener('keydown',e=>{if(e.key==='F1'){e.preventDefault();open()}});
  if(!db.guide17?.seen)open(true)
 }
})();
