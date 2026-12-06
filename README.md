# Lal Hussain, portfolio

Multipage static site for https://huxyn.netlify.app. Cybersecurity and web development focus.

## Structure
- `tools/build.py` generates every HTML page from shared templates.
- `assets/css/style.css`, `assets/js/main.js` hold all styling and behaviour.
- `sitemap.xml`, `robots.txt`, JSON-LD and Open Graph tags cover SEO.
- `_headers` sets security headers and caching on Netlify.

## Build
    python3 tools/build.py

Then deploy the repo root to Netlify (publish directory `.`).

## UX notes
- Jakob's law: logo left and home link, top nav, footer links, breadcrumbs.
- Hick's law: four nav links and one call to action per page.
- Fitts's law: 48px minimum targets, large primary buttons, full-card links.
- Proximity: related items grouped in cards, wider gaps between groups.
- Nielsen heuristics: current-page marker, form status, plain wording, theme toggle and skip link,
  consistent components, inline validation, recognisable breadcrumbs, a helpful 404 page.
