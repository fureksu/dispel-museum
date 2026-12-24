// Runs in <head>, after the stylesheets, so the page is never painted in the wrong look.
// "archival" (Archiwalny) is a plain website look with its own archive.css; the two Windows looks share style.css.
window.museumSkin=theme=>{
  const root=document.documentElement,plain=theme==='archival';
  root.dataset.theme=theme;
  document.querySelectorAll('link[rel=stylesheet]').forEach(link=>{
    const file=link.getAttribute('href');
    if(file.startsWith('style.css'))link.media=plain?'not all':'all';
    if(file.startsWith('archive.css'))link.media=plain?'all':'not all';
  });
  let dark=false;try{dark=localStorage.getItem('dispel-museum-blog-dark')==='1'}catch{}
  const blog=!!document.querySelector('link[href^="blog.css"]');
  // The Blog scrolls with the page in this look, exactly as it does on its own page (?page=1).
  if(blog)root.classList.toggle('blog-page',plain||new URLSearchParams(location.search).get('page')==='1');
  // Dark mode covers every page here, but only the Blog in the Windows looks.
  root.classList.toggle('blog-dark',dark&&(plain||blog));
};
(()=>{let theme='win98';try{let saved=localStorage.getItem('dispel-museum-theme');if(saved==='classic')saved='archival'; // its name until 2026-12-24
  if(['archival','win98','xp'].includes(saved))theme=saved}catch{}museumSkin(theme)})();
