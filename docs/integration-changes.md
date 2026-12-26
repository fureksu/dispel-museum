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

Main windows (2026-12-26): in the Win-98 and Win-XP looks the main window of every page (class `main-window`) can be maximized (button or double-click on the title bar) and resized by its edges and corners (`window-size.js`). The size is saved per page as `dispel-museum-window-<page>`; `theme.js` applies it before the first paint. On phones it can only be maximized.

Files page (2026-12-26): `files.html`. Korean patches 1.31, 1.41 and 1.42, the Russian patch 1.01 and E2 Soft's `dispel.psd` come from the Internet Archive (`files/`); their MD5 sums match the list of the [Dispel Preservation Project](https://github.com/TypedVoid/dispel-pc-game-preservation/blob/HEAD/found-media/mirror/manifest.tsv). The programs were not run while adding them.

Official Polish patches (2026-12-26): 1.42, 1.43 and 1.44 from Dispel RPG PRV were compared with the Polish CD version, 1.41. Results are in `fixes-data.js` (`1.42PL`, `1.43PL`, `1.44PL`), and their descriptions in `assets/files.json` follow them. Two claims of Dispel RPG PRV were not confirmed: the crash when talking to Yass is fixed by 1.43, not 1.42, and 1.42 changes no names. Fix 15 now uses the official Polish greeting from 1.41 / 1.42 instead of our own translation.

Recovered from the Internet Archive (2026-12-26, addresses in [recovered-pictures.md](research/recovered-pictures.md)):

- Dispel RPG PRV: complete `download/shereg.zip` and `download/yam.zip` (the programs were missing), and the 8 original icons on `magia4.html`.
- Abalon Studio: corrected path of the Colosseum picture in both `dispel/features.htm` pages.
- E2 Soft English: popup pages `screen1`-`screen7.htm`, full-size pictures 2, 3 and 5.
- E2 Soft 2001: local popup pages `steel1`-`steel7.htm` and `cha1`-`cha6.htm` (rebuilt in the original layout), character 1 in full size, and the original "System Info" heading.
- T-TIME: promotion page `disbuy.htm`, converted to UTF-8; two of its pictures are lost.
- E2 Soft English: the menu follows E2 Soft's own Photoshop design (`dispel.psd`). Its grey background (`shared/back.jpg`, lost) is cut from that file, and the menu pictures touch again. Broken apostrophes and copyright signs are corrected.
- E2 Soft 2001: `games/games.htm` (list of E2 Soft games, saved 2001-01-23), added the same way as the two pages below.
- E2 Soft 2001: `event/beta3.htm` (Dispel Multi beta test), `company/history_2000.htm`, `company/history_2001.htm` and `games/games2001.htm` (E2 Soft site of September 2001). The pictures and menus of the last three are lost: only the content is kept, without the login form, and picture headings are text.
- T-TIME: `release/release.htm`, release list, originally in English; its title picture is lost and shown as text.
- E2 Soft 2001: `faq/faq.htm` (Dispel FAQ, saved 2001-01-27) and `shop/shop.htm` (E2 Soft shop, saved 2001-01-23), two pages from the main E2 Soft site, converted to UTF-8 with all their pictures. English translation in `language.js`. Links to other pages go to the Internet Archive. Nothing on the original Dispel site links to them; `scripts/build-tree.py` adds them to the site contents.
- T-TIME: `disbuy-english.htm`, a museum translation of the promotion page. The English T-TIME page opens it; the Chinese page opens the original.
- Popup pages whose picture is lost show the thumbnail and a museum note.
- Other recovered pictures are only in the Gallery (`scripts/import-website-recovered.py`).

Restoration gaps described by the original projects remain, including four full-size E2 Soft screenshots and the T-TIME D12 image. The historic websites may contain external links and downloads. The museum viewer tracks supported Abalon main and nested game-content routes. The English Dispel story route and refresh were checked in a browser. A gallery popup could not be verified through the available browser interface; other popup and nested routes remain unverified.

Korean patch 1.31 (2026-12-26): the patch from `files/Patch131.exe` was compared with the Korean CD version 1.00, data files record by record and `Dispel.exe` function by function. Results are in `fixes-data.js` (`1.31KO`). Polish 1.41 already contains its chests, monsters, conversation tables and event scripts. Byte 52 of a monster record is the respawn flag: note 27 of the patch changes exactly this field.

Korean patch 1.41 (2026-12-26): its data files are identical to those of 1.31. `Dispel.exe` was compared with a copy of the 1.40 program; the repair is one instruction in the weapon upgrade animation (`1.41KO`).

Korean 1.40 (2026-12-26): `Patch140.exe` is still lost, but the Dispel Colosseum CD holds the 1.40 `Dispel.exe` (`1.40KO`). It adds running with Alt, which is also in Polish 1.41. Its data files were compared with 1.00 + 1.31; differences may belong to Colosseum only. The Files page offers that program as `files/Dispel140.zip` (only `Dispel.exe`), with the CD as its source.

Korean patch 1.42 (2026-12-26): compared with 1.41 (`1.42KO`). One script and three places in `Dispel.exe` differ. The repair of jumps without a target is not in any Polish version. The package also contains the Polish patch 1.42 by mistake.
