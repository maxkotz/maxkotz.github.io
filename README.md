# Research website

A small static site generator: content lives in YAML files, `build.py`
renders it into plain HTML in `_site/`, and GitHub Actions publishes it
to GitHub Pages on every push to `main`.

## Updating content

All text lives in `content/`. Edit and rebuild:

| File | What it controls |
|---|---|
| `content/site.yaml` | Name, bio, photo, links, home banner |
| `content/themes.yaml` | The three research pages (text, banner, collaborators) |
| `content/publications.yaml` | Publications; tag each with theme slugs to list it on that research page |
| `content/media.yaml` | "Featured in" banner and individual media/outreach items |
| `content/people.yaml` | Current team, past students and key institutional collaborations |

Images go in `static/img/` (`banners/`, `people/`, `logos/`) and are
referenced by path from the YAML, e.g. `img/people/chaohui-li.jpg`.

Recommended sizes: banners ≥ 2000×700 px, people photos ≥ 400×400 px (square),
press logos as SVG or transparent PNG, ~40 px high or more.

## Preview locally

    pip install -r requirements.txt
    python build.py --serve      # http://localhost:8000

## Design

Fonts, colours and layout are in `static/css/style.css` (variables at the top).
Page structure is in `templates/` (Jinja2).

## Deploying to GitHub Pages

1. Create a GitHub repository named `<your-username>.github.io` (gives the URL
   `https://<your-username>.github.io`), or any name (gives `/<repo-name>/`).
2. Push this folder to it.
3. In the repo: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
4. Each push to `main` rebuilds and redeploys (see `.github/workflows/deploy.yml`).

Custom domain: add it under Settings → Pages and create the DNS records GitHub shows.
