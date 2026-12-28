// English and Korean versions of the Blog. The words are in blog-names.js, built by scripts/build-english-names.py; the page itself is written in Polish.
// When another language is first chosen, every known text gets its English and Korean twins, and blog.css shows the right one.
// A sentence or label made only of known words is translated whole. In any other sentence only the names change; the rest stays Polish.
((root) => {
  const D = root.DISPEL_LANGUAGES, SIDES = {płn: ['north', '북쪽'], płd: ['south', '남쪽'], zach: ['west', '서쪽'], wsch: ['east', '동쪽'], 'płn.-zach': ['northwest', '북서쪽'], 'płn.-wsch': ['northeast', '북동쪽'], 'płd.-zach': ['southwest', '남서쪽'], 'płd.-wsch': ['southeast', '남동쪽']};
  const quote = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), longest = (a, b) => b.length - a.length;
  const any = s => [...s].map(c => c.toLowerCase() === c.toUpperCase() ? quote(c) : `[${c.toLowerCase()}${c.toUpperCase()}]`).join('');
  const one = list => list.sort(longest).map(quote).join('|');
  const EDGE = '(?<![\\p{L}\\d])', END = '(?![\\p{L}\\d])';
  const place = one(Object.keys(D.places)), dungeon = one(Object.keys(D.dungeons)), genitive = one(Object.keys(D.dungeons).filter(k => k.startsWith('Lochu ')));
  const find = name => D.dungeons[name] ?? D.places[name] ?? D.people[name] ?? D.names[name.toLowerCase()];

  // Names: a single word counts only with a capital letter, a longer name in any spelling.
  const item = n => n.includes(' ') ? any(n) : quote(n[0].toUpperCase() + n.slice(1));
  const names = [...Object.keys(D.names).map(n => [n, item(n)]), ...['people', 'places', 'dungeons'].flatMap(k => Object.keys(D[k]).map(n => [n, quote(n)]))].sort((a, b) => longest(a[0], b[0])).map(x => x[1]).join('|');
  const inText = new RegExp(`${EDGE}(?:${names})${END}`, 'gu');

  // Whole texts, read from left to right; each rule gives [English, Korean].
  const RULES = [
    [`na (${Object.keys(SIDES).sort(longest).map(quote).join('|')})\\.(?: od)? (${place})${END}`, m => [`${SIDES[m[1]][0]} of ${D.places[m[2]][0]}`, `${D.places[m[2]][1]} ${SIDES[m[1]][1]}`]],
    [`przy wejściu do (${genitive})${END}`, m => [`at the entrance to ${D.dungeons[m[1]][0]}`, `${D.dungeons[m[1]][1]} 입구`]],
    [`(${one(Object.keys(D.words).filter(k => k.endsWith(' w')))}) (${place})${END}`, m => [`${D.words[m[1]][0]} ${D.places[m[2]][0]}`, `${D.places[m[2]][1]} ${D.words[m[1]][1]}`]],
    [`we? (${place})${END}`, m => [`in ${D.places[m[1]][0]}`, D.places[m[1]][1]]],
    [`(?:${one([...Object.keys(D.words), ...Object.keys(D.dungeons)])})(?![\\p{L}])`, m => D.words[m[0]] ?? D.dungeons[m[0]]],
    [`(?:${names})${END}`, m => find(m[0])],
    ['[\\w/*-]+\\.(?:ref|scr|db|DB|ini|dlg|pgp|exe|spr)(?!\\w)|\\d+|[\\s.,:;()#+×%→↔·/–-]|[A-DXZαΩ](?![\\p{L}])', m => [m[0], m[0]]],
  ].map(([source, make]) => [new RegExp(source, 'uy'), make]);
  function whole(text) {
    let at = 0; const out = ['', ''];
    while (at < text.length) {
      let hit, make;   // the rule that reads the most text wins
      for (const [rule, result] of RULES) {
        rule.lastIndex = at;
        const m = rule.exec(text);
        if (m && !(hit?.[0].length >= m[0].length)) [hit, make] = [m, result];
      }
      if (!hit) return;
      const [en, ko] = make(hit); out[0] += en; out[1] += ko;
      at += hit[0].length;
    }
    return out;
  }
  const NOTE = {'Wpis w dzienniku': ['Journal entry', '일지 항목'], 'Kończy wpis': ['Closes entry', '일지 완료'], Zadanie: ['Quest', '퀘스트']};
  function noted(text) {   // a journal title follows
    const m = /^(Wpis w dzienniku|Kończy wpis|Zadanie): (.+?)( \(\d+\)|; |)$/.exec(text), title = m && D.quests[m[2]];
    const plain = /^(.+?)(\. |; )$/.exec(text);   // a note that opens with the title of its journal entry
    if (plain && D.quests[plain[1]]) return D.quests[plain[1]].map(t => t + plain[2]);
    return title && [0, 1].map(i => `${NOTE[m[1]][i]}: ${title[i]}${m[3]}`);
  }

  // Text -> pieces: a string stays as it is, [Polish, English, Korean] changes with the language.
  function pieces(text, onlyWhole) {
    const all = noted(text) ?? whole(text) ?? D.quests[text];
    if (all) return [[text, ...all]];
    if (onlyWhole) return [text];
    return text.split(/(?<=; )|(?<=[^.\s]{4,}\. )(?=\p{Lu})/u).flatMap(part => {
      const done = noted(part) ?? whole(part);
      if (done) return [[part, ...done]];
      const out = []; let at = 0;
      for (const hit of part.matchAll(inText)) { out.push(part.slice(at, hit.index), [hit[0], ...find(hit[0])]); at = hit.index + hit[0].length; }
      return [...out, part.slice(at)].filter(Boolean);
    });
  }
  root.DISPEL_TRANSLATE = {pieces, whole};
  if (!root.document) return;

  const SKIP = 'svg, code, script, pre, .name-pl, .name-en, .name-ko, .en-only, .files, .search-results';
  const LABELS = 'h1, h2, h3, h4, summary, thead, .group, .blog-sections, .arm-toc, .map-toc, .post-meta, .map-tools';   // translated whole or not at all
  const span = (lang, text) => { const x = document.createElement('span'); x.className = `name-${lang}`; if (lang !== 'pl') x.lang = lang; x.textContent = text; return x; };
  let done = false;
  function translate() {
    if (done || document.documentElement.lang === 'pl') return;
    done = true;
    const blog = document.querySelector('.blog-text'), texts = [], walk = document.createTreeWalker(blog, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) if (/\p{L}/u.test(walk.currentNode.data)) texts.push(walk.currentNode);
    texts.forEach(node => {
      const el = node.parentElement, text = node.data, trimmed = text.trim();
      if (el.closest(SKIP)) return;
      const entry = /^COMPLETEDIARY\((\d+)\)/.exec(el.textContent), quest = el.matches('.quests tbody th[scope=row]');
      const title = entry ? D.journal[entry[1]]?.slice(1) : quest && D.quests[trimmed];
      const parts = title ? [text.slice(0, text.indexOf(trimmed)), [trimmed, ...title]].filter(Boolean) : pieces(text, quest || el.closest(LABELS));
      if (parts.every(p => typeof p === 'string' || p[0] === p[1] && p[0] === p[2])) return;
      node.replaceWith(...parts.flatMap(p => typeof p === 'string' ? p : p[0] === p[1] && p[0] === p[2] ? p[0] : [span('pl', p[0]), span('en', p[1]), span('ko', p[2])]));
    });
    // spell names already stand in the page in Polish and English
    blog.querySelectorAll('.name-en').forEach(en => {
      const pl = en.previousElementSibling, ko = pl?.matches('span.name-pl') && !en.nextElementSibling?.matches('.name-ko') && (D.spells[pl.textContent.toLowerCase()] ?? find(pl.textContent)?.[1]);
      if (ko) en.after(span('ko', ko));
    });
  }
  new MutationObserver(translate).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});
  translate();
})(globalThis);
