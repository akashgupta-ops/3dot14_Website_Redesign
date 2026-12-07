# 3dot14 website: context for Claude Code

## Working rules (from Prakhar)
- **Change only what is asked.** Small front-end tweaks, not redesigns. Confirm before redesigning, restructuring or replacing anything.
- Keep the existing design and **all existing animations** unless told otherwise.
- After each change, say exactly what changed (file and section).

## What this is
The 3dot14 marketing site (programmatic mobile DSP "Radian"; markets India, SEA, MENA, LATAM).

- Plain static HTML: five self-contained pages, each with inline CSS and JS, and no build step. Open `index.html` in a browser.
- **Pages:** `index.html` (home), `advertisers.html`, `retargeting.html`, `ctv.html`, `case-gojek.html`.
- **Assets:** `logos/` (SVG/WebP), `images/` (`jakarta-day.webp`, `jakarta-night.webp`).

## Branches
- `design-v2`: **the working branch.** It holds the uploaded v2 design plus the two approved changes below.
- `astro-site`: a separate Astro rebuild, kept only to pick ideas from. Don't merge it.
- `main`: the original v1 pages.

## Changes already made on design-v2
1. **Fonts:** Moloco's pairing. Headlines use PP Kyoto (`--display`), and text and labels use PP Mori. Both are Pangram Pangram fonts that need a paid web licence. Until the files are in `fonts/`, the free stand-ins are Bitter and Hanken Grotesk (Google Fonts). Canvas text uses `"PP Mori", "Hanken Grotesk", sans-serif`. See `fonts/README.md`.
2. **Full-width image:** `index.html` has a full-bleed band (`<figure class="bleed">`) between the hero and the Platform section ("Fig. 02"). It's edge to edge with no rounded corners, uses `images/jakarta-day.webp`, and its height is `clamp(300px,44vw,680px)` with `object-position: 62% 64%`.

3. **Glass Orbit theme** (approved combination B6 · S6 · C5 · M8 · N2 · A6 · AC2): press-offset buttons, hairline switches, editorial cards, chamfer widget frames, outline-and-ports canvas nodes, and a blue film-grain aura that follows the mouse. The shared CSS/JS is inlined in every page between `<!-- glass-orbit theme: start/end -->` and `<!-- glass-orbit aura: start/end -->`; edit `tools/site-build/theme-head.html` / `theme-body.html` and re-run `python3 tools/site-build/inject_theme.py *.html` from the repo root. Page-specific tweaks live in each page's `<style id="go-page">`. All original animations are kept.
4. **Pointer:** dot + ring custom pointer (part of the shared theme; mouse/trackpad only, text fields keep the text cursor).
5. **CTV hero image:** `ctv.html` hero shows `images/ctv-hero.webp` (chamfer-clipped). The interactive living-room TV demo (`#roomW`) is hidden with `hidden`, not deleted, so it can be restored or moved.
6. **20 new pages** generated from the advertisers.html shell with `tools/site-build/gen_pages.py` (content in `pages_content.py`). Copy is draft.

## Open question
The v2 design has no day/night theme, so the night image (`images/jakarta-night.webp`) isn't used yet. Ask before adding a theme toggle.

## Checks after each change
- Pages open without console errors.
- Inline scripts still parse.
- No horizontal scroll at 390px.
