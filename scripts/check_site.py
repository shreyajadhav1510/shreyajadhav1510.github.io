"""Check local portfolio links and stage the website for GitHub Pages."""

from html.parser import HTMLParser
from pathlib import Path
from shutil import copy2, copytree
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = ("index.html", "styles.css", "portfolio.js")
SITE_DIRS = ("assets", "projects")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.references = []

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        anchor = attributes.get("id")
        if anchor:
            if anchor in self.ids:
                raise ValueError(f"Duplicate id: {anchor}")
            self.ids.add(anchor)
        self.references.extend(
            reference
            for key in ("href", "src")
            if (reference := attributes.get(key))
        )


def validate(site):
    pages = {}
    for path in sorted(site.rglob("*.html")):
        page = Page()
        try:
            page.feed(path.read_text(encoding="utf-8-sig"))
        except ValueError as error:
            raise SystemExit(f"{path.relative_to(site)}: {error}") from error
        pages[path] = page

    errors = []
    for path, page in pages.items():
        for reference in page.references:
            url = urlsplit(reference)
            if url.scheme or url.netloc:
                continue
            link_path = unquote(url.path)
            if not link_path:
                target = path
            elif link_path.startswith("/"):
                target = (site / link_path.lstrip("/")).resolve()
            else:
                target = (path.parent / link_path).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(site) or not target.is_file():
                errors.append(f"{path.relative_to(site)}: missing local target {reference}")
                continue
            if target in pages and url.fragment and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{path.relative_to(site)}: missing anchor {reference}")

    if errors:
        raise SystemExit("\n".join(errors))
    return len(pages)


def main():
    import argparse
    import tempfile

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Stage the checked site in a new directory.")
    args = parser.parse_args()
    if args.output and args.output.exists():
        parser.error("the output directory already exists")
    with tempfile.TemporaryDirectory(prefix="portfolio-site-") as workspace:
        stage = Path(workspace).resolve()
        for name in ROOT_FILES:
            copy2(ROOT / name, stage / name)
        for name in SITE_DIRS:
            copytree(ROOT / name, stage / name)
        page_count = validate(stage)
        if args.output:
            copytree(stage, args.output)
    print(f"Validated {page_count} pages and their local links.")


if __name__ == "__main__":
    main()
