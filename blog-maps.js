// Dungeon maps for blog.html. Rules: docs/blog-map-style-guide.md
// Geometry comes from blog-maps-data.js, built by scripts/build-maps.py.
(function () {
  var W = 640;

  // ---- Shared by all maps: one symbol or code always means the same thing. ----
  var SYMBOLS = [
    ['in', 'Wejście / wyjście'], ['out', 'Wyjście'], ['down', 'Zejście niżej'], ['up', 'Wejście wyżej'],
    ['tp', 'Teleport / portal'], ['lever', 'Portal - kreski pokazują położenie dźwigni'], ['altar', 'Ołtarz'], ['pillar', 'Filar'],
    ['gate', 'Brama, drzwi lub przeszkoda'], ['end', 'Koniec korytarza']
  ];
  var BOSSES = [['BA', 'Barlog'], ['CS', 'Czerwony smok'], ['DE', 'Demon'], ['HB', 'Herszt bandy'], ['KG', 'Król goblinów'], ['KK', 'Król Kościejów'], ['MI', 'Minotaur']];
  var MONSTERS = [
    ['BN', 'Bandyta'], ['BE', 'Beholder'], ['BR', 'Broo'], ['DR', 'Drake'], ['GA', 'Gargulec'], ['GB', 'Goblin'], ['GO', 'Kamienny golem'], ['HI', 'Hiena'], ['JE', 'Jeleń'],
    ['RO', 'Kąsający robak'], ['KO', 'Kościej'], ['NI', 'Nietoperz'], ['OR', 'Ork'], ['PG', 'Pełzający goblin'], ['SZ', 'Szkielet'], ['WI', 'Wilk'],
    ['YE', 'Yeti'], ['ZO', 'Zombie'], ['KU', 'Zmutowana kura']
  ];

  // Codes in the English and Korean versions, from the English names (blog-names.js); codes not listed are the same in both.
  var ENGLISH = { CS: 'RD', DE: 'DM', HB: 'BK', KG: 'GK', KK: 'LK', GO: 'SG', HI: 'BD', JE: 'DE', RO: 'BW', KO: 'LI', NI: 'BT', PG: 'CG', SZ: 'SK', WI: 'WF', KU: 'CH' };

  var MAPS = window.DISPEL_MAPS || {}; // blog-maps-data.js

  // Lever positions around a portal, traced from the source (units from its centre).
  var LEVERS = {
    A: 'M-16-28H16M-16 28H16M-32-16V16M24 0H48', B: 'M0-40V-18M-48 0H-24M24 0H48M-16 28H16',
    C: 'M-16-28H16M-48 0H-24M24 0H48M0 18V40', D: 'M-16-28H16M-48 8H-24M-15 23H9M32-16V16',
    E: 'M-14-41V-9M32-28V4M-32-16V16M16 16V40'
  };

  function both(c) { return ENGLISH[c] ? '<tspan class="name-pl">' + c + '</tspan><tspan class="name-en">' + ENGLISH[c] + '</tspan><tspan class="name-ko">' + ENGLISH[c] + '</tspan>' : c; }
  function code(c) { return '<text y="6">' + both(c) + '</text>'; }
  function draw(k, n, rot) {
    switch (k) {
      case 'in':
      case 'out': return '<path class="s solid"' + (rot ? ' transform="rotate(' + rot + ')"' : '') + ' d="M0-10 10 8H-10Z"/>';
      case 'down': return '<path class="s" d="M-9-9H9V9H-9ZM-5-3 0 3 5-3"/>';
      case 'up': return '<path class="s" d="M-9-9H9V9H-9ZM-5 3 0-3 5 3"/>';
      case 'tp': return '<circle class="s" r="9"/>' + (n ? '<text class="n" y="4.5">' + n + '</text>' : '<circle class="s solid" r="3"/>');
      case 'lever': return '<circle class="s" r="5"/><circle class="s solid" r="1"/><path class="s ink" transform="scale(.44)" d="' + LEVERS[n || 'A'] + '"/>';
      case 'item': return '<path class="s solid" d="M0-10 10 0 0 10-10 0Z"/>' + (n ? '<text class="n inv" y="4.5">' + n + '</text>' : '');
      case 'altar': return '<path class="s" d="M-9-9H9V9H-9ZM0-9V9M-9 0H9"/>' + (n ? '<text class="n" x="16" y="5">' + n + '</text>' : '');
      case 'pillar': return '<path class="s solid" d="M-7-7H7V7H-7Z"/>';
      case 'gate': return '<path class="s"' + (n === 'v' ? ' transform="rotate(90)"' : '') + ' d="M-8-3H8M-8 3H8"/>';
      case 'end': return '<path class="s" d="M0-9V6M-6 6H6"/>';
    }
    if (BOSSES.some(function (b) { return b[0] === k; })) return '<path class="s" d="M-18-13H18V13H-18Z"/><path class="s thin" d="M-15-10H15V10H-15Z"/><text class="n" y="4.5">' + both(k) + '</text>';
    return code(k);
  }

  function isMonster(k) { return BOSSES.concat(MONSTERS).some(function (e) { return e[0] === k; }); }
  function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;'); }
  // Numbered items and altars are separate legend entries; numbered teleports share one.
  function markKey(k) { return k[3] && /^(item|altar)$/.test(k[0]) ? k[0] + k[3] : k[0]; }

  // Marks: [key, x, y, number or direction, small, rotation]
  function svg(m) {
    var out = '<svg viewBox="0 0 ' + W + ' ' + m.height + '" role="img" aria-label="Mapa: ' + esc(m.title) + '">';
    m.rooms.forEach(function (r) { out += '<rect class="room" x="' + r[0] + '" y="' + r[1] + '" width="' + r[2] + '" height="' + r[3] + '"/>'; });
    m.polys.forEach(function (p) { out += '<polygon class="room" points="' + p + '"/>'; });
    out += '<path class="corridor" d="' + m.lines + '"/>';
    if (m.pillars.length) out += '<g class="mark" data-k="pillar">' + m.pillars.map(function (p) { return '<path class="dot" d="M' + (p[0] - 2.5) + ' ' + (p[1] - 2.5) + 'h5v5h-5Z"/>'; }).join('') + '</g>';
    m.marks.forEach(function (k) {
      var w = k[0] === 'lever' ? 23 : 17, h = k[0] === 'lever' ? 20 : 14;
      out += '<g class="mark' + (k[4] ? ' small' : '') + (isMonster(k[0]) ? ' monster' : '') + '" data-k="' + markKey(k) + '" transform="translate(' + k[1] + ' ' + k[2] + ')"><rect class="halo" x="' + -w + '" y="' + -h + '" width="' + 2 * w + '" height="' + 2 * h + '"/>' + draw(k[0], k[3], k[5]) + '</g>';
    });
    return out + '</svg>';
  }

  // The legend lists only what is on this map; symbols, codes and their order come from the shared lists above.
  function legend(m) {
    var used = { end: m.ends }, rot = {};
    m.marks.forEach(function (k) { used[markKey(k)] = 1; if (!(k[0] in rot)) rot[k[0]] = k[5]; });
    function group(title, list, cls) {
      list = list.filter(function (e) { return used[e[0]]; }).map(function (e) { return [e[0], m.labels[e[0]] || e[1], e[2]]; });
      if (!list.length) return '';
      return '<h4' + (cls ? ' class="' + cls + '"' : '') + '>' + title + '</h4><ul' + (cls ? ' class="' + cls + '"' : '') + '>' + list.map(function (e) {
        return '<li><button type="button" data-k="' + e[0] + '" aria-pressed="false"><svg viewBox="' + (e[0] === 'lever' ? '-26 -19.5 52 39' : '-20 -15 40 30') + '" aria-hidden="true">' + (e[2] || draw(e[0], null, rot[e[0]])) + '</svg><span>' + esc(e[1]) + '</span></button></li>';
      }).join('') + '</ul>';
    }
    // Numbered symbols get one row per number, right after the plain symbol.
    var symbols = [];
    SYMBOLS.forEach(function (e) {
      symbols.push(e);
      [1, 2].forEach(function (n) { symbols.push([e[0] + n, e[1], draw(e[0], n)]); });
    });
    var items = (m.items || []).map(function (name, i) { return ['item' + (i + 1), name, draw('item', i + 1)]; });
    // Where portals lead: plain text, nothing to highlight.
    var links = m.links.length ? '<h4>Przejścia</h4><ul class="map-links">' + m.links.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul>' : '';
    return '<div class="map-legend"><h3>Legenda</h3>' + group('Znaki', symbols) + group('Przedmioty i miejsca', items) + links + group('Bossowie', BOSSES, 'monster') + group('Potwory', MONSTERS, 'monster') + '</div>';
  }

  function store(key, v) { try { if (v === undefined) return localStorage.getItem(key); localStorage.setItem(key, v); } catch (e) { return null; } }

  document.querySelectorAll('[data-map]').forEach(function (box) {
    var m = MAPS[box.dataset.map];
    if (!m) return;
    box.innerHTML = '<div class="map-main"><div class="map-tools"><button type="button" class="gbtn" data-opt="bw">Czarno-biała</button><button type="button" class="gbtn" data-opt="dark">Ciemne tło</button><button type="button" class="gbtn" data-opt="monsters">Potwory</button></div><div class="map-frame" tabindex="0">' + svg(m) + '</div></div>' + legend(m);
    var pinned = null;
    function show(k) {
      box.querySelectorAll('[data-k]').forEach(function (e) { e.classList.toggle('hit', e.dataset.k === k); });
    }
    function key(e) { var t = e.target.closest && e.target.closest('[data-k]'); return t ? t.dataset.k : null; }
    box.addEventListener('pointerover', function (e) { show(key(e) || pinned); });
    box.addEventListener('pointerleave', function () { show(pinned); });
    box.addEventListener('focusin', function (e) { show(key(e) || pinned); });
    box.addEventListener('focusout', function () { show(pinned); });
    box.addEventListener('click', function (e) {
      var k = key(e);
      if (!k) return;
      pinned = pinned === k ? null : k;
      box.querySelectorAll('button[data-k]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.k === pinned)); });
      show(pinned);
    });
  });

  // Colour, background and monsters apply to every map on the page and are remembered.
  var root = document.querySelector('.blog-text');
  function apply(opt, on) {
    root.classList.toggle('maps-' + opt, on);
    root.querySelectorAll('[data-opt="' + opt + '"]').forEach(function (b) { b.setAttribute('aria-pressed', String(on)); });
  }
  ['bw', 'dark'].forEach(function (opt) { apply(opt, store('dispel-museum-map-' + opt) === '1'); });
  apply('monsters', store('dispel-museum-map-monsters') !== '0'); // shown unless switched off
  document.addEventListener('blog-dark', function (e) { apply('dark', e.detail); store('dispel-museum-map-dark', e.detail ? '1' : '0'); });
  root.addEventListener('click', function (e) {
    var b = e.target.closest('[data-opt]');
    if (!b) return;
    var on = b.getAttribute('aria-pressed') !== 'true';
    apply(b.dataset.opt, on);
    store('dispel-museum-map-' + b.dataset.opt, on ? '1' : '0');
  });
})();
