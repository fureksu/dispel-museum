# Game fixes: guide

How `fixes.html` works and how to add or change an entry.

## Base version

- Every fix is described for the original game: `Dispel.exe` PL 1.41 (679,936 bytes) and its data files.
- Do not name other, unannounced projects in public files. `dispel-extractor` may be named.
- State only what was checked in the PL 1.41 files. A fix seen working in version 1.44 gets the status `tested144`; name the version in `verified`.

## Files

| File | Purpose |
|---|---|
| `fixes.html` | Window and script tags |
| `fixes-data.js` | Categories, statuses and all public entries |
| `fixes.js` | Draws the page; interface texts in PL, EN and KO |
| `style.css` | Styles, all starting with `.fix-` or `.st-` |
| `version-data.js` | Second tab, "Our version" (`fixes.html#version`): how our version was made, sources, included fixes. All texts in the six languages of the game (`pl`, `en`, `ko`, `es`, `zh`, `ru`), chosen in the status bar at the bottom of the window: `#version-es` opens Spanish, plain `#version` follows the site language. Group names for the new languages are in `FIX_CATEGORIES`. List a fix there only when it is really in our version. The block `kind: "fixes"` holds one closed box for each group; every number needs a one-line explanation in the six languages, without the place of a thing. A new fix goes there too, either in its group or in "Not in our version" |
| `fixes-local.js` | Entries on hold; git-ignored, may be missing |

After a change, bump the matching `?v=N` in `fixes.html`.

## Entry fields

Text is English. Every line break (`\n`) starts a new paragraph.

| Field | Content |
|---|---|
| `id` | Number: 100s program, 200s quests and events, 300s maps and places, 400s texts, 500s optional quest and loot changes; inside a hundred, fixes to the same file stand together. A new fix takes the next free number of its hundred. Never reuse or renumber: `fixes.html#fix-103` is a permanent link. The numbers used before 28 December 2026 (1-37) are in `FIX_OLD` in `fixes-data.js`; `#fix-8` still opens 103. Official patches use their version instead, such as `"1.42PL"`, and come first; `"PRV"` (the pentagram fix from RPG.PRV) `"2.03"` (the fan patch) `"1.45PL"` (the community exe, formerly 0; `#fix-0` still opens it) `"1.31KO"`, `"1.40KO"`, `"1.41KO"` and `"1.42KO"` (official Korean patches, each compared with the version before it) follow them |
| `doc` | Optional. Path of a text file on this site, shown in its own box, such as `docs/documentation1.txt` (Korean 1.42 and Polish 1.44 compared; used by both entries) |
| `cat` | A category id from `FIX_CATEGORIES`. Empty categories are hidden. Each category must stand together in the file and in number order, because the list draws a heading wherever it changes. `optional` holds changes to quests, loot and chests that are a matter of opinion; they get `optional: true` |
| `status` | `tested`, `tested144` (seen working in PL 1.44), `partial`, `untested` or `reference` |
| `optional` | `true` adds the "Optional" badge; only for category `optional` |
| `improvement` | `true` adds the "Improvement" badge: a change that is not a repair of a fault |
| `title`, `summary` | Shown at the top |
| `warning` | Optional. One short text, or a list of texts, each in a red box above the problem. A text can also be `{ text, link }`: `link` is a button that scrolls to the code of the same entry |
| `problem`, `cause` | What goes wrong and why; `cause` may be left out |
| `fix` | What to change. Start with "Proposed, not built yet." until changed files exist |
| `image` | Optional. `{ src, width, height, caption }` or a list: pictures below the fix, kept in `assets/version/` |
| `spoiler` | Optional. Where to find an item, one line each. Hidden until the reader opens it; keep places out of the other texts, and let the Blog link here |
| `code` | `{ caption, text }`: excerpt, old and new lines, or byte changes. Every fix has one. For a table of many changes show one example. When exe code is not written yet, give a short outline and say so in the caption |
| `files` | Game files to change, with their folder |
| `table` | `{ caption, cols, rows, open }`, or a list of them: long lists under Files, collapsed unless `open` is true |
| `verified`, `limits` | What was checked, and what was not |
| `install` | Optional. List of installation steps, shown numbered below the fix; `https://` addresses and `[text](page)` become links |
| `credit` | Who found or made it |

## Rules

- **Exact place:** a data-file fix gives the file and the record, row, line or byte to change. Put long lists in `table`.
- **File names in full:** write `ExtraInGame/Extmap1.ref`, not "24 .ref files". The shared-file warning reads the names from `files`.
- **Shared files:** when two fixes name the same file, both show a red warning with links to each other. It is automatic. `reference` and on-hold entries are left out.
- **Status:** use `tested` only after the fix was seen working in PL 1.41, `tested144` after it was seen working in PL 1.44.

## Entries on hold

- They have letters instead of numbers (A-D), the status `parked`, and appear greyed out at the end of the list.
- They live in `fixes-local.js`, which `fixes.js` loads only when the page is opened from `localhost`, `127.0.0.1` or directly from disk. Visitors of the published site do not see them.
- The file is listed in `.gitignore`. When publishing by copying the folder, leave it out.

## Page layout

- **Left:** the category menu, closed by default and showing the current category, then the list of fixes. Choosing a category closes the menu.
- **Right:** the selected entry.
- **Narrow screens:** the two parts are stacked.

## Current state

- 54 public entries: 41 fixes and thirteen reference entries (1.42PL, 1.43PL, 1.44PL, PRV, 2.03, 1.45PL, 1.31KO, 1.40KO, 1.41KO, 1.42KO, 1.01RU, 1.42ES, 1.42TW).
- No fix has been tested in PL 1.41 itself. Tested in 1.44: 101, 103, 104, 106, 107, 108, 109, 110, 111, 112, 114, 115, 116, 201, 202, 203, 204, 301, 302, 303, 304, 305, 306, 401, 402, 403, 404, 406, 408, 410, 503, 504, 505. Partly: 102, 407, 409, 502 and part 1 of PRV.
- Changed files are prepared for 305, 408 and 501. The others are proposals.
- Files shared by several fixes: the page finds them itself, see Rules.

## Links from the Blog

- `scripts/fix-links.py` adds the "(poprawka #N)" links to `blog.html` and greys out the quest items known only from the fan patch 2.03. Run it after any other script that writes the Blog; the list of rows is at its top.
- The Blog keeps describing the original game: a link never says where the restored thing is. That goes into `spoiler`.
