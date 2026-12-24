/* Museum copy: Language and Resolution buttons for the Abalon Studio header frame.
   They replace the two text links that used to sit at the bottom of the left menu,
   and use the look and position of the Language / Appearance buttons in
   Abalon - Early Archive (see ../abalon-old/archive-controls.css). */
(function () {
  var inEnglish = /\/eng\/[^/]*$/.test(location.pathname);
  var target = inEnglish ? '../main.htm' : 'eng/main.htm';
  /* "Hangul" built from char codes: this frame is read as EUC-KR, so keep the file ASCII-only. */
  var languageLabel = inEnglish ? String.fromCharCode(0xD55C, 0xAD6D, 0xC5B4) : 'English';
  var languageTitle = inEnglish ? 'Switch to Korean' : 'Switch to English';
  var resolutionLabels = { '1024': '1024', '1440': '1440', 'full': 'Full screen' };
  var state = { game: null, page: null };
  var resolutionButton;
  var GAP = 12, BUTTON_HEIGHT = 24, NAV_BOTTOM = 5;

  /* Stack the buttons right above the HOME / DISPEL / COLOSSEUM bar, with the same gap between all of them. */
  function layout() {
    var nav = document.getElementById('game-header-nav');
    var language = document.getElementById('site-language-button');
    var resolution = document.getElementById('site-resolution-button');
    if (!language || !resolution) return;
    var navShown = nav && getComputedStyle(nav).display !== 'none';
    var below = NAV_BOTTOM + (navShown ? nav.offsetHeight + GAP : 0);
    resolution.style.bottom = below + 'px';
    language.style.bottom = (below + BUTTON_HEIGHT + GAP) + 'px';
  }

  var style = document.createElement('style');
  style.textContent =
    '.site-control{position:fixed;right:12px;z-index:10000;box-sizing:border-box;min-width:110px;height:24px;padding:3px 8px;' +
    'border:1px solid #6b6d44;border-radius:3px;background:#001f27;color:#d6d68f;font:bold 14px Arial,sans-serif;white-space:nowrap;' +
    'text-align:center;cursor:pointer;display:flex;align-items:center;justify-content:center;line-height:1}' +
    '.site-control:hover,.site-control:focus{background:#0b3441;color:#f2f2b0}' +
    '#site-language-button{bottom:67px}#site-resolution-button{bottom:37px}';
  document.head.appendChild(style);

  window.addEventListener('message', function (event) {
    if (event.source !== parent || !event.data) return;
    if (event.data.type === 'abalonet-header-state') {
      state.game = event.data.game;
      state.page = event.data.page;
      setTimeout(layout, 0);
    } else if (event.data.type === 'abalonet-resolution-state' && resolutionLabels[event.data.value] && resolutionButton) {
      resolutionButton.textContent = 'Resolution: ' + resolutionLabels[event.data.value];
    }
  });

  document.addEventListener('DOMContentLoaded', function () {
    var languageButton = document.createElement('button');
    languageButton.type = 'button';
    languageButton.id = 'site-language-button';
    languageButton.className = 'site-control';
    languageButton.textContent = languageLabel;
    languageButton.title = languageTitle;
    languageButton.addEventListener('click', function () {
      var url = target;
      if (state.game && state.game.page) {
        url += '?page=' + encodeURIComponent(state.game.page) + (state.game.sub ? '&sub=' + encodeURIComponent(state.game.sub) : '');
      } else if (/^(news|games|about|support|link[012])\.htm$/.test(state.page || '')) {
        var hash = '';
        try { hash = parent.frames['detail'].location.hash; } catch (e) { /* Use the page without its anchor. */ }
        url += '?page=' + encodeURIComponent(state.page) + hash;
      }
      parent.location.href = url;
    });

    resolutionButton = document.createElement('button');
    resolutionButton.type = 'button';
    resolutionButton.id = 'site-resolution-button';
    resolutionButton.className = 'site-control';
    resolutionButton.textContent = 'Resolution: 1440';
    resolutionButton.title = 'Change the page width';
    resolutionButton.addEventListener('click', function () {
      parent.postMessage({ type: 'abalonet-resolution', action: 'next' }, '*');
    });

    document.body.appendChild(languageButton);
    document.body.appendChild(resolutionButton);
    layout();
    setTimeout(layout, 300);
    parent.postMessage({ type: 'abalonet-resolution', action: 'ready' }, '*');
  });
}());
