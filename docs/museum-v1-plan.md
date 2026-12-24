# Dispel Museum: version 1 integration plan

## Goal and scope

Create a public, Polish-first site for the wider Dispel encyclopedia. The first release completes the museum and introduces future encyclopedia, news, information and download sections as forthcoming. The six restored websites listed in [the source inventory](research/source-inventory.md) form the launch collection. Their existing public versions remain available.

Provide complete Polish and English museum interface and exhibit descriptions, preserve existing archive translations, and allow for more interface languages later. Polish is the first-visit default; remember the visitor's choice. The overall project name and contact email remain open. Add the corrections contact in the footer when supplied.

## Integration

1. Select and record the exact tracked source revision of each archive, comparing local changes and deployment state before importing. Preserve the source repositories and their untracked files. Do not include untracked material without assessing it individually.
2. Copy each selected archive into a separate museum-owned directory, retaining its relative paths, filenames, encodings, scripts and existing translations. Record provenance, original addresses, source versions, known gaps and any integration changes in exhibit data.
3. Check existing links between the six sites; where a destination is unambiguous, route it to the museum copy and document the change. Preserve external and unavailable historical links with context rather than representing them as working local content.
4. Build a catalogue and individual exhibits from structured, bilingual data. Include site type, language, creator, dates, original address, source and restoration notes where known; distinguish unknown from unresearched. Support browsing all sites, filtering by origin and other verified attributes, and searching catalogue and exhibit text.
5. Build a CRT-inspired viewer around each site, with museum navigation, an effects toggle and a direct-page link. Support stable links to individual archived pages and their queries. Retain existing site navigation and offer direct browsing if a page cannot work reliably in the viewer.
6. Make the museum usable on mobile, including a practical way to navigate fixed-width pages. Support keyboard access and reduced motion. Keep the main site's design readable and Dispel-inspired; keep historical appearance within each archive.

## Technical investigation and acceptance

Use a static build compatible with GitHub Pages project subpaths and a future custom domain. Test the deployed-style base path locally before publishing. The exact repository and public address are not yet chosen.

The later Abalon site uses nested frames and query-driven navigation; T-TIME uses positioned content and popups; multiple sites use local storage, spaces or non-ASCII paths, and external Wayback links. The English archive retains Big5 content and has known missing assets. See the inventory for specific evidence. Prototype the viewer against these cases before finalizing its routing: frame navigation, query strings, popups and cross-site navigation may require a per-site strategy. Do not promise that a viewer URL tracks a nested page until verified.

Acceptance requires:

- All six selected archives and their restored subpages are included, with source versions and known limitations documented.
- Polish and English museum text is complete; navigation, language selection, search, filters and exhibit links work.
- Stable exhibit and individual-page links work on refresh and under a Pages-style base path; a visitor can open the archive page directly.
- Representative internal navigation, frame targets, popups, asset loading, encodings and query-dependent pages work in their intended context. External or missing dependencies are identified rather than silently treated as local successes.
- Desktop and mobile layouts, keyboard operation, reduced motion and the CRT toggle are checked in a browser.
- Changes to the imported archives are documented, and existing public sites and source repositories remain untouched.

Publish only after reviewing the completed local result and confirming deployment details.
