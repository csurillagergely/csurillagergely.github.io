# Gergely Csurilla — academic website

The website is in `docs/`. Open `docs/index.html` in a browser to preview it locally.

For GitHub Pages, select **Deploy from a branch**, **main**, **/docs** in the repository’s Pages settings. Saving changes to this directory on the publishing branch updates the site.

Edit the introduction in each language's `index.html` and ongoing projects in its `current-work.html`. Edit the shared bibliography in `content/publications.json`, then run `python3 scripts/render-publications.py`. The optional numeric `featured` field sets the order on both homepages. The initial bibliography contains all 78 records returned by MTMT for author 10059514 on 1 December 2026. Both CV pages display the matching PDF from `docs/assets/`. All four pages share `docs/assets/site.css`.

The root pages are English. Their Hungarian counterparts live in `docs/hu/`. Keep the language switches paired when adding a page.

On the Mac, double-click `Enable-CV-sync.command` once to copy updated English and Hungarian CVs from the adjacent CV project every minute. Commit and push the changed PDFs to publish them. To copy them immediately, run `sh scripts/sync-cv.sh`.
