(function () {
  var UI = {
    pl: { shared: 'Uwaga: te same pliki zmieniają też inne poprawki. Połącz zmiany, nie podmieniaj całego pliku.', title: 'Poprawki', tabs: ['Poprawki', 'Nasza wersja'], all: 'Wszystkie', library: 'BIBLIOTEKA POPRAWEK', problem: 'Problem', spoiler: 'Spojler: gdzie znaleźć', cause: 'Przyczyna', fix: 'Poprawka', install: 'Instalacja', code: 'Wyjaśnienie kodu', files: 'Pliki', verified: 'Weryfikacja', limits: 'Ograniczenia', credit: 'Autorzy', optional: 'Opcjonalna', improvement: 'Usprawnienie', none: 'Brak fragmentu kodu dla tej poprawki.', crumb: 'POPRAWKI', count: function (n) { return n + ' poprawek'; }, note: 'Dotyczy wersji Dispel.exe PL 1.41. Treść poprawek jest po angielsku. Pliki nie są tu udostępniane.', empty: 'Wybierz poprawkę z listy.' },
    en: { shared: 'Warning: other fixes change the same files. Merge the changes, do not replace the whole file.', title: 'Fixes', tabs: ['Fixes', 'Our version'], all: 'All', library: 'FIX LIBRARY', problem: 'The problem', spoiler: 'Spoiler: where to find it', cause: 'Cause', fix: 'The fix', install: 'Installation', code: 'Code explanation', files: 'Files', verified: 'Verification', limits: 'Limitations', credit: 'Credit', optional: 'Optional', improvement: 'Improvement', none: 'No code excerpt for this fix.', crumb: 'FIXES', count: function (n) { return n + ' fixes'; }, note: 'Applies to Dispel.exe PL 1.41. Files are not hosted here.', empty: 'Select a fix from the list.' },
    ko: { shared: '주의: 다른 수정도 같은 파일을 변경합니다. 파일 전체를 교체하지 말고 변경 내용을 합치세요.', title: '게임 수정', tabs: ['수정 목록', '우리 버전'], all: '전체', library: '수정 라이브러리', problem: '문제', spoiler: '스포일러: 찾는 곳', cause: '원인', fix: '수정', install: '설치', code: '코드 설명', files: '파일', verified: '검증', limits: '제한 사항', credit: '크레딧', optional: '선택 사항', improvement: '개선', none: '이 수정에는 코드 발췌가 없습니다.', crumb: '게임 수정', count: function (n) { return '수정 ' + n + '건'; }, note: 'Dispel.exe PL 1.41 기준입니다. 수정 내용은 영어로 제공되며, 파일은 여기에서 배포하지 않습니다.', empty: '목록에서 수정을 선택하세요.' }
  };
  var root = document.getElementById('fixes-app');
  if (!root || !window.FIXES) return;
  var cat = 'all';
  var cur = null;
  // The version tab has its own languages, those of the game: #version-es; plain #version follows the site
  var VLANGS = { pl: ['PL', 'Polski', 'Nasza wersja'], en: ['EN', 'English', 'Our version'], es: ['ES', 'Español', 'Nuestra versión'], ko: ['KO', '한국어', '우리 버전'], zh: ['ZH', '繁體中文', '我們的版本'], ru: ['RU', 'Русский', 'Наша версия'] };
  function isVersion() { return !!window.VERSION_PAGE && /^#version(-(pl|en|es|ko|zh|ru))?$/.test(location.hash); }
  function vlang() { var m = /^#version-(..)$/.exec(location.hash); return m && VLANGS[m[1]] ? m[1] : lang(); }
  var view = isVersion() ? 'version' : 'fixes';
  var tabs = el('div', 'fix-tabs');
  if (window.VERSION_PAGE) root.parentNode.insertBefore(tabs, root);

  function lang() { var l = document.documentElement.lang; return UI[l] ? l : 'en'; }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  // Paragraphs; [text](page) becomes a link
  function para(parent, text) {
    String(text).split('\n').forEach(function (t) {
      var line = el('p');
      t.split(/(\[[^\]]+\]\([^)]+\))/).forEach(function (p) { var m = /^\[(.+)\]\((.+)\)$/.exec(p), a; if (m) { a = el('a', null, m[1]); a.href = m[2]; } line.appendChild(a || document.createTextNode(p)); });
      parent.appendChild(line);
    });
  }
  function section(parent, label, text) { if (!text) return; var s = el('section', 'fix-block'); s.appendChild(el('h3', null, label)); para(s, text); parent.appendChild(s); return s; }
  // Numbered steps; web addresses and [text](page) become links
  function steps(label, list) {
    var s = el('section', 'fix-block'), ol = el('ol', 'fix-steps'); s.appendChild(el('h3', null, label));
    list.forEach(function (x) { var li = el('li'); x.split(/(\[[^\]]+\]\([^)]+\)|https:\/\/\S+)/).forEach(function (p) { var m = /^\[(.+)\]\((.+)\)$/.exec(p); if (m || /^https:/.test(p)) { var a = el('a', null, m ? m[1] : p); a.href = m ? m[2] : p; if (/^https:/.test(m ? m[2] : p)) { a.rel = 'noopener'; a.target = '_blank'; } li.appendChild(a); } else li.appendChild(document.createTextNode(p)); }); ol.appendChild(li); });
    s.appendChild(ol); return s;
  }
  // Game files named in a fix's file list, without folders
  function namesOf(f) { return (f.files || []).join(', ').match(/\w+\.(?:ref|db|ini|scr|dlg|exe|spr)\b/gi) || []; }
  function sharedNote(f, t) {
    var rows = [];
    namesOf(f).forEach(function (n) {
      var others = window.FIXES.filter(function (o) { return o !== f && o.status !== 'reference' && o.status !== 'parked' && namesOf(o).some(function (x) { return x.toLowerCase() === n.toLowerCase(); }); });
      if (others.length) rows.push([n, others]);
    });
    if (!rows.length || f.status === 'reference' || f.status === 'parked') return null;
    var box = el('div', 'fix-shared'); box.setAttribute('role', 'note'); box.appendChild(el('strong', null, '⚠ ' + t.shared));
    var ul = el('ul');
    rows.forEach(function (r) {
      var li = el('li', null, r[0] + ': ');
      r[1].forEach(function (o, i) { if (i) li.appendChild(document.createTextNode(', ')); var a = el('a', null, '#' + o.id); a.href = '#fix-' + o.id; a.title = o.title; li.appendChild(a); });
      ul.appendChild(li);
    });
    box.appendChild(ul); return box;
  }
  function tableOf(d) {
    var box = el('details', 'fix-details'); box.open = !!d.open; box.appendChild(el('summary', null, d.caption + ' (' + d.rows.length + ')'));
    var wrap = el('div', 'fix-table'); wrap.tabIndex = 0; wrap.setAttribute('role', 'region'); wrap.setAttribute('aria-label', d.caption);
    var tb = el('table'), head = el('tr');
    d.cols.forEach(function (c) { var th = el('th', null, c); th.scope = 'col'; head.appendChild(th); });
    var h = el('thead'); h.appendChild(head); tb.appendChild(h);
    var b = el('tbody'); d.rows.forEach(function (row) { var tr = el('tr'); row.forEach(function (c) { tr.appendChild(el('td', null, c)); }); b.appendChild(tr); });
    tb.appendChild(b); wrap.appendChild(tb); box.appendChild(wrap); return box;
  }
  // A text file from this site shown in its own box; the file name is a link
  var docs = {};
  function docBox(path) {
    var s = el('section', 'fix-block'), h = el('h3'), a = el('a', null, path.split('/').pop()), pre = el('pre', 'fix-code fix-doc');
    a.href = path; h.appendChild(a); s.appendChild(h); pre.tabIndex = 0; s.appendChild(pre);
    docs[path] = docs[path] || fetch(path).then(function (r) { if (!r.ok) throw Error(); return r.text(); });
    docs[path].then(function (x) { pre.textContent = x; }, function () { delete docs[path]; pre.remove(); });
    return s;
  }
  function catOf(f) { return window.FIX_CATEGORIES.filter(function (c) { return c.id === f.cat; })[0]; }
  function fromHash() { var m = /^#fix-(\d+\.\d+(?:PL|KO|RU|ES|TW)?|PRV|\d+|[A-Z])$/.exec(location.hash); if (m && m[1] === '0') return '1.45PL'; /* old address */ return m ? (/^\d+$/.test(m[1]) ? window.FIX_OLD[m[1]] || +m[1] : m[1]) : null; }
  function find(id) { return window.FIXES.filter(function (f) { return f.id === id; })[0]; }
  function badge(f, L) { var b = el('span', 'fix-status st-' + f.status, window.FIX_STATUS[f.status][L]); return b; }

  // The two tabs above the page; plain links, so each view has its own address
  function drawTabs(t) {
    tabs.textContent = '';
    [['fixes', '#fix-' + cur], ['version', '#version']].forEach(function (x, i) { var a = el('a', 'fix-tab', t.tabs[i]); a.href = x[1]; if (view === x[0]) a.setAttribute('aria-current', 'page'); tabs.appendChild(a); });
  }
  // Text with links: #102, #PRV, #1.42PL and [text](address)
  function rich(parent, text) {
    text.split(/(\[[^\]]+\]\([^)]+\)|#(?:PRV|\d+\.\d+[A-Z]{0,2}|\d+))/).forEach(function (p) {
      var m = /^\[(.+)\]\((.+)\)$/.exec(p), f = /^#(.+)$/.exec(p), a;
      if (m) { a = el('a', null, m[1]); a.href = m[2]; }
      else if (f && find(/^\d+$/.test(f[1]) ? +f[1] : f[1])) { a = el('a', null, p); a.href = '#fix-' + f[1]; a.title = find(/^\d+$/.test(f[1]) ? +f[1] : f[1]).title; }
      parent.appendChild(a || document.createTextNode(p));
    });
    return parent;
  }
  function renderVersion(L, t) {
    var main = el('div', 'fix-main fix-version'); main.tabIndex = 0; main.lang = L === 'zh' ? 'zh-Hant' : L;
    function say(x) { return x.all || (x.cat ? window.FIX_CATEGORIES.filter(function (c) { return c.id === x.cat; })[0][L] : x[L]); }
    window.VERSION_PAGE.forEach(function (b, i) {
      if (b.title) main.appendChild(el(i ? 'h3' : 'h2', null, b.title[L]));
      if (b.kind === 'text') b.text[L].split('\n').forEach(function (x) { main.appendChild(rich(el('p'), x)); });
      if (b.kind === 'steps' || b.kind === 'list') { var l = el(b.kind === 'steps' ? 'ol' : 'ul'); (b.steps || b.items).forEach(function (x) { var li = el('li'), m = b.kind === 'steps' && /^([^.。]+[.。]) ?(.*)$/.exec(x[L]); if (m) { li.appendChild(el('strong', null, m[1])); li.appendChild(document.createTextNode(' ')); } rich(li, m ? m[2] : x[L]); l.appendChild(li); }); main.appendChild(l); }
      if (b.kind === 'image') { var fig = el('figure'), im = el('img'); im.src = b.src; im.width = b.width; im.height = b.height; im.alt = b.caption[L]; fig.appendChild(im); fig.appendChild(el('figcaption', null, b.caption[L])); main.appendChild(fig); }
      // One closed box for each group; its heading lists the numbers, inside each number is a link with an explanation
      if (b.kind === 'fixes') { main.appendChild(el('p', null, b.text[L])); b.groups.forEach(function (g) { var d = el('details', 'fix-details fix-included'), sm = el('summary', null, say(g.name)), dl = el('ul'); sm.appendChild(el('span', 'fix-included-numbers', g.items.map(function (x) { return '#' + x.id; }).join(', '))); d.appendChild(sm); g.items.forEach(function (x) { dl.appendChild(rich(el('li'), '#' + x.id + ' - ' + x[L])); }); d.appendChild(dl); main.appendChild(d); }); }
      if (b.kind === 'table') { var w = el('div', 'fix-table'), tb = el('table'), hr = el('tr'), hd = el('thead'), bd = el('tbody'); b.cols.forEach(function (c) { var th = el('th', null, c[L]); th.scope = 'col'; hr.appendChild(th); }); hd.appendChild(hr); tb.appendChild(hd); b.rows.forEach(function (r) { var tr = el('tr'), h = el('th', null, say(r[0])); h.scope = 'row'; tr.appendChild(h); tr.appendChild(rich(el('td'), say(r[1]))); bd.appendChild(tr); }); tb.appendChild(bd); w.appendChild(tb); main.appendChild(w); }
    });
    root.appendChild(main);
    var sb = document.getElementById('fixes-status'); if (sb) sb.textContent = VLANGS[L][2];
    document.title = VLANGS[L][2] + ' - Dispel Archive';
  }

  // Languages of the version tab, in the status bar next to its name; built once so the pressed link keeps the focus
  var vbar = null;
  function drawLangs() {
    var sb = document.getElementById('fixes-status');
    if (!sb || !window.VERSION_PAGE) return;
    if (!vbar) {
      vbar = el('nav', 'fix-langs'); vbar.setAttribute('aria-label', 'Language');
      Object.keys(VLANGS).forEach(function (k) { var a = el('a', null, VLANGS[k][0]); a.href = '#version-' + k; a.title = VLANGS[k][1]; a.setAttribute('aria-label', VLANGS[k][1]); a.lang = k; vbar.appendChild(a); });
      sb.parentNode.insertBefore(vbar, sb); sb.parentNode.classList.add('fix-statusbar');
      // the PL / EN / KO buttons of the site take the tab back to the language of the site
      document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('[data-lang]') && view === 'version') { history.replaceState(null, '', '#version'); render(); } });
    }
    vbar.hidden = view !== 'version';
    [].forEach.call(vbar.children, function (a) { if (a.lang === vlang()) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }

  function render() {
    var L = lang(), t = UI[L];
    var was = root.querySelector('.fix-version'), open = was ? [].map.call(was.querySelectorAll('details'), function (d) { return d.open; }) : [], at = was && was.scrollHeight ? was.scrollTop / was.scrollHeight : 0;
    drawLangs();
    root.textContent = '';
    root.classList.toggle('fixes-one', view === 'version');
    if (window.VERSION_PAGE) drawTabs(t);
    if (view === 'version') {
      renderVersion(vlang(), t);
      if (was) { var now = root.querySelector('.fix-version'); [].forEach.call(now.querySelectorAll('details'), function (d, i) { d.open = !!open[i]; }); now.scrollTop = at * now.scrollHeight; }
      return;
    }
    var side = el('nav', 'fix-side'); side.setAttribute('aria-label', t.library);
    side.appendChild(el('strong', 'fix-side-title', t.library));
    var box = el('details', 'fix-catbox'), label = el('summary', 'fix-cat-current');
    box.appendChild(label);
    var cats = el('div', 'fix-cats');
    [{ id: 'all', icon: '☰', en: t.all, pl: t.all, ko: t.all }].concat(window.FIX_CATEGORIES).forEach(function (c) {
      var n = c.id === 'all' ? window.FIXES.length : window.FIXES.filter(function (f) { return f.cat === c.id; }).length;
      if (!n) return;
      var b = el('button', 'fix-cat', c.icon + ' ' + c[L] + '  ' + n);
      if (cat === c.id) label.textContent = b.textContent;
      b.type = 'button'; b.setAttribute('aria-pressed', String(cat === c.id));
      b.addEventListener('click', function () { cat = c.id; var vis = visible(); if (!vis.some(function (f) { return f.id === cur; })) cur = vis.length ? vis[0].id : null; if (cur != null) history.replaceState(null, '', '#fix-' + cur); render(); root.querySelector('.fix-cat-current').focus(); });
      cats.appendChild(b);
    });
    box.appendChild(cats); side.appendChild(box);
    var list = el('ul', 'fix-list');
    var opened = null;
    visible().forEach(function (f) {
      if (f.cat !== opened) { opened = f.cat; if (cat === 'all') list.appendChild(el('li', 'fix-group', catOf(f)[L])); }
      var li = el('li'); var a = el('a', 'fix-item' + (f.status === 'parked' ? ' fix-parked' : ''), ''); a.href = '#fix-' + f.id;
      if (f.id === cur) a.setAttribute('aria-current', 'true');
      a.appendChild(el('span', 'fix-num', '#' + f.id));
      a.appendChild(el('span', 'fix-item-title', f.title));
      li.appendChild(a); list.appendChild(li);
    });
    side.appendChild(list);
    root.appendChild(side);

    var main = el('div', 'fix-main'); main.setAttribute('tabindex', '0');
    var f = cur != null ? find(cur) : null;
    if (!f) { main.appendChild(el('p', null, t.empty)); }
    else {
      var c = catOf(f);
      main.appendChild(el('small', 'fix-crumb', t.crumb + ' / ' + c[L].toUpperCase() + ' / #' + f.id));
      var head = el('div', 'fix-head');
      var hd = el('div'); hd.appendChild(el('h2', null, f.title)); hd.appendChild(el('p', 'fix-summary', f.summary));
      head.appendChild(hd);
      var bs = el('div', 'fix-badges'); bs.appendChild(badge(f, L)); if (f.optional) bs.appendChild(el('span', 'fix-status st-opt', t.optional)); if (f.improvement) bs.appendChild(el('span', 'fix-status st-opt', t.improvement));
      head.appendChild(bs); main.appendChild(head);
      var body = el('div', 'fix-body'); body.lang = 'en';
      [].concat(f.warning || []).forEach(function (x) { var w = el('div', 'fix-shared fix-warning'); w.setAttribute('role', 'note'); w.appendChild(el('strong', null, '⚠ ' + (x.text || x))); if (typeof x === 'object' && x.link) { var go = el('button', 'fix-warning-link', x.link); go.type = 'button'; go.addEventListener('click', function () { var to = body.querySelector('.fix-code'); if (to) { to.parentNode.scrollIntoView({ block: 'start' }); to.focus({ preventScroll: true }); } }); w.appendChild(document.createTextNode(' ')); w.appendChild(go); } body.appendChild(w); });
      section(body, t.problem, f.problem);
      section(body, t.cause, f.cause);
      section(body, t.fix, f.fix);
      [].concat(f.image || []).forEach(function (x) { var fg = el('figure', 'fix-shot'), im = el('img'); im.src = x.src; im.width = x.width; im.height = x.height; im.alt = x.caption; fg.appendChild(im); fg.appendChild(el('figcaption', null, x.caption)); body.appendChild(fg); });
      if (f.spoiler) { var sp = el('details', 'fix-block fix-details fix-spoiler'); sp.appendChild(el('summary', null, t.spoiler)); para(sp, f.spoiler); body.appendChild(sp); }
      if (f.install) body.appendChild(steps(t.install, f.install));
      if (f.status !== 'parked') {
      var cs = el('section', 'fix-block'); cs.appendChild(el('h3', null, t.code));
      if (f.code) { cs.appendChild(el('p', 'fix-caption', f.code.caption)); var pre = el('pre', 'fix-code'); pre.tabIndex = 0; pre.appendChild(el('code', null, f.code.text)); cs.appendChild(pre); }
      else cs.appendChild(el('p', 'fix-muted', t.none));
      body.appendChild(cs);
      var fs = el('section', 'fix-block'); fs.appendChild(el('h3', null, t.files));
      var ul = el('ul', 'fix-files'); f.files.forEach(function (p) { var li = el('li'); li.appendChild(el('code', null, p)); ul.appendChild(li); });
      fs.appendChild(ul); var note = sharedNote(f, t); if (note) fs.appendChild(note); [].concat(f.table || []).forEach(function (x) { fs.appendChild(tableOf(x)); }); body.appendChild(fs);
      }
      if (f.doc) body.appendChild(docBox(f.doc));
      section(body, t.verified, f.verified);
      section(body, t.limits, f.limits);
      section(body, t.credit, f.credit);
      main.appendChild(body);
      main.appendChild(el('p', 'fix-note', t.note));
    }
    root.appendChild(main);
    var sb = document.getElementById('fixes-status');
    if (sb) sb.textContent = t.count(visible().length);
    document.title = t.title + ' - Dispel Archive';
  }
  function visible() { return window.FIXES.filter(function (f) { return cat === 'all' || f.cat === cat; }); }

  window.addEventListener('hashchange', function () { if (isVersion()) { view = 'version'; render(); return; } var id = fromHash(); if (id != null && find(id)) { view = 'fixes'; cur = id; cat = 'all'; render(); var m = root.querySelector('.fix-main'); if (m) m.scrollTop = 0; } });
  cur = fromHash(); if (cur == null || !find(cur)) cur = window.FIXES[0].id;
  new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  render();
  // Optional extra entries, present only on a local copy
  if (/^(localhost|127\.0\.0\.1|)$/.test(location.hostname)) {
    var extra = document.createElement('script');
    extra.src = 'fixes-local.js?v=2';
    extra.onload = function () { var id = fromHash(); if (id != null && find(id)) cur = id; render(); };
    document.head.appendChild(extra);
  }
})();
