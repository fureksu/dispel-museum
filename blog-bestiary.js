// Bestiariusz: point at a row (or tap it) to see the monster walk, click the monster to see it die and again to bring it back, drag the right edge of the picture column to widen it, and drag a monster sideways (or use the arrow keys) to turn it.
// The game has five views, 0 back to 4 front; views 5-7 are 3-1 mirrored. Files: scripts/import-monster-animations.py.
(() => {
  const STEP = 25, FRAME_MS = 100, NAMES = ['tyłem', 'tyłem, w prawo', 'w prawo', 'przodem, w prawo', 'przodem', 'przodem, w lewo', 'w lewo', 'tyłem, w lewo'];
  const file = view => view > 4 ? 8 - view : view;

  // The switch above the table. Without a choice of the visitor's own it follows the system setting; remote desktops report
  // reduced motion by themselves. The frames are stepped through here because browsers freeze animated pictures then.
  const KEY = 'dispel-museum-monster-motion', button = document.getElementById('beast-motion'), monsters = [];
  let moving = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  try { const saved = localStorage.getItem(KEY); if (saved) moving = saved === 'on'; } catch {}
  button.setAttribute('aria-checked', moving);
  button.addEventListener('click', () => {
    moving = !moving;
    button.setAttribute('aria-checked', moving);
    try { localStorage.setItem(KEY, moving ? 'on' : 'off'); } catch {}
    monsters.forEach(update => update());
  });
  const playing = new Set();   // one clock for every monster in sight
  let clock;
  const play = (step, on) => {
    if (on) playing.add(step); else playing.delete(step);
    if (playing.size && !clock) clock = setInterval(() => { const t = Math.floor(performance.now() / FRAME_MS); playing.forEach(f => f(t)); }, FRAME_MS);
    if (!playing.size) clock = clearInterval(clock);
  };

  document.querySelectorAll('.turn').forEach(box => {
    const img = box.querySelector('img'), row = box.closest('tr'), cell = box.closest('td');
    const base = img.getAttribute('src').replace(/-\d\.png$/, ''), frames = JSON.parse(box.dataset.frames);
    let view = +box.dataset.side, loaded, from = null, pointed = false, seen = false, dying = false, started, dragged = false, layer, across = 0, count = 1;
    const strips = {};

    // The moving picture lies over the hidden still one, on the same spot, but never leaves the cell.
    // Dying is played once and stops on its last frame, until the next click.
    const step = t => {
      let at = t % count;
      if (dying && started) at = Math.min(count - 1, Math.floor((performance.now() - started) / FRAME_MS));
      layer.style.backgroundPositionX = -across * at + 'px';
    };
    const now = () => dying ? 'die' : pointed ? 'walk' : 'stand';
    const update = () => {
      const kind = now(), on = () => moving && (dying || pointed || seen);
      if (!on()) { dying = false; play(step, false); box.classList.remove('moving', 'walking'); return; }
      const want = view, n = file(view), name = kind[0] + n;
      if (!strips[name]) { strips[name] = new Image(); strips[name].src = `${base}-${name}.webp`; }
      strips[name].decode().catch(() => {}).then(() => {
        if (!on() || want !== view || kind !== now() || !strips[name].naturalWidth) return;
        if (!layer) { layer = document.createElement('span'); layer.className = 'moves'; box.append(layer); }
        const [w, h, x, y, all] = frames[kind][n], wide = img.getAttribute('width');
        const scale = Math.min(img.offsetWidth / wide, cell.clientHeight / h, cell.clientWidth / w);
        across = Math.round(w * scale);   // whole pixels, so that no neighbouring frame shows
        count = all;
        const left = img.offsetLeft + (view > 4 ? wide - x - w : x) * scale, top = img.offsetTop + y * scale;
        const within = (at, room) => Math.max(0, Math.min(room, at));
        layer.style.cssText = `width:${across}px;height:${h * scale}px;left:${within(left, cell.clientWidth - across)}px;top:${within(top, cell.clientHeight - h * scale)}px;background:url("${strips[name].src}") 0 0/${across * count}px 100%`;
        layer.classList.toggle('mirror', view > 4);
        if (dying) started ??= performance.now();
        step(Math.floor(performance.now() / FRAME_MS));
        box.classList.add('moving');
        box.classList.toggle('walking', kind === 'walk');
        play(step, true);
      });
    };
    monsters.push(update);
    new IntersectionObserver(all => { seen = all[all.length - 1].isIntersecting; update(); }, { rootMargin: '150px' }).observe(row);
    new ResizeObserver(() => { if (layer) update(); }).observe(cell);

    const die = () => { if (moving && frames.die?.length) { dying = !dying; started = undefined; update(); } };
    const point = on => { if (on !== pointed) { pointed = on; update(); } };
    row.addEventListener('pointerenter', e => { if (e.pointerType !== 'touch') point(true); });
    row.addEventListener('pointerleave', e => { if (e.pointerType !== 'touch' && !box.matches(':focus-visible')) point(false); });
    box.addEventListener('focus', () => { if (box.matches(':focus-visible')) point(true); });
    box.addEventListener('blur', () => { if (!row.matches(':hover')) point(false); });
    // touch: a tap starts and stops the walk; only one monster walks at a time
    let touch = false;
    row.addEventListener('pointerdown', e => { touch = e.pointerType === 'touch'; });
    row.addEventListener('click', e => { if (touch && !e.target.closest('a, .turn')) point(!pointed); });
    document.addEventListener('pointerdown', e => { if (e.pointerType === 'touch' && !row.contains(e.target)) point(false); });

    const load = () => loaded ??= [0, 1, 2, 3, 4].map(n => {
      const i = new Image(); i.src = `${base}-${n}.png`; return i;
    });
    const describe = () => {
      box.setAttribute('aria-valuenow', view);
      box.setAttribute('aria-valuetext', NAMES[view]);
    };
    const turn = by => {
      load();
      view = (view + by % 8 + 8) % 8;
      const want = view, n = file(view);
      describe();
      // keep the old view until the new one is ready, so the picture never blinks
      loaded[n].decode().catch(() => {}).then(() => {
        if (want !== view) return;
        if (!img.getAttribute('src').endsWith(`-${n}.png`)) img.src = `${base}-${n}.png`;
        img.classList.toggle('mirror', view > 4);
        update();
      });
    };

    box.tabIndex = 0;
    box.setAttribute('role', 'slider');
    box.setAttribute('aria-label', `Obróć: ${box.dataset.name}`);
    box.setAttribute('aria-valuemin', 0);
    box.setAttribute('aria-valuemax', 7);
    describe();

    box.addEventListener('pointerdown', e => {
      if (e.button) return;
      load(); from = e.clientX; dragged = false;
      box.setPointerCapture(e.pointerId);
    });
    box.addEventListener('pointermove', e => {
      if (from === null) return;
      const steps = Math.trunc((e.clientX - from) / STEP);
      if (Math.abs(e.clientX - from) > 4) dragged = true;
      if (steps) { from += steps * STEP; turn(-steps); }   // the near side follows the pointer
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => box.addEventListener(t, () => { from = null; }));
    box.addEventListener('click', () => { if (!dragged) die(); });
    box.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); die(); return; }
      const by = { ArrowRight: -1, ArrowLeft: 1 }[e.key];
      if (by && !e.ctrlKey && !e.altKey && !e.metaKey) { e.preventDefault(); turn(by); }
    });
  });

  const table = document.querySelector('.arm.beasts');
  if (!table) return;
  const MIN = 60, NARROW = 112, WIDE = 191;   // at WIDE every picture is at its real size
  const grip = document.createElement('div'), look = table.querySelector('.look');
  let width = NARROW, start = null;
  const set = w => {
    width = Math.round(Math.min(WIDE, Math.max(MIN, w)));
    table.style.setProperty('--look', width + 'px');
    grip.setAttribute('aria-valuenow', width);
    place();
  };
  const place = () => {
    grip.style.left = look.offsetLeft + look.offsetWidth + 'px';
    grip.style.height = table.offsetHeight + 'px';
  };
  grip.className = 'look-grip';
  grip.tabIndex = 0;
  grip.title = 'Przeciągnij, aby zmienić szerokość kolumny';
  for (const [k, v] of Object.entries({ role: 'separator', 'aria-orientation': 'vertical', 'aria-label': 'Szerokość kolumny Wygląd', 'aria-valuemin': MIN, 'aria-valuemax': WIDE })) grip.setAttribute(k, v);
  table.after(grip);
  set(NARROW);
  new ResizeObserver(place).observe(table);
  grip.addEventListener('pointerdown', e => {
    if (e.button) return;
    e.preventDefault(); grip.focus({ focusVisible: false });
    start = { x: e.clientX, width }; grip.classList.add('on'); grip.setPointerCapture(e.pointerId);
  });
  grip.addEventListener('pointermove', e => { if (start) set(start.width + e.clientX - start.x); });
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => grip.addEventListener(t, () => { start = null; grip.classList.remove('on'); }));
  grip.addEventListener('dblclick', () => set(width < WIDE ? WIDE : NARROW));
  grip.addEventListener('keydown', e => {
    const by = { ArrowRight: 10, ArrowLeft: -10 }[e.key];
    if (by) { e.preventDefault(); set(width + by); }
  });
})();
