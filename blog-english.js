// English names of monsters, items and spells in the English Blog. The list is blog-names.js; the text around the names stays Polish.
// The page is written in Polish: when English is first chosen, every name found in it gets its English twin, and blog.css shows the right one.
(() => {
  const NAMES = window.DISPEL_NAMES, LETTER = '[\\p{L}\\d]';
  // Headings, links between sections, commands, sources and journal entries stay as they are; so do quest titles.
  const SKIP = 'svg, code, h1, h2, h3, summary, script, .blog-sections, .arm-toc, .post-meta, .name-pl, .name-en, .en-only, .group, .files, .quests th, .map-tools, .map-links';
  const JOURNAL = /(Wpis w dzienniku|Kończy wpis): [^;]*$/;   // a journal title follows
  const quote = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  // A single word counts only with a capital letter, a longer name in any spelling.
  const pattern = () => {
    const all = Object.keys(NAMES).sort((a, b) => b.length - a.length);
    const any = s => [...s].map(c => c.toLowerCase() === c.toUpperCase() ? quote(c) : `[${c}${c.toUpperCase()}]`).join('');
    const forms = all.map(n => n.includes(' ') ? any(n) : quote(n[0].toUpperCase() + n.slice(1)));
    return new RegExp(`(?<!${LETTER})(?:${forms.join('|')})(?!${LETTER})`, 'gu');
  };
  let done = false;

  function translate() {
    if (done || document.documentElement.lang !== 'en') return;
    done = true;
    const find = pattern(), texts = [], walk = document.createTreeWalker(document.querySelector('.blog-text'), NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) texts.push(walk.currentNode);
    const span = (cls, text) => { const x = document.createElement('span'); x.className = cls; x.textContent = text; return x; };
    texts.forEach(node => {
      const hits = [...node.data.matchAll(find)].filter(hit => !JOURNAL.test(node.data.slice(0, hit.index)));
      if (!hits.length || node.parentElement.closest(SKIP) || /^COMPLETEDIARY/.test(node.parentElement.textContent)) return;
      const out = document.createDocumentFragment();
      let at = 0;
      hits.forEach(hit => {
        const english = span('name-en', NAMES[hit[0].toLowerCase()]);
        english.lang = 'en';
        out.append(node.data.slice(at, hit.index), span('name-pl', hit[0]), english);
        at = hit.index + hit[0].length;
      });
      out.append(node.data.slice(at));
      node.replaceWith(out);
    });
  }

  new MutationObserver(translate).observe(document.documentElement, {attributes: true, attributeFilter: ['lang']});
  translate();
})();
