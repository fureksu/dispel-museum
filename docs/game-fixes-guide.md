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
| `fixes-local.js` | Entries on hold; git-ignored, may be missing |

After a change, bump the matching `?v=N` in `fixes.html`.

## Entry fields

Text is English. Every line break (`\n`) starts a new paragraph.

| Field | Content |
|---|---|
| `id` | Number. Never reuse or renumber: `fixes.html#fix-8` is a permanent link. 4, 6, 7 and 11 are retired. Official patches use their version instead, such as `"1.42PL"`, and come first; `"PRV"` (the pentagram fix from RPG.PRV) `"2.03"` (the fan patch) `"1.45PL"` (the community exe, formerly 0; `#fix-0` still opens it) `"1.31KO"`, `"1.40KO"`, `"1.41KO"` and `"1.42KO"` (official Korean patches, each compared with the version before it) follow them |
| `doc` | Optional. Path of a text file on this site, shown in its own box, such as `docs/documentation1.txt` (Korean 1.42 and Polish 1.44 compared; used by both entries) |
| `cat` | A category id from `FIX_CATEGORIES`. Empty categories are hidden |
| `status` | `tested`, `tested144` (seen working in PL 1.44), `partial`, `untested` or `reference` |
| `optional` | `true` adds the "Optional" badge |
| `title`, `summary` | Shown at the top |
| `warning` | Optional. One short text, or a list of texts, each in a red box above the problem. A text can also be `{ text, link }`: `link` is a button that scrolls to the code of the same entry |
| `problem`, `cause` | What goes wrong and why; `cause` may be left out |
| `fix` | What to change. Start with "Proposed, not built yet." until changed files exist |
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

- 45 public entries: 32 fixes and thirteen reference entries (1.42PL, 1.43PL, 1.44PL, PRV, 2.03, 1.45PL, 1.31KO, 1.40KO, 1.41KO, 1.42KO, 1.01RU, 1.42ES, 1.42TW).
- No fix has been tested in PL 1.41 itself. Tested in 1.44: 1, 5, 8, 9, 10, 14, 16-20, 22-25, 27, 28, 30, 31, 34, 35. Partly: 21, 26, 32, 33 and part 1 of PRV.
- Changed files are prepared for 12, 19 and 20. The others are proposals.
- Files shared by several fixes: the page finds them itself, see Rules.

## Links from the Blog

- `scripts/fix-links.py` adds the "(poprawka #N)" links to `blog.html` and greys out the quest items known only from the fan patch 2.03. Run it after any other script that writes the Blog; the list of rows is at its top.
- The Blog keeps describing the original game: a link never says where the restored thing is. That goes into `spoiler`.
