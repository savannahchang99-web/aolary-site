# Aolary independent site (server-ready)

Static site: HTML + CSS + a little JS. Upload the whole folder to any
static host (or the document root of the new server + domain) as-is.

- Palette (final, 2026-12-06 17:04): base #10497D, accent #0A5BFF,
  dark #17365D, ink #081220, cyan #22B8D8, ice #6FE6FE, mist #D9E1EA.
  No orange anywhere.
- Rebuild: `python3 ~/workspace/business/aolary-site-build/build.py`
  (regenerates every page; images are resized from the real product
  photos, never re-drawn).
- Before the domain is bought, the canonical base in sitemap.xml is
  the GitHub Pages URL — update BASE_URL in build.py and rebuild
  after the domain goes live.
- GitHub Pages preview is built from this folder with images inlined
  as data URIs (see build_preview.py) because the GitHub connector
  only accepts UTF-8 text files, not binary images.
