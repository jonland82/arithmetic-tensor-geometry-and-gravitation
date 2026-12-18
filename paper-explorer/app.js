const $=s=>document.querySelector(s);
const icons={
 search:'M20 20l-5-5 M17 10.5a6.5 6.5 0 1 1-13 0 6.5 6.5 0 1 1 13 0',
 help:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0 M9 9a3 3 0 1 1 5 2.3c-1 .7-2 1-2 2.7M12 17h.01',
 cube:'M12 2L3 7v10l9 5 9-5V7z M3 7l9 5 9-5M12 12v10',
 grid:'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
 tune:'M3 7h5m4 0h9M3 17h11m4 0h3M12 7a2 2 0 1 1-4 0 2 2 0 1 1 4 0M18 17a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
 expand:'M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5',
 shrink:'M9 4v5H4m16 0h-5V4m0 16v-5h5M4 15h5v5',
 orbit:'M6 17C-6 13 7 4 18 8c9 4 1 11-11 9l3 3m-3-3 3-3M15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
 reset:'M4 10a8.5 8.5 0 1 1 1 7M4 4v6h6',
 minus:'M5 12h14',plus:'M5 12h14M12 5v14',right:'M9 5l7 7-7 7',left:'M15 5l-7 7 7 7',
 mouse:'M6 8a6 6 0 1 1 12 0v8a6 6 0 1 1-12 0zM12 6v4',
 arrow:'M5 19L19 5M6 5h13v13',close:'M6 6l12 12M18 6L6 18',
 link:'M10 13a4 4 0 0 0 6 0l4-4a4 4 0 0 0-6-6l-2 2M14 11a4 4 0 0 0-6 0l-4 4a4 4 0 0 0 6 6l2-2',
 copy:'M9 9h11v12H9z M15 6V3H4v12h2',
 file:'M6 3h8l5 5v13H6zM14 3v6h5M9 13h7m-7 4h5',
};
const icon=name=>'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="'+icons[name]+'"/></svg>';
document.querySelectorAll('i[data-icon]').forEach(el=>el.outerHTML=icon(el.dataset.icon));
const all=[...papers,...literature], get=id=>all.find(n=>n.id===id);
const color=n=>groups[n.group][1], num=n=>'0'+n.id;
// Scores follow manuscript order. Bookmark IDs remain stable when a paper retires.
const sim=(a,b)=>scores[papers.indexOf(a)][papers.indexOf(b)];
const bridge=(a,b)=>bridges[[a.id,b.id].sort().join('')]||'Compare the assumptions, equations, and scope of these two manuscripts.';
const cites=(a,b)=>a.citations.includes(b.id);
const rel=(a,b)=>cites(a,b)?'Cites':cites(b,a)?'Cited by':'';
const button=(id,name,title)=>'<button class="icon" id="'+id+'" title="'+title+'" aria-label="'+title+'">'+icon(name)+'</button>';
const link=(url,title)=>'<a href="'+url+'" target="_blank" rel="noopener">'+title+' '+icon('arrow')+'</a>';
const pdf=p=>'../'+p.file+'.'+(p.format||'pdf');
function linkedPaper(){
  return get(location.hash.slice(1))||get('5');
}
let chosen=linkedPaper(), tab='Overview', matrix=false;
const mobile=matchMedia('(max-width: 820px)');
const modal=$('#modal'), read=$('#reading');
const map=researchMap(all,n=>choose(n),n=>{
  if(n===chosen)return n.title;
  if(n.file&&chosen.file)return n.label+' · '+sim(n,chosen).toFixed(2)+' similarity';
  return n.label+(n.year?' · '+n.year:'');
}, compare);
const mark=n=>'<span class="mark" style="color:'+color(n)+'">'+(n.file?num(n):'◇')+'</span>';
function entry(n,small='',title=n.title){
  return '<button class="entry" data-go="'+n.id+'">'+mark(n)+'<span>'+title+(small?'<small>'+small+'</small>':'')+'</span>'+icon('right')+'</button>';
}
function math(n,i,popup=false){
  const [title,f,body]=n.math[i];
  return '<div class="formula"><div class="line"><strong>'+title+'</strong><button class="icon" data-tex="'+n.id+'-'+i+'" title="Copy LaTeX" aria-label="Copy LaTeX">'+icon('copy')+'</button></div>'+
    '<div class="math">'+equations[n.math[i][3]]+'</div><p>'+body+'</p></div>';
}
function related(n){
  return papers.filter(p=>p!==n).sort((a,b)=>sim(b,n)-sim(a,n)).map(p=>
    '<button class="pair" data-pair="'+n.id+p.id+'">'+mark(p)+'<span>'+p.label+
    '<i><s style="width:'+sim(n,p)*100+'%;background:'+color(p)+'"></s></i></span><b>'+sim(n,p).toFixed(2)+'</b>'+icon('right')+'</button>').join('');
}
function render(){
  const n=chosen;
  if(!n.file)tab='Overview';
  const family=groups[n.group][0];
  const incoming=all.filter(p=>cites(p,n));
  $('aside').style.setProperty('--accent','#a2dbed');
  let html='<div class="line paperline"><span class="micro">'+
    (n.file?'Paper '+num(n)+' <i>/</i> '+family:'Outside literature')+
    '</span><div>'+button('prev','left','Previous work')+button('next','right','Next work')+'</div></div>'+
    '<h2>'+n.title+'</h2><div class="author">'+(n.file?'J. R. Landers <i>·</i> '+n.kind:n.author+(n.year?' · '+n.year:''))+'</div>'+
    '<a class="mobile-source" href="'+(n.file?pdf(n):n.url)+'" target="_blank" rel="noopener">'+(n.file?'Read the PDF':'Open original source')+' ↗</a>';
  if(n.file){
    html+='<div class="tabs">'+['Overview','Equations','Connections'].map(s=>'<button aria-pressed="'+(tab===s)+'" data-tab="'+s+'">'+s+'</button>').join('')+'</div>';
    if(tab==='Overview'){
      html+='<p class="intro">'+n.intro+'</p><h3>Key contributions</h3>'+
       n.findings.map(([a,b],i)=>'<div class="finding"><b>0'+(i+1)+'</b><div><strong>'+a+'</strong><p>'+b+'</p></div></div>').join('')+
       '<div class="line"><h3>Key equation</h3><button class="more" data-tab="Equations">All '+n.math.length+' equations '+icon('right')+'</button></div>'+math(n,0)+
       '<h3>Scope</h3><p>'+n.scope+'</p><div class="tags">'+n.tags.map(t=>'<button data-topic="'+t+'">'+t+'</button>').join('')+'</div>';
    }else if(tab==='Equations'){
      html+=n.math.map((_,i)=>math(n,i)).join('');
    }else{
      html+='<h3>Text similarity</h3><p>Select a pair to compare their findings and equations.</p>'+related(n)+
        '<h3>Selected references</h3>'+n.citations.map(id=>entry(get(id),get(id).file?'Paper '+num(get(id)):get(id).author)).join('');
      if(incoming.length)html+='<h3>Cited by</h3>'+incoming.map(p=>entry(p)).join('');
    }
  }else{
    html+='<h3>Connection to the series</h3><p class="intro">'+n.intro+'</p><h3>Cited by</h3>'+incoming.map(p=>entry(p)).join('');
  }
  read.innerHTML=html;
  read.scrollTop=0;
  $('#actions').innerHTML=link(n.file?pdf(n):n.url,n.file?icon('file')+' Open '+(n.format==='html'?'note':'PDF'):'Open source')+
    (n.source?'<a class="source-link" href="../'+n.source+'" target="_blank" rel="noopener">LaTeX</a>':'')+
    (n.methods?'<a class="source-link" href="../'+n.methods+'" target="_blank" rel="noopener">Methods</a>':'')+
    (n.demo?'<a class="source-link" href="../interface-demo/">Demo ↗</a>':'')+
    (n.data?'<a class="source-link" href="'+n.data+'" target="_blank" rel="noopener">Data ↗</a>':'')+button('share','link','Copy link to this selection');
  const set=n.file?papers:literature;
  const step=delta=>choose(set[(set.indexOf(n)+delta+set.length)%set.length]);
  $('#prev').onclick=()=>step(-1);
  $('#next').onclick=()=>step(1);
  $('#share').onclick=()=>copy(location.href.split('#')[0]+'#'+n.id,'Link copied');
  document.title=n.label+' · paper explorer / geometry & gravitation';
  $('#paper-shortcuts').innerHTML=papers.map(p=>'<button data-go="'+p.id+'" aria-label="Paper '+num(p)+': '+p.label+'" aria-pressed="'+(chosen===p)+'" title="'+p.label+'">'+num(p)+'<span>'+p.short+'</span></button>').join('');
}
function choose(n,save=true){
  if(!n)return;
  if(modal.open)modal.close();
  setWide(false);
  if(n!==chosen)tab='Overview';
  chosen=n;
  if(save&&location.hash!=='#'+n.id)history.pushState(null,'','#'+n.id);
  if(n.file)$('#cat'+n.group).checked=true;
  else $('#refs').checked=true;
  map.auto(false);map.locate(n);render();refresh();
  if(mobile.matches)setReading(true);
}
window.onpopstate=()=>choose(linkedPaper(),false);
window.addEventListener('hashchange',()=>{if(chosen!==linkedPaper())choose(linkedPaper(),false)});
function refresh(){
  const threshold=+$('#threshold').value;
  $('#cut').textContent=threshold.toFixed(2);
  const refs=$('#refs').checked, focus=$('#focusOnly').checked;
  $('#refLabels').disabled=!refs;
  const included=p=>$('#cat'+p.group).checked;
  let show=papers.filter(included);
  if(focus)show=show.filter(n=>n===chosen||rel(chosen,n)||chosen.file&&sim(chosen,n)>=threshold);
  if(refs)show.push(...literature.filter(n=>show.some(p=>cites(p,n))&&(!focus||cites(chosen,n)||n===chosen)));
  if(refs&&!chosen.file&&!show.includes(chosen))show.push(chosen);
  const edges=[];
  for(const a of show){
    for(const b of show){
      if($('#cites').checked&&cites(a,b))edges.push({a,b,cite:true});
      if(a.file&&b.file&&a.id<b.id&&sim(a,b)>=threshold)edges.push({a,b,weight:sim(a,b)});
    }
  }
  $('#empty').hidden=matrix||show.length>0;
  $('#filter span').hidden=threshold===.30&&!focus&&refs&&$('#refLabels').checked&&$('#cites').checked&&papers.every(included);
  $('#legend').innerHTML=groups.map(([name,c],i)=>show.some(n=>n.group===i)?'<span><b style="color:'+c+'">'+(i===3?'◇':'●')+'</b>'+name+'</span>':'').join('');
  $('#key').innerHTML=(edges.some(e=>!e.cite)?'<span>Similarity</span>':'')+(edges.some(e=>e.cite)?'<span class="dashes">Citation</span>':'');
  map.update(chosen,show,edges,$('#refLabels').checked);
  if(matrix)drawMatrix();
}
function filters(open){
  $('#filters').hidden=!open;
  $('#filter').setAttribute('aria-expanded',open);
}
$('#categories').innerHTML=groups.slice(0,3).map(([name,c],i)=>'<label><input type="checkbox" checked id="cat'+i+'" style="accent-color:'+c+'">'+name+'</label>').join('');
$('#filter').onclick=()=>filters($('#filters').hidden);
$('#filters').oninput=refresh;
$('#clear').onclick=$('#restore').onclick=()=>{
  document.querySelectorAll('#filters input[type=checkbox]').forEach(i=>i.checked=i.id!=='focusOnly');
  $('#threshold').value=.30;refresh();
};
document.addEventListener('pointerdown',e=>{if(!e.target.closest('#filters,#filter')) filters(false)});
function view(isMatrix){
  matrix=isMatrix;
  map.auto(false);filters(false);
  $('main').classList.toggle('matrix',matrix);
  $('#scene').hidden=matrix;$('#matrix').hidden=!matrix;
  $('#showMap').setAttribute('aria-pressed',!matrix);
  $('#showMatrix').setAttribute('aria-pressed',matrix);
  refresh();if(!matrix)map.resize();
}
function drawMatrix(){
  $('#matrix').style.setProperty('--count',papers.length);
  $('#matrix').innerHTML='<div><h2>Text similarity</h2><p>Compare any two papers. Lighter cells indicate greater overlap in the prose. Select a pair to compare their ideas.</p>'+
    '<div class="grid"><span></span>'+papers.map(p=>'<button data-go="'+p.id+'" aria-label="'+p.label+'">'+mark(p)+'</button>').join('')+
    papers.map(p=>'<button class="rowname" data-go="'+p.id+'" aria-label="'+p.label+'">'+mark(p)+'<span>'+p.label+'</span></button>'+
    papers.map(q=>p===q?'<div class="self">—</div>':'<button class="'+(sim(p,q)>.35?'bright':'')+'" data-pair="'+p.id+q.id+'" aria-label="Compare '+p.label+' and '+q.label+', similarity '+sim(p,q).toFixed(2)+'" title="'+p.label+' × '+q.label+'" style="--intensity:'+Math.max(.08,Math.min(.95,sim(p,q)*1.8))+'">'+sim(p,q).toFixed(2)+'</button>').join('')).join('')+
    '</div><p>Scores measure shared vocabulary, not proof dependence or correctness. Map filters do not change this matrix.</p><button class="more" id="method">How is this calculated? '+icon('help')+'</button></div>';
  $('#method').onclick=help;
}
$('#showMap').onclick=()=>view(false);$('#showMatrix').onclick=()=>view(true);
function setWide(wide){
  $('main').classList.toggle('wide',wide);
  setReading(false);
  $('#expand').innerHTML=icon(wide?'shrink':'expand');
  $('#expand').title=wide?'Show reading panel':'Expand map';
  $('#expand').setAttribute('aria-label',$('#expand').title);
  $('#expand').setAttribute('aria-pressed',wide);
}
$('#expand').onclick=()=>setWide(!$('main').classList.contains('wide'));
function setReading(on){
  if(on&&mobile.matches){
    $('aside').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'});
  }
}
$('#grip').onclick=()=>{read.focus({preventScroll:true});setReading(true)};
function dialog(title,content){
  modal.innerHTML='<div class="line"><h2 id="modalTitle">'+title+'</h2>'+button('close','close','Close')+'</div>'+content;
  $('#close').onclick=()=>modal.close();
  if(!modal.open)modal.showModal();
  modal.scrollTop=0;
}
modal.onclick=e=>{
  const b=modal.getBoundingClientRect();
  if(e.target===modal&&(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))modal.close();
};
function compare(a,b){
  const source=cites(a,b)?a:cites(b,a)?b:null;
  const shared=a.citations.filter(id=>b.citations.includes(id));
  dialog('Compare papers','<div class="metric"><b>'+sim(a,b).toFixed(2)+'</b> TF-IDF cosine similarity</div><p class="intro">'+bridge(a,b)+'</p>'+
    '<p>'+(source?'Paper '+num(source)+' cites Paper '+num(source===a?b:a)+'.':'No direct citation is included for this pair in the curated graph.')+'</p>'+
    '<div class="comparison">'+[a,b].map(p=>'<section>'+entry(p,'Paper '+num(p),p.label)+'<p>'+p.intro+'</p>'+math(p,0,true)+'</section>').join('')+'</div>'+
    (shared.length?'<h3>Shared references</h3>'+shared.map(id=>entry(get(id))).join(''):''));
}
function search(value=''){
  dialog('Search the collection','<input id="query" type="search" placeholder="Title, author, topic or equation" aria-label="Search"><div id="matches"></div>');
  const q=$('#query');q.value=value;q.focus();
  q.oninput=()=>{
    const words=q.value.trim().toLowerCase().split(/\s+/);
    const found=all.filter(n=>{
      const text=[n.label,n.title,n.intro,n.author,n.year,n.tags,n.math,n.findings,groups[n.group][0],n.file?'J. R. Landers 2026 paper '+num(n):''].flat(3).join(' ').toLowerCase();
      return words.every(w=>text.includes(w));
    });
    $('#matches').innerHTML=[true,false].map(internal=>{
      const batch=found.filter(n=>!!n.file===internal);
      return batch.length?'<h3>'+(internal?'Papers':'Outside literature')+' · '+batch.length+'</h3>'+batch.map(n=>entry(n,n.file?groups[n.group][0]:n.author+(n.year?' · '+n.year:''))).join(''):'';
    }).join('')||'<p>No papers found. Try a shorter phrase.</p>';
  };
  q.onkeydown=e=>{if(e.key==='Enter')$('#matches button')?.click()};q.oninput();
}
function help(){
  dialog('Using the paper explorer','<p>Explore five manuscripts by J. R. Landers and ten selected outside sources from their bibliographies. The summaries and pair explanations are curated from the local manuscripts.</p>'+
  '<h3>Reading the map</h3><p>Numbered spheres are works in this repository; diamonds are selected outside references. Solid lines show text similarity above the threshold. Dashed arrows show citations represented in this explorer. This is a curated subset of the bibliographies. The layout is arranged for readability: distance does not measure similarity or mathematical dependence.</p>'+
  '<h3>Text similarity</h3><p>Scores are cosine similarities of sublinear TF-IDF vectors built from the prose of the five local LaTeX manuscripts. The generator removes LaTeX commands, math, tables, drawings, centered blocks, bibliographies, and common English words. Scores measure shared vocabulary, not semantic embeddings, proof dependence, correctness, or importance. The matrix includes all five papers; filters apply to the map.</p>'+
  '<p>'+link('similarity.py','Inspect the score generator')+' / '+link('scores.json','Inspect scores and method')+'</p>'+
  '<h3>Navigation</h3><p>Drag or swipe to rotate; use the wheel or pinch to zoom. Shift-drag pans. Arrow keys rotate when the canvas has focus. Press / to search, + or - to zoom, 0 to reset, or Escape to close a dialog. Auto-rotation starts only when you enable it. Tab through the map nodes or use the numbered paper buttons below the map. On phones, the reading panel follows the map. Selection links preserve the chosen work.</p>'+
  '<h3>Equations and sources</h3><p>Fourteen selected equations use native MathML; the copy button provides LaTeX. Use the PDF or source for full statements and assumptions. Each manuscript provides its own test context; scores from different model reconstructions should be read with that context.</p>');
}
$('#help').onclick=help;$('#search').onclick=()=>search();
let toastTimer;
async function copy(text,message){
  try{await navigator.clipboard.writeText(text)}
  catch{window.prompt('Copy this text',text);return}
  $('#toast').textContent=message;clearTimeout(toastTimer);
  toastTimer=setTimeout(()=>$('#toast').textContent='',2000);
}
document.addEventListener('click',e=>{
  const el=e.target.closest('button');if(!el)return;
  const {go,tab:t,topic,pair,tex}=el.dataset;
  if(go)choose(get(go));
  if(t){tab=t;render();read.querySelector('.tabs [aria-pressed=true]').focus({preventScroll:true})}
  if(topic)search(topic);
  if(pair)compare(get(pair[0]),get(pair[1]));
  if(tex){const [id,i]=tex.split('-');copy(get(id).math[i][1],'LaTeX copied')}
});
document.addEventListener('keydown',e=>{
  if(modal.open||e.ctrlKey||e.metaKey||e.altKey||e.target.closest('input,textarea,select,[contenteditable=true]'))return;
  if(e.key==='/'){e.preventDefault();search()}
  if(e.key==='?')help();
  if(e.key==='Escape'){filters(false);setReading(false)}
  if(e.key==='0')map.reset();
  if(e.key==='+'||e.key==='=')map.scale(1.2);
  if(e.key==='-')map.scale(1/1.2);
});
render();refresh();
