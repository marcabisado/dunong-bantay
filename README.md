# Dunong Bantay

Libreng scam checker para sa Pilipino — "Totoo ba 'to?" Live at https://bantay.dunong.org

- `rules.js` — the scam patterns and link checks (edit this to add new scams)
- `app.js`, `style.css` — the checker page
- `tools/guides.py` — text of the Taglish guide pages
- `tools/guides_en.py` — English versions of the guides (same slugs, served at `/en/guides/<slug>`)
- `tools/build.py` — rebuilds all HTML pages, sitemap and manifest: `python3 tools/build.py`
- `header.css` + `header()` in `tools/build.py` — the one header used on every page, including `/ai-video/` (the build copies it into those pages)
- `worker/` — Cloudflare Worker for the AI Video Checker's automatic AI rating (setup in `worker/README.md`)
- `ai-video/` — the AI Video Checker (own navy theme; Taglish at `/ai-video/`, English at `/ai-video/en/`)
- English pages live under `/en/`; `rules.js` has an `EN` table with the English text of every reason
- `tools/test.js` — sample messages to check after changing rules: `node tools/test.js`

Made by Dunong.
