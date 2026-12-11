#!/usr/bin/env python3
"""Build the static website.

Reads YAML content from content/, renders Jinja2 templates from templates/,
copies static/ assets, and writes the finished site to _site/.

    python build.py            # build once
    python build.py --serve    # build, then serve at http://localhost:8000
"""
import datetime as dt
import html
import re
import shutil
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
CONTENT, TEMPLATES, STATIC, OUT = (ROOT / d for d in ("content", "templates", "static", "_site"))


def load(name):
    with open(CONTENT / name, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def parse_date(value):
    """Accept YYYY-MM-DD, YYYY-MM or YYYY. Return (sort key, display text)."""
    s = str(value)
    parts = s.split("-")
    if len(parts) == 3:
        d = dt.date.fromisoformat(s)
        return s, d.strftime("%-d %b %Y")
    if len(parts) == 2:
        return s, dt.date(int(parts[0]), int(parts[1]), 1).strftime("%b %Y")
    return s, s


def initials(name):
    return "".join(p[0] for p in name.split()[:2]).upper()


def build():
    site = load("site.yaml")
    themes = load("themes.yaml")
    people = load("people.yaml")
    media = load("media.yaml")
    pubs = load("publications.yaml") or []

    theme_slugs = {t["slug"] for t in themes}

    for p in pubs:
        p["link"] = p.get("url") or (f"https://doi.org/{p['doi']}" if p.get("doi") else None)
        for t in p.get("themes", []):
            if t not in theme_slugs:
                print(f"warning: publication '{p['title'][:50]}' has unknown theme '{t}'")
    pubs.sort(key=lambda p: str(p.get("date", p["year"])), reverse=True)

    items = media.get("items") or []
    for m in items:
        m["sort"], m["date_text"] = parse_date(m["date"])
    items.sort(key=lambda m: m["sort"], reverse=True)

    featured = [p for p in pubs if p.get("featured")] or pubs
    years = sorted({int(p["year"]) for p in pubs}, reverse=True)

    def highlight(authors):
        """Escape an author string and bold the site owner's name."""
        text = html.escape(authors)
        me = site.get("highlight_author")
        if me:
            text = re.sub(re.escape(html.escape(me)), lambda m: f"<strong>{m.group(0)}</strong>", text)
        return Markup(text)

    env = Environment(loader=FileSystemLoader(TEMPLATES), autoescape=select_autoescape(["html"]))
    env.filters["highlight"] = highlight
    env.filters["initials"] = initials
    env.globals.update(
        site=site,
        themes=themes,
        featured_in=media.get("featured_in") or [],
        year=dt.date.today().year,
        safe=Markup,
    )

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    (OUT / ".nojekyll").touch()  # tell GitHub Pages to serve files as-is

    def render(template, out_name, **ctx):
        html_out = env.get_template(template).render(page=out_name, **ctx)
        (OUT / out_name).write_text(html_out, encoding="utf-8")
        print(f"  {out_name}")

    print("Building site ->", OUT)
    render("home.html", "index.html",
           new_pubs=featured[: site.get("home_n_publications", 4)],
           recent_media=items[: site.get("home_n_media", 4)])
    for t in themes:
        render("theme.html", f"{t['slug']}.html", theme=t,
               pubs=[p for p in pubs if t["slug"] in p.get("themes", [])],
               outreach=[m for m in items if t["slug"] in m.get("themes", [])])
    render("publications.html", "publications.html", pubs=pubs, years=years)
    render("media.html", "media.html", items=items)
    render("people.html", "people.html", people=people)
    render("404.html", "404.html")
    print("Done.")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools
        import http.server

        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
        print("Serving at http://localhost:8000  (Ctrl+C to stop)")
        http.server.ThreadingHTTPServer(("localhost", 8000), handler).serve_forever()
