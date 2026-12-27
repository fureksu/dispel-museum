// Files page: folders + sortable list + description of the selected file. Data: assets/files.json (scripts/build-files.py).
// Relies on globals from app.js: lang, $, escapeHTML. The window uses the Gallery's styles (.gbar, .gbody, .gtree).
(()=>{
const F={
pl:{title:'Pliki',all:'Wszystkie pliki',search:'Szukaj w plikach…',langLabel:'Język',anyLang:'Język: dowolny',name:'Nazwa',file:'Plik',date:'Data',size:'Rozmiar',lang:'Język',from:'Źródło',lost:'zaginiony',tree:'Foldery',close:'Zamknij',get:'Pobierz',contents:'Zawartość',source:'Źródło',original:'Pierwotny adres',have:'Masz ten plik? Napisz na GitHubie',hint:'Wybierz plik, aby zobaczyć opis.',count:' plików',missing:' zaginionych',note:'Stare programy z lat 2000-2002: przed uruchomieniem sprawdź je antywirusem.',empty:'Brak plików dla tych filtrów.',loadError:'Nie udało się wczytać listy plików.'},
en:{title:'Files',all:'All files',search:'Search the files…',langLabel:'Language',anyLang:'Language: any',name:'Name',file:'File',date:'Date',size:'Size',lang:'Language',from:'Source',lost:'lost',tree:'Folders',close:'Close',get:'Download',contents:'Contents',source:'Source',original:'Original address',have:'Do you have this file? Write on GitHub',hint:'Select a file to see its description.',count:' files',missing:' lost',note:'Old programs from 2000-2002: check them with an antivirus before running.',empty:'No files match these filters.',loadError:'Could not load the list of files.'},
ko:{title:'파일',all:'모든 파일',search:'파일 검색…',langLabel:'언어',anyLang:'언어: 전체',name:'이름',file:'파일',date:'날짜',size:'크기',lang:'언어',from:'출처',lost:'분실',tree:'폴더',close:'닫기',get:'다운로드',contents:'내용',source:'출처',original:'원래 주소',have:'이 파일을 가지고 계신가요? GitHub에 알려 주세요',hint:'파일을 선택하면 설명이 표시됩니다.',count:'개',missing:'개 분실',note:'2000-2002년의 오래된 프로그램입니다. 실행 전에 백신으로 검사하세요.',empty:'조건에 맞는 파일이 없습니다.',loadError:'파일 목록을 불러오지 못했습니다.'}
};
const t=k=>(F[lang]||F.en)[k],pick=v=>typeof v==='string'?v:(v&&(v[lang]||v.en))||'',esc=v=>escapeHTML(String(v));
const LANG={pl:'PL',en:'EN',ko:'KO',ru:'RU'},COLS=['name','file','date','size','lang','from'];
const phone=matchMedia('(max-width:750px)'),root=document.documentElement;
let data=null,cat='',chosen='',q='',language='',sort={by:'date',dir:1};
const fileName=f=>f.file||f.path.split('/').pop();
const kb=n=>n>=1048576?(n/1048576).toLocaleString(lang,{maximumFractionDigits:1})+' MB':Math.max(1,Math.round(n/1024))+' KB';
const icon=f=>/\.zip$/i.test(fileName(f))?'zip':/\.(psd|bmp)$/i.test(fileName(f))?'image':'exe';
const day=f=>f.date?new Date(f.date+'T12:00').toLocaleDateString(lang==='en'?'en-GB':lang,{day:'2-digit',month:'2-digit',year:'numeric'}):'-';
const value={name:f=>pick(f.name),file:fileName,date:f=>f.date||f.sort||'',size:f=>f.size||0,lang:f=>f.lang,from:f=>pick(f.from)};
const compare=(a,b)=>{const x=value[sort.by](a),y=value[sort.by](b);return sort.dir*(typeof x==='number'?x-y:x.localeCompare(y,lang,{numeric:true}))};
const link=s=>`<a href="${esc(s.url)}"${/^https?:/.test(s.url)?' target="_blank" rel="noopener"':''}>${esc(pick(s.name))}</a>`;

function shown(){
  const text=q.trim().toLocaleLowerCase();
  return data.files.filter(f=>(!cat||f.cat===cat)&&(!language||f.lang===language)&&(!text||[...(typeof f.name==='string'?[f.name]:Object.values(f.name)),fileName(f),pick(f.desc),pick(f.from),...(f.contents||[])].join(' ').toLocaleLowerCase().includes(text)));
}
function syncURL(){
  const u=new URL(location.href);
  for(const [k,v] of [['folder',cat],['file',chosen]])v?u.searchParams.set(k,v):u.searchParams.delete(k);
  history.replaceState(null,'',u);
}
function renderTree(){
  const node=(id,name,count)=>`<button type="button" class="gnode${cat===id?' on':''}" data-cat="${esc(id)}"${cat===id?' aria-current="true"':''}><img src="assets/${cat===id?'folder-open':'folder'}-icon.svg" alt=""><span>${esc(name)}</span><small>${count}</small></button>`;
  $('#gtree').innerHTML=node('',t('all'),data.files.length)+data.categories.map(c=>node(c.id,pick(c.name),data.files.filter(f=>f.cat===c.id).length)).join('');
}
function details(){
  const box=document.createElement('section'),f=data.files.find(f=>f.id===chosen);box.className='fdet';box.setAttribute('aria-live','polite');
  if(!f){box.innerHTML=`<p class="fdet-hint">${esc(t('hint'))}</p>`;return box}
  const rows=[];
  if(f.contents||f.contents_note)rows.push([t('contents'),esc(f.contents?f.contents.join(', '):pick(f.contents_note))]);
  if(f.original)rows.push([t('original'),esc(f.original)]);
  if(f.source)rows.push([t('source'),link(f.source)+(f.more?' · '+link(f.more):'')]);
  if(f.sha256)rows.push(['SHA-256',`<code>${f.sha256}</code>`]);
  const issue='https://github.com/fureksu/dispel-museum/issues/new?title='+encodeURIComponent(fileName(f));
  box.innerHTML=`<div class="fdet-text"><h2>${esc(pick(f.name))}</h2><p>${esc(pick(f.desc))}${f.link?' '+link(f.link):''}</p>${f.notes?`<ul>${pick(f.notes).map(n=>`<li>${esc(n)}</li>`).join('')}</ul>`:''}${f.examples?`<div class="fdet-ex">${f.examples.map(x=>`<figure><a href="${esc(x.image)}" target="_blank" rel="noopener"><img src="${esc(x.image)}" alt=""></a><figcaption>${esc(pick(x.text))}</figcaption></figure>`).join('')}</div>`:''}<dl>${rows.map(([k,v])=>`<dt>${esc(k)}</dt><dd>${v}</dd>`).join('')}</dl></div>`+
    `<div class="fdet-side">${f.missing?`<a class="fget fget-have" href="${issue}" target="_blank" rel="noopener">${esc(t('have'))}</a>`:`<a class="fget" href="${esc(f.path)}" download="${esc(fileName(f))}">${esc(t('get'))} · ${kb(f.size)}</a>`}${f.preview?`<img src="${esc(f.preview)}" alt="">`:''}</div>`;
  return box;
}
// In the Windows looks the description has its own pane at the bottom; on phones and in the Archiwalny look it opens under the selected row.
function placeDetails(){
  document.querySelectorAll('.fdet').forEach(e=>(e.closest('.fdet-row')||e).remove());
  const inline=phone.matches||root.dataset.theme==='archival',row=chosen&&document.querySelector(`#flist tr[data-id="${chosen}"]`);
  if(!inline){$('.gbody').append(details());if(row)row.scrollIntoView({block:'nearest'});return}
  if(!row)return;
  const tr=document.createElement('tr'),td=document.createElement('td');tr.className='fdet-row';td.colSpan=COLS.length;td.append(details());tr.append(td);row.after(tr);
}
function renderList(){
  const list=shown(),groups=data.categories.map(c=>[c,list.filter(f=>f.cat===c.id).sort(compare)]).filter(([,l])=>l.length);
  $('#flist').innerHTML=!list.length?`<p class="gempty">${esc(t('empty'))}</p>`:
    `<table><thead><tr>${COLS.map(c=>`<th scope="col" class="c-${c}" aria-sort="${sort.by===c?(sort.dir>0?'ascending':'descending'):'none'}"><button type="button" data-sort="${c}">${esc(t(c))}${sort.by===c?`<i aria-hidden="true">${sort.dir>0?'▲':'▼'}</i>`:''}</button></th>`).join('')}</tr></thead>`+
    groups.map(([c,l])=>`<tbody><tr class="fgroup"><th scope="colgroup" colspan="${COLS.length}">${esc(pick(c.name))}</th></tr>`+l.map(f=>
      `<tr data-id="${f.id}" class="${f.missing?'lost':''}${f.id===chosen?' on':''}"><td class="c-name"><button type="button" aria-pressed="${f.id===chosen}"><img src="assets/file-${icon(f)}-icon.svg" alt="">${esc(pick(f.name))}</button></td><td class="c-file">${esc(fileName(f))}</td><td class="c-date">${day(f)}</td><td class="c-size">${f.missing?esc(t('lost')):kb(f.size)}</td><td class="c-lang">${LANG[f.lang]||'-'}</td><td class="c-from">${esc(pick(f.from))}</td></tr>`).join('')+'</tbody>').join('')+'</table>';
  const lost=list.filter(f=>f.missing).length;
  $('#gcount').textContent=`${list.length}${t('count')}`+(lost?`, ${lost}${t('missing')}`:'');
  $('#gcrumbs').textContent=t('title')+(cat?' \\ '+pick(data.categories.find(c=>c.id===cat).name):'');
  placeDetails();
}
function labels(){
  document.querySelectorAll('[data-f]').forEach(e=>e.textContent=t(e.dataset.f));
  document.querySelectorAll('[data-fph]').forEach(e=>e.placeholder=t(e.dataset.fph));
  document.querySelectorAll('[data-faria]').forEach(e=>e.setAttribute('aria-label',t(e.dataset.faria)));
  $('#flang').innerHTML=`<option value="">${esc(t('anyLang'))}</option>`+Object.entries(LANG).map(([k,v])=>`<option value="${k}">${esc(t('langLabel'))}: ${v}</option>`).join('');$('#flang').value=language;
}
function renderAll(){labels();if(data){renderTree();renderList()}}
function choose(id){
  chosen=id;syncURL();
  document.querySelectorAll('#flist tr[data-id]').forEach(r=>{const on=r.dataset.id===id;r.classList.toggle('on',on);r.querySelector('button').setAttribute('aria-pressed',String(on))});
  placeDetails();
}

$('#gtree').addEventListener('click',e=>{const b=e.target.closest('[data-cat]');if(!b)return;cat=b.dataset.cat;if(cat&&chosen&&data.files.find(f=>f.id===chosen).cat!==cat)chosen='';syncURL();renderTree();renderList();$('#gtree .on').focus()});
$('#flist').addEventListener('click',e=>{
  const head=e.target.closest('[data-sort]');
  if(head){const by=head.dataset.sort;sort={by,dir:sort.by===by?-sort.dir:1};renderList();$(`#flist [data-sort=${by}]`).focus();return}
  const row=e.target.closest('tr[data-id]');if(!row)return;
  choose(chosen===row.dataset.id&&document.querySelector('.fdet-row')&&e.detail<2?'':row.dataset.id);
});
$('#flist').addEventListener('dblclick',e=>{const row=e.target.closest('tr[data-id]');if(!row)return;choose(row.dataset.id);const get=$('.fdet a[download]');if(get)get.click()});
$('#gsearch').addEventListener('input',e=>{q=e.target.value;renderList()});
$('#flang').addEventListener('change',e=>{language=e.target.value;renderList()});
$('#gallery-close').addEventListener('click',()=>{location.href='index.html'});
phone.addEventListener('change',()=>data&&placeDetails());
new MutationObserver(()=>data&&placeDetails()).observe(root,{attributes:true,attributeFilter:['data-theme']});
window.onMuseumRender=renderAll;

fetch('assets/files.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(d=>{
  data=d;const p=new URLSearchParams(location.search),file=d.files.find(f=>f.id===p.get('file'));
  cat=d.categories.some(c=>c.id===p.get('folder'))?p.get('folder'):'';if(file){chosen=file.id;if(cat)cat=file.cat}
  renderAll();if(file)$(`#flist tr[data-id="${file.id}"]`).scrollIntoView({block:'center'});
}).catch(()=>{$('#flist').innerHTML=`<p class="gempty">${esc(t('loadError'))}</p>`});
labels();
})();
