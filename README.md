# Dispel Museum

A Polish-first static home for six restored Dispel websites, available in Polish, English and Korean. Each archive is stored independently under `archives/`; the museum catalogue, viewer and news page use `index.html`, `viewer.html`, `news.html`, `app.js` and `style.css`.

## Local preview

From this directory, run `python3 scripts/serve.py 8768` and open `http://127.0.0.1:8768/`. The script serves the folder with caching disabled, so edits show up on reload. Plain `python3 -m http.server 8000` also works, but the browser may keep old files. A web server is needed for the viewer to track navigation reliably. The site uses relative paths so it can be served from a GitHub Pages project subdirectory; `.nojekyll` keeps Pages from filtering archive files.

Every page loads its scripts and styles with a version, such as `style.css?v=N`. After editing a file, bump `N` in each page affected by the change so browsers fetch the new version.

## Pages

- `index.html` - the Dispel Museum window: the site catalogue (search and filters), a separator, then an icon that opens the Blog.
- `viewer.html?site=ID` - a sub-site: browser window with a site picker, plus the "Informacje o stronie" (About) and "Zawartość strony" (Site content) windows. Theatre mode hides the title bar and side windows.
- `news.html` - News, shown as a Notepad window. Posts are plain HTML in `news.html`, newest first, separated by `<hr class="post-sep">`. Wrap each language in `lang-pl`, `lang-en` and `lang-ko` spans; the first "Hello World" post lives in `app.js` (`newsPostBody`).
- `files.html` - Files: patches, tools and extras to download, with lost files greyed out. The list is `assets/files.json`: add an entry by hand, then run `python3 scripts/build-files.py` to fill in size and checksum. Files that belong to an archived site stay in its folder; others are in `files/`. `?file=ID` opens one file, `?folder=ID` one folder. Code: `files.js`; it reuses the Gallery's window styles.
- `blog.html` (`?page=1` for the Blog alone, without the desktop; opened by the glyph on the right of its menu bar) - Blog: illustrated posts with redrawn dungeon maps, in Polish, English and Korean (`blog-languages.js`). Maps are listed in `scripts/build-maps.py`, which traces the source images and writes `blog-maps-data.js` and the posts between the `maps:start` / `maps:end` markers in `blog.html`; run it after a change and do not edit those by hand. Symbols and drawing are in `blog-maps.js`, styles in `blog.css`; follow `docs/blog-map-style-guide.md`. The Zbrojownia section is built by `scripts/build-armoury.py /path/to/Dispel` from the archived fan-site names, with stats, locations and pictures (`scripts/import-item-icons.py`) from the game files. The Czary section is built the same way by `scripts/build-spells.py /path/to/Dispel`, and Bestiariusz by `scripts/build-bestiary.py /path/to/Dispel` with animations from `scripts/import-monster-animations.py`. Zadania is built by `scripts/build-quests.py` (same four folders as below) from the hand-written `scripts/quests.py`, with rewards read from the event scripts. Handel i umiejętności is built by `scripts/build-trade.py` (same four folders) straight from the shop file, the dialogs and the event scripts. Komendy is built by `scripts/build-commands.py /path/to/Dispel /path/to/2001-patch-files /path/to/fan-patch/_Data /path/to/CD-version` (`-v` prints the events). The search box in the section menu is `blog-search.js`: it indexes the page itself, so new sections made of `.post` tables or `.cmd-list` lists are found without extra work. In the English version of the site, `blog-english.js` shows the English names of monsters, items and spells from `blog-names.js`; that list and `docs/research/english-names.md` are written by `scripts/build-english-names.py /path/to/CD-version /path/to/2001-patch-files`. The ASCII logo at the top is drawn by `scripts/build-logo.py TITLE.png` from the first frame of the game's `Menu/Title.spr`, between the `logo:start` / `logo:end` markers.
- `fixes.html` - Game fixes: problems in the original game (`Dispel.exe` PL 1.41), each with its cause, fix, files and exact place to change. Entries are in `fixes-data.js`, drawing in `fixes.js`; follow `docs/game-fixes-guide.md`. `fixes-local.js` holds entries on hold; it is git-ignored and must not be published.

The taskbar on every page lists the Dispel Museum and News tabs. "Plik systemowy" (System file) appears only in sub-sites.

## Look and settings

- Start menu: **Appearance** with Archiwalny (`archival` in the code), Win-98 and Win-XP, plus a **Tapeta** (wallpaper) switch. Defaults for new visitors: Win-98, wallpaper off, CRT off.
- Wallpapers: Win-98 and Win-XP use `assets/wallpaper-win98.jpg` and `assets/wallpaper-xp.jpg`.
- Language buttons (PL, EN, KO) are in the taskbar. UI strings are in the `tr` object in `app.js` (`tr.ko` falls back to English for missing keys). Site descriptions, notes and source text for Korean are in `koText`.
- Choices are saved in the browser's local storage (`dispel-museum-theme`, `dispel-museum-wallpaper`, `dispel-museum-language`, `dispel-museum-crt-mode`, and the pop-up and link settings). Clear them in the browser's developer tools to see the defaults.
- Win-98 and Win-XP live in `style.css`, using `html[data-theme=win98|xp]` selectors. Windows share frame, title bar and shadow rules per theme.
- Archiwalny is a plain website look: `archive.css` replaces `style.css` (`theme.js` swaps them in `<head>`), and `site-bar.js` adds its top bar and page headings. Dark mode covers every page there. A new page needs all three files.

## Collection maintenance

The `sites`, `sourceInfo`, `koText` and `origAddr` data in `app.js` contain exhibit data: name, icon, official language, date, creator, original address and per-language text. Site icons are in `assets/`. Each archive retains its own relative file hierarchy. Record source revisions and changes in `docs/research/source-inventory.md` and `docs/integration-changes.md`. Preserve the separately maintained originals. The correction contact is not configured yet.

### Site content tree

The "Zawartość strony" tree comes from `assets/site-tree.json`, which is generated by `scripts/build-tree.py`. Re-run `python3 scripts/build-tree.py` after changing an archive or the script. Most sites are crawled from their entry page by following links; Abalon Studio and Abalon · Early Archive use hand-written trees in the script (`CURATED`). The script also holds per-site tweaks: hidden "other pages" groups, renamed entries and the Dispel at E2 2001 story pages. Do not edit the JSON by hand if you can rebuild it.

Historical content includes original links, third-party destinations, popups and files that were already missing from the restorations. See exhibit notes and the integration documentation for known gaps. The Abalon viewer tracks its supported main and nested game-content routes; unusual historical links and popups should be checked when editing an archive.
