// Maximize and resize the main window of the page in the Windows looks (Win-98, Win-XP), as in Windows.
// Button or double-click on the title bar: maximize / restore. Edges and corners: drag. Grip: also arrow keys;
// double-click on the grip or an edge, or Home on the grip, brings back the default size.
(()=>{
  const win=document.querySelector('.main-window'),btn=win&&win.querySelector('.win-max-btn');if(!btn)return;
  const store=window.museumWindow,root=document.documentElement,MIN_W=420,MIN_H=300,TASKBAR=39;
  const words={
    pl:{max:'Maksymalizuj',restore:'Przywróć',size:'Zmień rozmiar okna: przeciągnij lub użyj strzałek. Dwuklik przywraca domyślny rozmiar.'},
    en:{max:'Maximize',restore:'Restore',size:'Resize the window: drag or use the arrow keys. Double-click brings back the default size.'},
    ko:{max:'최대화',restore:'이전 크기로 복원',size:'창 크기 조절: 끌거나 화살표 키를 사용하세요. 두 번 클릭하면 기본 크기로 돌아갑니다.'}
  };
  let state=store.read();
  const label=()=>{const w=words[root.lang]||words.pl,t=state.max?w.restore:w.max;
    btn.title=t;btn.setAttribute('aria-label',t);grip.title=w.size;grip.setAttribute('aria-label',w.size)};
  const save=()=>{try{Object.keys(state).length?localStorage.setItem(store.key,JSON.stringify(state)):localStorage.removeItem(store.key)}catch{}};
  const set=(next,keep=true)=>{state=next;store.apply(state);label();if(keep)save()};
  const toggle=()=>{const next={...state};if(next.max)delete next.max;else next.max=true;set(next)};
  const reset=()=>set({});

  btn.addEventListener('click',toggle);
  win.querySelector('.window-title').addEventListener('dblclick',e=>{if(!e.target.closest('button,a'))toggle()});

  // New edges for a move of dx, dy from the starting rectangle; the window stays on the desktop, above the taskbar.
  const resized=(r,edge,dx,dy)=>{
    const W=root.clientWidth,H=innerHeight-TASKBAR,clamp=(v,a,b)=>Math.round(Math.max(a,Math.min(b,v)));
    let {left,top,right,bottom}=r;
    left=Math.max(0,left);top=Math.max(0,top);right=Math.min(W,right);bottom=Math.min(H,bottom);
    if(edge.includes('w'))left=clamp(left+dx,0,right-MIN_W);
    if(edge.includes('e'))right=clamp(right+dx,left+MIN_W,W);
    if(edge.includes('n'))top=clamp(top+dy,0,bottom-MIN_H);
    if(edge.includes('s'))bottom=clamp(bottom+dy,top+MIN_H,H);
    return {x:Math.round(left),y:Math.round(top),w:Math.round(right-left),h:Math.round(bottom-top)};
  };
  const handle=(el,edge)=>{
    let start=null;
    el.addEventListener('pointerdown',e=>{if(e.button)return;e.preventDefault();start={x:e.clientX,y:e.clientY,r:win.getBoundingClientRect()};el.setPointerCapture(e.pointerId);root.classList.add('win-dragging')});
    el.addEventListener('pointermove',e=>{if(!start)return;const dx=e.clientX-start.x,dy=e.clientY-start.y;if(!start.moved&&Math.hypot(dx,dy)<3)return;start.moved=true;set(resized(start.r,edge,dx,dy),false)});
    const end=()=>{if(!start)return;if(start.moved)save();start=null;root.classList.remove('win-dragging')};
    el.addEventListener('pointerup',end);el.addEventListener('pointercancel',end);
    el.addEventListener('dblclick',reset);
    win.append(el);
  };
  for(const edge of ['n','s','w','e','nw','ne','sw']){const el=document.createElement('div');el.className='win-edge';el.dataset.edge=edge;handle(el,edge)}
  const grip=document.createElement('button');grip.type='button';grip.className='win-grip';handle(grip,'se');
  grip.addEventListener('keydown',e=>{
    if(e.key==='Home'){e.preventDefault();reset();return}
    const step={ArrowLeft:[-30,0],ArrowRight:[30,0],ArrowUp:[0,-30],ArrowDown:[0,30]}[e.key];if(!step)return;
    e.preventDefault();set(resized(win.getBoundingClientRect(),'se',...step));
  });
  new MutationObserver(label).observe(root,{attributes:true,attributeFilter:['lang']});
  try{localStorage.removeItem('dispel-museum-gallery-height')}catch{} // the gallery's own height, used until 2026-12-26
  label();
})();
