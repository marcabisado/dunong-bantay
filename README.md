# Dunong Bantay

Libreng gabay laban sa scam para sa Pilipino, sa Taglish at English. Live at https://bantay.dunong.org

- `tools/guides.py` — text of the Taglish guide pages (`/gabay/<slug>`)
- `tools/guides_en.py` — English versions (same slugs, served at `/en/guides/<slug>`)
- `tools/build.py` — rebuilds all HTML pages, sitemap and manifest: `python3 tools/build.py`
- `tools/help.py` — "Na-scam ako" step-by-step help by situation (`/na-scam-ako`, `/en/scammed`) and shared contacts
- `tools/directory.py` — the "Saan magre-report" hotline directory (`/saan-magreport`, `/en/report`)
- `tools/papeles.py` — "Papeles nang walang fixer" checklists, both languages (`/papeles/`, `/en/papers/`), with `papeles.css` and `papeles.js`; saved offline by `sw.js`
- `header.css` + `header()` in `tools/build.py` — the one header used on every page

The scam checker and the AI video checker were removed in December 2026; the site now has the guides, the "Na-scam ako" step-by-step help and the reporting directory. Contact details were last checked December 11, 2026.

Made by Dunong.
