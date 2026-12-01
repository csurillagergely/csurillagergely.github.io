"""Rebuild the four static publication lists from the shared bibliography."""
from html import escape
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
records = json.loads((root / "content/publications.json").read_text())
groups = {
    "articles": ("Journal articles", "Folyóiratcikkek"),
    "chapters": ("Book chapters", "Könyvfejezetek"),
    "books": ("Edited volumes", "Szerkesztett kötetek"),
    "thesis": ("Doctoral thesis", "Doktori értekezés"),
    "preprint": ("Preprints", "Preprintek"),
    "public": ("Public writing", "Ismeretterjesztő írások"),
    "conference": ("Conference papers and abstracts", "Konferencia-előadások és absztraktok"),
}


def article(record):
    r = {key: escape(str(value)) for key, value in record.items()}
    byline = r["authors"] + "<br>" if r["authors"] else ""
    return f'''<article class="paper">
    <time>{r["year"]}</time>
    <div><h3><a href="{r["url"]}">{r["title"]}</a></h3>
    <p class="meta">{byline}<em>{r["venue"]}</em></p></div>
</article>'''


def update(path, markup):
    before, remaining = path.read_text().split("<!-- publications:start -->")
    _, after = remaining.split("<!-- publications:end -->")
    path.write_text(before + "<!-- publications:start -->\n" + markup +
                    "\n<!-- publications:end -->" + after)


for lang, directory in enumerate([root / "docs", root / "docs/hu"]):
    sections = []
    links = []
    for group, labels in groups.items():
        rows = [r for r in records if r["group"] == group]
        if not rows:
            continue
        label = labels[lang]
        links.append(f'<a href="#{group}">{label}</a>')
        articles = "\n".join(article(r) for r in sorted(rows, key=lambda r: -r["year"]))
        sections.append(f'<section id="{group}"><h2 class="pub-heading">{label}</h2>\n{articles}</section>')
    update(directory / "publications.html", '<div class="pub-links">' + " · ".join(links) +
           '</div>\n' + "\n".join(sections))
    selected = sorted((r for r in records if "featured" in r), key=lambda r: r["featured"])
    update(directory / "index.html", "\n".join(article(r) for r in selected))
