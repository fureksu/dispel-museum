// Search over the whole Blog: maps with their legends, every table row and every command. Built from the page itself on first use.
(() => {
  const box = document.querySelector('.blog-search'), input = box.querySelector('input'), panel = box.querySelector('.search-results');
  const SHOWN = 6;
  // Links must land below the menu, whether it takes one row or two.
  const menu = box.closest('.blog-sections');
  new ResizeObserver(() => document.documentElement.style.setProperty('--menu', menu.offsetHeight + 'px')).observe(menu);
  let index, found, openGroups = new Set();

  // Case and Polish letters do not matter. One character in, one out, so positions still fit the original text.
  const fold = s => [...s].map(c => c === 'ł' || c === 'Ł' ? 'l' : /[가-힣]/.test(c) ? c : c.normalize('NFD')[0].toLowerCase()).join('');
  const clean = s => s.replace(/\s+/g, ' ').trim();
  // Words of an element without its drawings; parts on separate lines must not run together.
  // A text written in three languages counts once, in the language of the page, or in the other two when asked for.
  const wordsOf = (el, flip = false) => {
    const own = `.name-${document.documentElement.lang}`, hidden = flip ? own : ['.name-pl', '.name-en', '.name-ko'].filter(x => x !== own).join(', ');
    const parts = [], walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) if (!walk.currentNode.parentElement.closest(`svg, .sprite, ${hidden}`)) parts.push(walk.currentNode.data);
    return clean(parts.join(' ')).replace(/ ([,.;:)])/g, '$1').replace(/\( /g, '(');
  };
  const make = (tag, cls, text) => { const x = document.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; };

  const WORDS = {pl: ['Szukaj w blogu', 'Wyniki', 'Brak wyników', 'Pokaż wszystkie'], en: ['Search the Blog', 'Results', 'No results', 'Show all'], ko: ['블로그 검색', '결과', '결과 없음', '모두 보기']};
  const say = n => (WORDS[document.documentElement.lang] ?? WORDS.pl)[n];
  const label = () => { input.placeholder = say(0); input.setAttribute('aria-label', say(0)); };
  label();
  new MutationObserver(() => { index = undefined; openGroups.clear(); label(); if (!panel.hidden) show(); }).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});

  function build() {
    index = [];
    const add = (section, target, name, pieces, extra = '', both) => {
      pieces = pieces.map(clean).filter(p => /[\p{L}\d]/u.test(p));
      index.push({section, target, name: clean(name), pieces, title: fold(clean(name + ' ' + extra)), all: fold(clean([name, extra, ...pieces, both?.querySelector('.name-en') ? wordsOf(both, true) : ''].join(' ')))});
    };
    document.querySelectorAll('.blog-text .post').forEach(post => {
      const heading = wordsOf(post.querySelector('h2'));
      if (post.querySelector('.map-box')) return add(wordsOf(document.querySelector('.map-toc h2')), post, heading, [...post.querySelectorAll('.map-legend li')].map(li => wordsOf(li)), wordsOf(post.querySelector('h2'), true), post);
      post.querySelectorAll('tbody tr').forEach(row => {
        const head = row.querySelector('th[scope=row]');
        if (!head) return;
        const cells = [...row.querySelectorAll('td:not(.pic):not(.n):not(.files)')].flatMap(td => td.querySelector('li') ? [...td.querySelectorAll('li')] : [td]);
        const files = head.querySelector('.sprite');
        add(heading, row, wordsOf(head), [...cells.map(c => wordsOf(c)), ...files ? [files.innerText] : []], wordsOf(head, true), row);
      });
      post.querySelectorAll('.cmd-list li').forEach(li => {
        const code = li.querySelector('code').textContent;
        add(heading, li, wordsOf(li).slice(code.length), [code], wordsOf(li, true).slice(code.length));
      });
    });
  }

  // Text with the searched words marked, cut around the first one when long.
  function marked(text, words, limit = 110) {
    const out = document.createDocumentFragment();
    let plain = fold(text);
    const first = Math.min(...words.map(w => plain.indexOf(w)).filter(i => i >= 0), text.length);
    if (text.length > limit) {
      const from = first === text.length || first < limit - 30 ? 0 : first - 30;
      text = (from ? '…' : '') + text.slice(from, from + limit).trim() + (from + limit < text.length ? '…' : '');
      plain = fold(text);
    }
    for (let i = 0; i < text.length;) {
      const hits = words.map(w => [plain.indexOf(w, i), w.length]).filter(h => h[0] >= 0).sort((a, b) => a[0] - b[0] || b[1] - a[1]);
      if (!hits.length) { out.append(text.slice(i)); break; }
      const [at, size] = hits[0];
      out.append(text.slice(i, at), make('mark', '', text.slice(at, at + size)));
      i = at + size;
    }
    return out;
  }

  function show() {
    const words = fold(clean(input.value)).split(' ').filter(Boolean);
    panel.replaceChildren();
    panel.hidden = clean(input.value).length < 2;
    if (panel.hidden) return;
    if (!index) build();
    found = new Map();
    for (const x of index) {
      if (!words.every(w => x.all.includes(w))) continue;
      const rank = x.title.startsWith(words.join(' ')) ? 0 : words.every(w => x.title.includes(w)) ? 1 : 2;
      if (!found.has(x.section)) found.set(x.section, []);
      found.get(x.section).push({x, rank});
    }
    const total = [...found.values()].reduce((n, g) => n + g.length, 0);
    const status = make('p', 'search-count', total ? `${say(1)}: ${total}` : say(2));
    status.setAttribute('role', 'status');
    panel.append(status);
    // keep the list inside the window, also before the menu has reached the top
    const bottom = Math.min(innerHeight, document.documentElement.matches('.blog-page') ? innerHeight : box.closest('.blog-text').getBoundingClientRect().bottom);
    panel.style.maxHeight = Math.max(200, Math.min(520, bottom - panel.getBoundingClientRect().top - 8)) + 'px';
    for (const [section, hits] of found) {
      hits.sort((a, b) => a.rank - b.rank);
      const list = make('ul'), all = openGroups.has(section);
      hits.slice(0, all ? undefined : SHOWN).forEach(({x}) => {
        const button = make('button'), li = make('li');
        button.type = 'button';
        const name = make('span', 'search-name'); name.append(marked(x.name, words));
        const piece = x.pieces.find(p => words.some(w => fold(p).includes(w) && !x.title.includes(w))) ?? x.pieces[0];
        button.append(name);
        if (piece && piece !== x.name) { const more = make('span', 'search-more'); more.append(marked(piece, words)); button.append(more); }
        button.addEventListener('click', () => go(x.target));
        li.append(button); list.append(li);
      });
      if (!all && hits.length > SHOWN) {
        const li = make('li'), button = make('button', 'search-all', `${say(3)} (${hits.length})`);
        button.type = 'button';
        button.addEventListener('click', () => {
          const at = [...panel.querySelectorAll('button')].indexOf(button);
          openGroups.add(section); show(); panel.querySelectorAll('button')[at]?.focus();
        });
        li.append(button); list.append(li);
      }
      panel.append(make('h3', '', section), list);
    }
  }

  function go(target) {
    document.querySelector('.search-hit')?.classList.remove('search-hit');
    panel.hidden = true;
    const folded = target.closest('details');
    if (folded) folded.open = true;
    const map = target.matches('.post');
    if (!map) target.classList.add('search-hit');
    target.tabIndex = -1;
    target.focus({preventScroll: true});
    target.scrollIntoView({block: map ? 'start' : 'center'});
  }

  input.addEventListener('input', () => { openGroups.clear(); show(); panel.scrollTop = 0; });
  input.addEventListener('focus', () => { if (panel.hidden) show(); });
  box.addEventListener('submit', event => { event.preventDefault(); if (!panel.hidden) panel.querySelector('button')?.click(); });
  box.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !panel.hidden) { event.preventDefault(); input.focus(); panel.hidden = true; return; }
    if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp' || panel.hidden) return;
    const stops = [input, ...panel.querySelectorAll('button')], at = stops.indexOf(document.activeElement);
    event.preventDefault();
    stops[Math.max(0, Math.min(stops.length - 1, at + (event.key === 'ArrowDown' ? 1 : -1)))].focus();
  });
  document.addEventListener('pointerdown', event => { if (!box.contains(event.target)) panel.hidden = true; });
  box.addEventListener('focusout', event => { if (event.relatedTarget && !box.contains(event.relatedTarget)) panel.hidden = true; });
})();
// Contents list of the Archiwalny look: mark the section being read.
(() => {
  const links = [...document.querySelectorAll('.blog-sections a[href^="#"]')], parts = links.map(a => document.querySelector(a.hash));
  let waiting = false;
  const mark = () => {
    waiting = false;
    if (document.documentElement.dataset.theme !== 'archival') return;
    let at = parts.findLastIndex(p => p.getBoundingClientRect().top < 180);
    if (at < 0) at = 0;
    links.forEach((a, i) => {
      if ((a.getAttribute('aria-current') === 'true') === (i === at)) return;
      if (i !== at) return a.removeAttribute('aria-current');
      a.setAttribute('aria-current', 'true');
      const strip = a.closest('ul');
      strip.scrollLeft = a.offsetLeft - (strip.clientWidth - a.offsetWidth) / 2;
    });
  };
  const soon = () => { if (!waiting) { waiting = true; requestAnimationFrame(mark); } };
  addEventListener('scroll', soon, {passive: true});
  new MutationObserver(soon).observe(document.documentElement, {attributes: true, attributeFilter: ['data-theme']});
  mark();
})();
