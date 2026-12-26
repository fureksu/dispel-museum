// Top bar and page headings of the "Archiwalny" look (archive.css); style.css hides them in the Windows looks.
// Runs before app.js, which then translates them and wires the language and look buttons.
(()=>{
  const page=location.pathname.split('/').pop()||'index.html';
  const links=[['index.html','museum','Muzeum'],['blog.html','','Blog'],['news.html','shortcutNews','Aktualności'],['gallery.html','shortcutGallery','Galeria'],['fixes.html','shortcutFixes','Poprawki gry'],['files.html','shortcutDownloads','Pliki']];
  const here=page==='viewer.html'?'index.html':page;
  const icon=d=>`<svg viewBox="0 0 16 16" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
  const bar=document.createElement('header');bar.className='site-bar';
  bar.innerHTML=`<div class="site-in"><a class="site-brand" href="index.html"><img src="assets/dispel-icon.svg" alt="">Dispel Museum</a>
<div class="site-fold" id="site-fold"><nav data-aria="siteNav" aria-label="Strony">${links.map(([file,key,name])=>`<a href="${file}"${key?` data-t="${key}"`:''}${file===here?' aria-current="page"':''}>${name}</a>`).join('')}</nav>
<div class="site-lang"><button type="button" data-lang="pl" aria-label="Polski">PL</button><button type="button" data-lang="en" aria-label="English">EN</button><button type="button" data-lang="ko" aria-label="한국어">KO</button></div></div>
<button type="button" class="site-btn" id="site-dark" data-aria="darkMode" aria-label="Tryb ciemny">${icon('<path class="moon" d="M13.6 9.8A6 6 0 0 1 6.2 2.4a6 6 0 1 0 7.4 7.4Z"/><path class="sun" d="M8 5.2a2.8 2.8 0 1 0 0 5.6 2.8 2.8 0 0 0 0-5.6ZM8 1.2v1.2M8 13.6v1.2M1.2 8h1.2M13.6 8h1.2M3.2 3.2l.8.8M12 12l.8.8M12.8 3.2l-.8.8M4 12l-.8.8"/>')}</button>
<div class="site-look"><button type="button" class="site-btn" id="site-gear" data-aria="appearance" aria-label="Wygląd" aria-expanded="false" aria-controls="site-looks">${icon('<circle cx="8" cy="8" r="2.2"/><path d="M8 1.6v2M8 12.4v2M1.6 8h2M12.4 8h2M3.5 3.5l1.4 1.4M11.1 11.1l1.4 1.4M12.5 3.5l-1.4 1.4M4.9 11.1l-1.4 1.4"/><circle cx="8" cy="8" r="4.6"/>')}</button><div class="site-looks" id="site-looks" role="group" data-aria="appearance" hidden><button type="button" data-theme="archival" data-t="themeArchival">Archiwalny</button><button type="button" data-theme="win98">Win-98</button><button type="button" data-theme="xp">Win-XP</button></div></div>
<button type="button" class="site-btn site-more" data-aria="menu" aria-label="Menu" aria-expanded="false" aria-controls="site-fold">${icon('<path d="M2 4h12M2 8h12M2 12h12"/>')}</button></div>`;
  document.querySelector('.skip').after(bar);
  const titles={'news.html':'shortcutNews','gallery.html':'shortcutGallery','fixes.html':'shortcutFixes','files.html':'shortcutDownloads'};
  if(titles[page]){const h=document.createElement('h1');h.className='page-title';h.dataset.t=titles[page];document.querySelector('.news-col,.gallery-col').prepend(h)}

  const gear=bar.querySelector('#site-gear'),looks=bar.querySelector('#site-looks'),more=bar.querySelector('.site-more'),dark=bar.querySelector('#site-dark'),root=document.documentElement;
  const setLooks=on=>{looks.hidden=!on;gear.setAttribute('aria-expanded',String(on))};
  const setMore=on=>{bar.classList.toggle('open',on);more.setAttribute('aria-expanded',String(on))};
  gear.addEventListener('click',()=>{setMore(false);setLooks(looks.hidden)});
  more.addEventListener('click',()=>{setLooks(false);setMore(!bar.classList.contains('open'))});
  looks.addEventListener('click',()=>setLooks(false));
  document.addEventListener('pointerdown',e=>{if(!bar.contains(e.target)){setLooks(false);setMore(false)}else if(!e.target.closest('.site-look'))setLooks(false)});
  document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(!looks.hidden){setLooks(false);gear.focus()}else if(bar.classList.contains('open')){setMore(false);more.focus()}});
  const shown=()=>dark.setAttribute('aria-pressed',String(root.classList.contains('blog-dark')));
  dark.addEventListener('click',()=>{
    const own=document.getElementById('blog-dark'); // the Blog's button also switches its maps
    if(own)own.click();
    else{const on=root.classList.toggle('blog-dark');try{localStorage.setItem('dispel-museum-blog-dark',on?'1':'0')}catch{}}
  });
  new MutationObserver(shown).observe(root,{attributes:true,attributeFilter:['class']});shown();
})();
