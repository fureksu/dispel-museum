# Archive integration changes

Imported tracked Git snapshots identified in [the source inventory](research/source-inventory.md), preserving the separate archive directories. The source repositories and untracked files were not changed. On 2026-11-11, each snapshot commit matched its public GitHub repository HEAD, and all six public entry pages returned HTTP 200. This does not verify that every deployed asset matches the repository.

Museum-copy changes:

- In `archives/abalonet/link0.htm` and `archives/abalonet/eng/link0.htm`, links to the public Dispel RPG PRV restoration point to its local museum copy.
- In `archives/abalon-old/game_sub3.htm`, `kisa01.html` and `kisa02.html`, cross-archive character images point to the corresponding local Abalon copy.

Later museum changes (2026-11):

- Removed the 14 empty `deleteme.html` placeholder pages from `archives/prv/`.
- Removed the spam page `archives/e2/story of dispel 1/story of dispel_files/Untitled.htm` (Thai gambling text). Nothing linked to it.
- The viewer injects one style into archived pages that moves the E2 language button (`#language-switch`, `.language-control`) to the top right. The archived E2 home page itself is unchanged.
- The Abalon · Early Archive page is shown 20% larger in the viewer (`zoom-120`).
- Abalon Studio: the language and resolution links were removed from the bottom of the left menu frames (`f_left.htm` and the four `right_frame.htm` pages, English and Korean). They are now two buttons at the top right of the header frame, styled like the Language / Appearance buttons of Abalon · Early Archive. They are added by `archives/abalonet/header-controls.js`, loaded from both `f_top.htm` files; the `main.htm` pages accept the resolution message from the header frame.
- Added `news.html`, the Korean interface language, the site content tree (`assets/site-tree.json`, `scripts/build-tree.py`), per-site icons in `assets/`, and the Classic, Win-98 and Win-XP window styles.

Restoration gaps described by the original projects remain, including missing English archive popup pages and the T-TIME D12 image. The historic websites may contain external links and downloads. The museum viewer tracks supported Abalon main and nested game-content routes. The English Dispel story route and refresh were checked in a browser. A gallery popup could not be verified through the available browser interface; other popup and nested routes remain unverified.
