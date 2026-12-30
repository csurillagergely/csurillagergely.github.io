"""Rebuild the four static publication lists from the shared bibliography."""
from html import escape
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
records = json.loads((root / "content/publications.json").read_text())
groups = {
    "articles": ("Journal articles", "Folyóiratcikkek"),
    "preprint": ("Preprints", "Preprintek"),
    "chapters": ("Book chapters", "Könyvfejezetek"),
    "books": ("Edited volumes", "Szerkesztett kötetek"),
    "thesis": ("Doctoral thesis", "Doktori értekezés"),
    "public": ("Public writing", "Ismeretterjesztő írások"),
}


journals = {r["mtmt"]: r for r in records if r["group"] == "articles"}
summaries = {}
for item in records:
    if "journal_article" in item:
        summaries.setdefault(item["journal_article"], []).append(item)


def article(record, lang):
    r = {key: escape(str(value)) for key, value in record.items()}
    byline = r["authors"] + "<br>" if r["authors"] else ""
    links = []
    for summary in summaries.get(record.get("mtmt"), []):
        outlet = summary["venue"].split(",")[0]
        label = ("Read in Hungarian", "A kutatásról magyarul")[lang]
        if summary.get("early_results"):
            label = ("Early findings in Hungarian", "A kutatás korábbi eredményei")[lang]
        links.append(f'<a href="{escape(summary["url"])}">{label} ({escape(outlet)})</a>')
    if "journal_article" in record:
        journal = journals[record["journal_article"]]
        label = ("Journal article", "Eredeti tanulmány")[lang]
        if record.get("early_results"):
            label = (f'Journal article ({journal["year"]})', f'Későbbi folyóiratcikk ({journal["year"]})')[lang]
        links.append(f'<a href="{escape(journal["url"])}">{label}</a>')
    related = '<p class="meta related">' + " · ".join(links) + '</p>' if links else ""
    scope = date = url = headline = ""
    if record["group"] in ("articles", "preprint"):
        scope = ' itemscope itemtype="https://schema.org/ScholarlyArticle"'
        date = ' itemprop="datePublished"'
        url = ' itemprop="url"'
        headline = ' itemprop="headline"'
        byline = f'<span itemprop="creditText">{r["authors"]}</span><br>'
    return f'''<article class="paper"{scope}>
    <time{date}>{r["year"]}</time>
    <div><h3{headline}><a{url} href="{r["url"]}">{r["title"]}</a></h3>
    <p class="meta">{byline}<em>{r["venue"]}</em></p>{related}</div>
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
        articles = "\n".join(article(r, lang) for r in sorted(rows, key=lambda r: -r["year"]))
        sections.append(f'<section id="{group}"><h2 class="pub-heading">{label}</h2>\n{articles}</section>')
    update(directory / "publications.html", '<div class="pub-links">' + " · ".join(links) +
           '</div>\n' + "\n".join(sections))
    selected = sorted((r for r in records if "featured" in r), key=lambda r: r["featured"])
    update(directory / "index.html", "\n".join(article(r, lang) for r in selected))
