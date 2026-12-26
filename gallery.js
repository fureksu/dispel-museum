// Gallery: folder tree + thumbnails + scan/translation viewer. Data: assets/gallery.json
// Relies on globals from app.js: lang, $, escapeHTML.
(()=>{
const G={
pl:{title:'Galeria',all:'Cała galeria',search:'Szukaj w galerii…',hasTr:'Z tłumaczeniem',anyTr:'Tłumaczenie: dowolne',items:'obiektów',empty:'Brak obiektów dla tych filtrów.',loadError:'Nie udało się wczytać galerii.',treeLabel:'Kategorie',close:'Zamknij',prev:'Poprzedni',next:'Następny',zoomIn:'Powiększ',zoomOut:'Pomniejsz',modeScan:'Oryginał',modeTr:'Tłumaczenie',modeBoth:'Obok siebie',noTr:'Brak tłumaczenia dla tego skanu.',fallback:'Brak tłumaczenia w tym języku - pokazano:',trLang:'Tłumaczenie',untitled:'Bez tytułu',issue:'nr',pageWord:'strona',source:'Źródło',statusNote:'Galeria materiałów archiwalnych z miejscami ich pierwotnej publikacji i zweryfikowanymi źródłami.',descOrig:'Oryginał',descTr:'Tłumaczenie',expand:'Rozwiń okno na cały ekran',collapse:'Zwiń okno'},
en:{title:'Gallery',all:'Entire gallery',search:'Search the gallery…',hasTr:'Translated into',anyTr:'Translation: any',items:'items',empty:'No items match these filters.',loadError:'Could not load the gallery.',treeLabel:'Categories',close:'Close',prev:'Previous',next:'Next',zoomIn:'Zoom in',zoomOut:'Zoom out',modeScan:'Original',modeTr:'Translation',modeBoth:'Side by side',noTr:'No translation for this scan.',fallback:'No translation in this language - showing:',trLang:'Translation',untitled:'Untitled',issue:'issue',pageWord:'page',source:'Source',statusNote:'A gallery of archival assets, each shown with its original place of publication and a verified source.',descOrig:'Original',descTr:'Translation',expand:'Expand to full screen',collapse:'Collapse window'},
ko:{title:'갤러리',all:'전체 갤러리',search:'갤러리 검색…',hasTr:'번역 언어',anyTr:'번역: 전체',items:'개',empty:'조건에 맞는 항목이 없습니다.',loadError:'갤러리를 불러오지 못했습니다.',treeLabel:'카테고리',close:'닫기',prev:'이전',next:'다음',zoomIn:'확대',zoomOut:'축소',modeScan:'원본',modeTr:'번역',modeBoth:'나란히 보기',noTr:'이 스캔의 번역이 없습니다.',fallback:'이 언어의 번역이 없어 다음을 표시합니다:',trLang:'번역',untitled:'제목 없음',issue:'호',pageWord:'페이지',source:'출처',statusNote:'원래 게시된 곳과 검증된 출처를 함께 보여 주는 아카이브 자료 갤러리입니다.',descOrig:'원문',descTr:'번역',expand:'전체 화면으로 확대',collapse:'창 축소'}
};
const g=k=>(G[lang]||G.en)[k]??G.en[k];
const pick=v=>typeof v==='string'?v:(v&&(v[lang]||v.en||v.pl))||'';
const LANGS=['pl','en','ko'];
let data=null,list=[],idx=-1,zoom=1,mode='both',q='',trFilter='',opener=null,token=0;
const sel={cat:'',group:''};

function init(){
  const p=new URLSearchParams(location.search);
  sel.cat=p.get('cat')||'';sel.group=p.get('group')||'';
  // On phones the gallery opens on Production artwork, unless the link names a folder or an item.
  if(!p.has('cat')&&!p.has('group')&&!p.has('item')&&window.matchMedia('(max-width:750px)').matches)sel.cat='artwork';
  fetch('assets/gallery.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(d=>{
    data=d;
    const item=p.get('item')&&data.items.find(i=>i.id===p.get('item'));
    if(item&&!placedIn(item,sel.cat,sel.group)){sel.cat=item.category;sel.group=item.group||''}
    renderAll();
    if(item){const n=list.indexOf(item);if(n>=0)openViewer(n)}
  }).catch(()=>{$('#ggrid').innerHTML=`<p class="gempty">${escapeHTML(g('loadError'))}</p>`});
}

function syncURL(itemId){
  const u=new URL(location.href);
  for(const [k,v] of [['cat',sel.cat],['group',sel.group],['item',itemId||'']])v?u.searchParams.set(k,v):u.searchParams.delete(k);
  history.replaceState(null,'',u);
}

function labels(){
  document.documentElement.lang=lang;
  document.querySelectorAll('[data-g]').forEach(el=>el.textContent=g(el.dataset.g));
  const gn=$('#gnote');if(gn)gn.title=gn.textContent; // full text on hover if the bar truncates it
  document.querySelectorAll('[data-gph]').forEach(el=>el.placeholder=g(el.dataset.gph));
  document.querySelectorAll('[data-garia]').forEach(el=>el.setAttribute('aria-label',g(el.dataset.garia)));
  const s=$('#gtrlang'),cur=s.value;
  s.innerHTML=`<option value="">${escapeHTML(g('anyTr'))}</option>`+LANGS.map(l=>`<option value="${l}">${escapeHTML(g('hasTr'))}: ${l.toUpperCase()}</option>`).join('');
  s.value=cur;
}

const inGroup=(grp,prefix)=>grp===prefix||(grp||'').startsWith(prefix+'/');
const places=i=>[{category:i.category,group:i.group||''},...(i.alsoIn||[]).map(a=>({category:a.category,group:a.group||''}))];
const placedIn=(i,cat,grp)=>places(i).some(p=>(!cat||p.category===cat)&&(!grp||inGroup(p.group,grp)));
const groupLabel=grp=>(grp||'').split('/').join(' · ');
function filtered(){
  const t=q.trim().toLocaleLowerCase();
  return data.items.filter(i=>placedIn(i,sel.cat,sel.group)&&(!trFilter||(i.translations&&i.translations[trFilter]))&&(!t||haystack(i).includes(t)));
}
function haystack(i){
  const tr=Object.values(i.translations||{}).filter(v=>typeof v==='string'&&!/\.(txt|md|html?|png|jpe?g|webp|gif)$/i.test(v));
  const titles=typeof i.title==='string'?[i.title]:Object.values(i.title||{});
  return [...titles,i.group,i.page,...tr].join(' ').toLocaleLowerCase();
}

function renderTree(){
  const cats=data.categories,total=data.items.length;
  const icon=open=>`<img src="assets/${open?'folder-open':'folder'}-icon.svg" alt="">`;
  let html=`<button type="button" class="gnode${!sel.cat?' on':''}" data-cat="">${icon(!sel.cat)}<span>${escapeHTML(g('all'))}</span><small>${total}</small></button>`;
  // Groups are paths: "Magazine/Issue". Tree: category > magazine > issue.
  for(const c of cats){
    // one entry per placement: an item with "alsoIn" is listed (linked) in several folders
    const items=data.items.flatMap(i=>places(i).filter(p=>p.category===c.id).map(p=>({group:p.group})));
    const open=sel.cat===c.id;
    const mags=[...new Set(items.map(i=>(i.group||'').split('/')[0]).filter(Boolean))];
    if(c.separator)html+='<hr class="gsep">';
    html+=`<details${open?' open':''}><summary class="gnode${open&&!sel.group?' on':''}" data-cat="${escapeHTML(c.id)}">${icon(open)}<span>${escapeHTML(pick(c.name))}</span><small>${items.length}</small></summary>`+
      mags.map(m=>{
        const mi=items.filter(i=>inGroup(i.group,m)),mOpen=open&&!!sel.group&&inGroup(sel.group,m);
        const issues=[...new Set(mi.map(i=>i.group).filter(x=>x.includes('/')))];
        return `<details class="gmag"${mOpen?' open':''}><summary class="gnode gsub${open&&sel.group===m?' on':''}" data-cat="${escapeHTML(c.id)}" data-group="${escapeHTML(m)}">${icon(mOpen)}<span>${escapeHTML(m)}</span><small>${mi.length}</small></summary>`+
          issues.map(gr=>`<button type="button" class="gnode gsub2${open&&sel.group===gr?' on':''}" data-cat="${escapeHTML(c.id)}" data-group="${escapeHTML(gr)}">${icon(open&&sel.group===gr)}<span>${escapeHTML(gr.slice(m.length+1))}</span><small>${mi.filter(i=>i.group===gr).length}</small></button>`).join('')+`</details>`;
      }).join('')+`</details>`;
  }
  $('#gtree').innerHTML=html;
}

function renderGrid(){
  list=filtered();
  const cat=data.categories.find(c=>c.id===sel.cat);
  $('#gcrumbs').textContent=[g('title'),cat&&pick(cat.name),...(sel.group?sel.group.split('/'):[])].filter(Boolean).join(' \\ ');
  $('#gcount').textContent=`${list.length} ${g('items')}`;
  $('#ggrid').innerHTML=descHTML()+(list.length?list.map((i,n)=>{
    const badges=Object.keys(i.translations||{}).map(k=>k.toUpperCase()).join(' ');
    const sub=[groupLabel(i.group),i.page].filter(Boolean).join(' · ');
    return `<button type="button" class="gthumb" data-n="${n}"><span class="gframe"><img loading="lazy" src="${escapeHTML(i.thumb||i.image)}" alt="">${badges?`<em>${badges}</em>`:''}</span><span class="gname">${escapeHTML(pick(i.title)||g('untitled'))}</span>${sub?`<small>${escapeHTML(sub)}</small>`:''}</button>`;
  }).join(''):`<p class="gempty">${escapeHTML(g('empty'))}</p>`);
}

// Folder description, shown at the top of the grid. data.descriptions["cat"] or ["cat:Group/Path"].
// Folder descriptions (disclaimers): data.descriptions["cat"] or ["cat:Group/Path"]. For a folder or an item the
// nearest description wins: the exact folder, then its ancestor folders, then the category.
function descFor(cat,grp){
  const D=data.descriptions;if(!D||!cat)return null;
  const parts=(grp||'').split('/').filter(Boolean);
  for(let n=parts.length;n>0;n--){const d=D[`${cat}:${parts.slice(0,n).join('/')}`];if(d)return d}
  return D[cat]||null;
}
// One text only: the translation in the current language, or the original when it is the same language or there is
// no translation, with a badge saying which one is shown. An editorial description (no "original") has no badge.
function descBox(d,cls){
  if(!d)return '';
  if(!d.original)return `<div class="${cls}"><p>${escapeHTML(pick(d.text))}</p></div>`;
  const oLang=d.originalLang||'pl',tr=lang!==oLang&&d.text&&d.text[lang];
  const text=tr||d.original||pick(d.text),label=tr?`${g('descTr')} (${lang.toUpperCase()})`:`${g('descOrig')} (${oLang.toUpperCase()})`;
  return `<div class="${cls}"><span class="gdesc-tag">${escapeHTML(label)}</span><p>${escapeHTML(text)}</p></div>`;
}
function descHTML(){return sel.cat?descBox(descFor(sel.cat,sel.group),'gdesc'):''}
// Description for an item shown in the viewer: the item's own folder inside the folder being browsed first, then its other folders.
function itemDesc(i){
  const cands=[...places(i).filter(p=>sel.cat&&p.category===sel.cat&&(!sel.group||inGroup(p.group,sel.group))),...places(i)];
  for(const c of cands){const d=descFor(c.category,c.group);if(d)return d}
  return null;
}

function renderAll(){labels();setExpanded($('#gviewer').classList.contains('gv-expanded'));if(!data)return;renderTree();renderGrid();if(!$('#gviewer').hidden)showItem()}

// Tree selection
$('#gtree').addEventListener('click',e=>{
  const el=e.target.closest('[data-cat]');if(!el)return;
  e.preventDefault();
  sel.cat=el.dataset.cat;sel.group=el.dataset.group||'';
  syncURL();renderTree();renderGrid();
});
$('#gsearch').addEventListener('input',e=>{q=e.target.value;renderGrid()});
$('#gtrlang').addEventListener('change',e=>{trFilter=e.target.value;renderGrid()});
$('#ggrid').addEventListener('click',e=>{const b=e.target.closest('.gthumb');if(b){opener=b;openViewer(Number(b.dataset.n))}});

// Viewer
function openViewer(n){idx=n;zoom=1;$('#gviewer').hidden=false;document.body.style.overflow='hidden';showItem();$('#gv-close').focus()}
function setExpanded(on){
  $('#gviewer').classList.toggle('gv-expanded',on);
  const b=$('#gv-expand');b.setAttribute('aria-pressed',String(on));b.setAttribute('aria-label',g(on?'collapse':'expand'));b.title=g(on?'collapse':'expand');
}
function closeViewer(){setExpanded(false);$('#gviewer').hidden=true;document.body.style.overflow='';syncURL();idx=-1;if(opener&&document.contains(opener))opener.focus()}
function setZoom(z){zoom=Math.min(3,Math.max(1,z));document.querySelectorAll('#gv-scan img').forEach(im=>im.style.width=(zoom*fitWidth(im))+'%')}
// Items marked "fit" (small game pictures) start fully visible and at most 4x enlarged; the others fill the width.
function fitWidth(im){
  const p=im.parentNode;if(!list[idx]?.fit||!im.naturalWidth||!p.clientWidth)return 100;
  return Math.min(100,100*im.naturalWidth/im.naturalHeight*p.clientHeight/p.clientWidth,400*im.naturalWidth/p.clientWidth);
}
function metaLine(i){
  const parts=[i.magazine||groupLabel(i.group)];
  if(i.issue)parts.push(`${g('issue')} ${i.issue}`);
  if(i.year&&i.month)parts.push(new Date(i.year,i.month-1,1).toLocaleDateString(lang==='ko'?'ko':lang,{month:'long',year:'numeric'}));
  else if(i.year)parts.push(String(i.year));
  if(i.pageNo)parts.push(`${g('pageWord')} ${i.pageNo}`);
  if(i.sources&&i.sources.length)parts.push(`${g('source')}: ${i.sources.join(', ')}`);
  const s=parts.filter(Boolean).join(' · ');
  return s||[groupLabel(i.group),i.page].filter(Boolean).join(' · ');
}
function setMode(m){mode=m;$('#gv-body').dataset.mode=m;document.querySelectorAll('.gv-modes [data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode===m)))}

function paragraphs(t){return t.split(/\n\s*\n/).map(p=>`<p>${escapeHTML(p.trim()).replace(/\n/g,'<br>')}</p>`).join('')}

async function showItem(){
  const i=list[idx];if(!i)return;
  const title=pick(i.title)||g('untitled');
  $('#gv-title').innerHTML=`<img class="title-favicon" src="assets/gallery-icon.svg" alt=""> &nbsp; ${escapeHTML(title)}`;
  // A page can have several images (e.g. a detail crop): stack them in the scan pane.
  const imgs=i.images&&i.images.length?i.images:[i.image];
  // images scroll in their own box; the folder description (disclaimer) stays fixed under the picture
  $('#gv-scan').innerHTML=`<div class="gv-imgs" tabindex="0">`+imgs.map(s=>`<img${i.pixelated?' class="px"':''} src="${escapeHTML(s)}" alt="${escapeHTML(title)}">`).join('')+`</div>`+descBox(itemDesc(i),'gv-desc');
  setZoom(zoom);setMode(mode);
  if(i.fit)document.querySelectorAll('#gv-scan img').forEach(im=>im.addEventListener('load',()=>setZoom(zoom)));
  $('#gv-pos').textContent=`${idx+1} / ${list.length}`;
  $('#gv-prev').disabled=idx<=0;$('#gv-next').disabled=idx>=list.length-1;
  $('#gv-meta').textContent=metaLine(i)||title;
  syncURL(i.id);
  const tr=i.translations||{},use=[lang,'en','pl','ko'].find(k=>tr[k]),box=$('#gv-text'),my=++token;
  $('#gv-trlang').textContent=use?`${g('trLang')}: ${use.toUpperCase()}`:'';
  if(!use){box.innerHTML=`<p class="gv-note">${escapeHTML(g('noTr'))}</p>`;return}
  const note=use!==lang?`<p class="gv-note">${escapeHTML(g('fallback'))} ${use.toUpperCase()}</p>`:'';
  const v=tr[use];
  if(/\.(png|jpe?g|webp|gif|svg)$/i.test(v)){box.innerHTML=note+`<img src="${escapeHTML(v)}" alt="">`;return}
  if(/\.(txt|md)$/i.test(v)){
    box.innerHTML=note;
    try{const r=await fetch(v);if(!r.ok)throw Error();const t=await r.text();if(my===token)box.innerHTML=note+paragraphs(t)}catch{if(my===token)box.innerHTML=note+`<p class="gv-note">${escapeHTML(g('loadError'))}</p>`}
    return;
  }
  box.innerHTML=note+paragraphs(v);
  box.scrollTop=0;const sc=$('#gv-scan .gv-imgs');if(sc)sc.scrollTop=0;
}

$('#gv-close').addEventListener('click',closeViewer);
$('#gallery-close').addEventListener('click',()=>{location.href='index.html'});
$('#gv-expand').addEventListener('click',()=>setExpanded(!$('#gviewer').classList.contains('gv-expanded')));
$('#gviewer').addEventListener('click',e=>{if(e.target.id==='gviewer')closeViewer()});
$('#gv-prev').addEventListener('click',()=>{if(idx>0){idx--;showItem()}});
$('#gv-next').addEventListener('click',()=>{if(idx<list.length-1){idx++;showItem()}});
$('#gv-zin').addEventListener('click',()=>setZoom(zoom+.5));
$('#gv-zout').addEventListener('click',()=>setZoom(zoom-.5));
document.querySelectorAll('.gv-modes [data-mode]').forEach(b=>b.addEventListener('click',()=>setMode(b.dataset.mode)));
document.addEventListener('keydown',e=>{
  if($('#gviewer').hidden)return;
  if(e.key==='Escape'){e.preventDefault();$('#gviewer').classList.contains('gv-expanded')?setExpanded(false):closeViewer()}
  else if(e.key==='ArrowLeft'&&idx>0){idx--;showItem()}
  else if(e.key==='ArrowRight'&&idx<list.length-1){idx++;showItem()}
});

window.onMuseumRender=renderAll;
labels();setMode(mode);init();
})();
