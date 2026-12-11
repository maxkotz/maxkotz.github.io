# CLAUDE.md

Personal research website for Maximilian (Max) Kotz, a climate scientist at the
Barcelona Supercomputing Center. It's live at https://maxkotz.github.io.

## How it works

- `build.py` is a small custom static site generator. It reads YAML from
  `content/`, renders the Jinja2 templates in `templates/`, copies `static/`, and
  writes everything to `_site/`.
- Deployment: every push to `main` triggers `.github/workflows/deploy.yml`, which
  builds the site and publishes it to GitHub Pages. Pushing = publishing live.
- `_site/` is build output (gitignored). Never edit it by hand.

## Commands

    python build.py            # build to _site/
    python build.py --serve    # build and serve at http://localhost:8000

To check a page visually, take a headless screenshot:

    google-chrome --headless --disable-gpu --window-size=1280,2200 \
      --screenshot=<scratch>/page.png "file://$PWD/_site/people.html"

## Where things live

- Text and data go in `content/*.yaml`, never hard-coded in templates.
  The README has a table of which file controls what.
- Theme slugs in `content/themes.yaml` are also tags: publications and media
  items list them under `themes:` to appear on that research page. `build.py`
  warns about unknown slugs.
- `people.yaml` has `current`, `past` and `collaborations` (key institutional
  partners; `url` and `note` are optional).
- Styles: `static/css/style.css`, with design tokens as CSS variables at the top
  (navy/ink, heat red `--accent`, ocean blue `--accent-2`, Fraunces serif headings,
  Inter body). Reuse existing tokens and patterns (cards with `--radius`,
  `.section` / `.section.alt` alternating backgrounds) rather than new colours.
- Images used by the site go in `static/img/` (`banners/`, `people/`, `videos/`).
  The loose images and `.odt` files in the repo root are source material
  from Max (raw photos, design notes). They are gitignored and never published.
  To use one, resize or crop it into `static/img/`.

## Conventions

- When adding a new YAML field, add a comment explaining it in the file's header,
  matching the existing style.
- Rebuild and check the output after template or CSS changes.
- Before adding a CSS class, grep `templates/` and `style.css` to make sure the name
  isn't already used. For example, `.collabs` is the "Key collaborators" chips on
  theme pages, and `.inst-collabs` is the cards on the People page.
- Don't commit or push unless asked, because pushing to `main` deploys.
