# Game fixes: guide

How `fixes.html` works and how to add or change an entry.

## Base version

- Every fix is described for the original game: `Dispel.exe` PL 1.44 (679,936 bytes) and its data files.
- Do not name other, unannounced projects in public files. `dispel-extractor` may be named.
- State only what was checked in the PL 1.44 files. A result from any other build does not count as tested.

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
| `id` | Number. Never reuse or renumber: `fixes.html#fix-8` is a permanent link. 4, 6, 7 and 11 are retired |
| `cat` | A category id from `FIX_CATEGORIES`. Empty categories are hidden |
| `status` | `tested`, `partial`, `untested` or `reference` |
| `optional` | `true` adds the "Optional" badge |
| `title`, `summary` | Shown at the top |
| `problem`, `cause` | What goes wrong and why; `cause` may be left out |
| `fix` | What to change. Start with "Proposed, not built yet." until changed files exist |
| `code` | `{ caption, text }`: excerpt, old and new lines, or byte changes. Every fix has one. For a table of many changes show one example. When exe code is not written yet, give a short outline and say so in the caption |
| `files` | Game files to change, with their folder |
| `table` | `{ caption, cols, rows }`: long lists, shown collapsed under Files |
| `verified`, `limits` | What was checked, and what was not |
| `credit` | Who found or made it |

## Rules

- **Exact place:** a data-file fix gives the file and the record, row, line or byte to change. Put long lists in `table`.
- **File names in full:** write `ExtraInGame/Extmap1.ref`, not "24 .ref files". The shared-file warning reads the names from `files`.
- **Shared files:** when two fixes name the same file, both show a red warning with links to each other. It is automatic. `reference` and on-hold entries are left out.
- **Status:** use `tested` only after the fix was seen working in PL 1.44.

## Entries on hold

- They have letters instead of numbers (A-D), the status `parked`, and appear greyed out at the end of the list.
- They live in `fixes-local.js`, which `fixes.js` loads only when the page is opened from `localhost`, `127.0.0.1` or directly from disk. Visitors of the published site do not see them.
- The file is listed in `.gitignore`. When publishing by copying the folder, leave it out.

## Page layout

- **Left:** the category menu, closed by default and showing the current category, then the list of fixes. Choosing a category closes the menu.
- **Right:** the selected entry.
- **Narrow screens:** the two parts are stacked.

## Current state

- 20 public entries: 19 fixes and one reference entry (0).
- No fix has been tested in PL 1.44 yet.
- Changed files are prepared for 12, 19 and 20. The others are proposals.
- Files shared by several fixes: `Dispel.exe` (2, 8, 10, 13, 21), `Map.ini` (1, 9), `MiscItem.db` (5, 14), `EventItem.db` (14, 23), `Extdun13.ref` (12, 18), `Extmap1.ref` (12, 17), `Extmap3.ref` (12, 19).
