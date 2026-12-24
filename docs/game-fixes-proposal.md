# Game fixes section: design proposal

## Purpose and status

Present fixes for Dispel as browsable museum records: explain each problem, what a fix changes, how the code works and where to find the associated files. This is the original proposal, kept for reference. The page has since been built; `docs/game-fixes-guide.md` describes how it works now.

## Visual direction

Use an application window consistent with the museum's desktop themes, rather than a plain Notepad page. A title bar identifies Game fixes; a compact menu and status bar complete the window. Keep the content area legible and avoid making the decoration compete with the records.

On wider screens, divide the window into a left navigation pane and a right detail pane. The navigation lists all issues and categories such as crashes, graphics and gameplay, with counts when records exist. Selecting an issue opens its record in the detail pane. On narrow screens, stack or otherwise adapt the navigation and detail so both remain usable without horizontal page scrolling.

The detail pane starts with a breadcrumb, issue title, short summary and a labeled status badge. Use distinct visual blocks for the problem and the fix. Present code in a contrasting, scrollable monospace panel and related files as recognizable file rows with clear links. Icons can help identify categories, but labels must carry their meaning.

The concept also proposes Overview, Code and Files tabs. Overview gives the issue and fix at a glance; Code explains the relevant change; Files lists the related downloads and source. If a record is short, these may instead be linked sections on one page, provided each remains easy to find. The sample title, code, counts and download in the concept are illustrative only.

## Record content

For each issue, collect the following where known:

- Title, category, concise summary and status; identify unverified or incomplete work accurately.
- Symptoms, circumstances and affected game versions.
- Fix description, expected result and any limitations or verification performed.
- Code explanation, with relevant excerpts or links to source and enough context to understand them.
- Related files, their purpose, version or compatibility, provenance and download links when available.
- Sources and credits where applicable.

Do not invent details, claim a fix is tested, or offer a file as a working download without evidence. Indicate missing information clearly. Distinguish source code, patches and other files by purpose.

## Integration and accessibility

Provide entry points from the desktop and Start menu. Preserve the museum's Classic, Win-98 and Win-XP appearance choices and Polish, English and Korean language selection. Give each record a stable, shareable URL that works under a project subpath. Provide a useful empty state until records exist.

Support keyboard navigation, visible focus, semantic headings and controls, readable contrast and responsive layouts. Status must be expressed in text as well as color. Code should be selectable and long lines should scroll within the code panel.

## Implementation checks

- Populate the library only with supplied or independently verified records and files; check each link and compatibility claim.
- Check category selection, issue navigation, tabs or section links, direct URLs and refresh, including a project subpath.
- Check all three languages and themes, empty and populated states, keyboard use and narrow and wide layouts.
- Confirm downloads resolve to the intended files and identify their source and limitations.

## Open decisions

The actual issues, their evidence and files still need to be identified. The final categories, status vocabulary, tab behavior and whether downloads are hosted locally depend on that material. The visual direction awaits review before implementation.
