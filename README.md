# Gergely Csurilla — academic website

The website is in `docs/`. Open `docs/index.html` in a browser to preview it locally.

For GitHub Pages, select **Deploy from a branch**, **main**, **/docs** in the repository’s Pages settings. Saving changes to this directory on the publishing branch updates the site.

Edit the introduction and selected papers in `docs/index.html`, the publication list in `docs/publications.html`, and ongoing projects in `docs/current-work.html`. Replace `docs/assets/Csurilla-CV.pdf` to update the CV at its permanent relative URL. All four pages share `docs/assets/site.css`.

The root pages are English. Their Hungarian counterparts live in `docs/hu/`. Keep the language switches paired when adding a page.

On the Mac, double-click `Enable-CV-sync.command` once to copy updated English and Hungarian CVs from the adjacent CV project every minute. Commit and push the changed PDFs to publish them. To copy them immediately, run `sh scripts/sync-cv.sh`.
