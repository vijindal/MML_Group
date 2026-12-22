# MML Group

Website of the **Materials Modeling Lab**, Department of Metallurgical Engineering, IIT (BHU) Varanasi.

Plain static HTML and CSS, with no framework and no build step. GitHub Pages serves the files as they are. A GitHub Actions workflow deploys the site on every push to `main`.

## Pages

| Menu | File | Notes |
|---|---|---|
| (lab name) | `index.html` | Home: programmes, research highlight, latest news |
| Research | `Research.html` | Three programmes and the project tables |
| Software &amp; Data | `Software.html` | Databases (.tdb) and codes |
| Publications | `Publications.html` | Full list with a filter by programme |
| People | `People.html` | Members and alumni |
| Teaching | `Teaching.html` | Courses |
| Join | `Openings.html` | PhD, M.Tech and post-doc openings |

Linked from these pages and from the footer:

- `News.html`, `Contact_Us.html`
- `Lab_facilities.html`, `user_charges.html`
- `computational_thermodynamics.html`, `gibbs_cvm.html`, `data.html`, `Optimization.html` (method pages)
- `poster.html` (research poster; keeps its own Bootstrap-based layout)

Other files:

- `style.css`: the only stylesheet
- `image/`: images
- `data/tdb/`: downloadable thermodynamic databases (see `data/tdb/README.md`)
- `tools/layout.py`: keeps the shared page head, header and footer in step
- `sitemap.xml`, `robots.txt`

## Shared header and footer

Each page carries its own copy of the page head, header (menu) and footer, between marker comments:

```html
<!-- BEGIN head -->   ... <!-- END head -->
<!-- BEGIN header --> ... <!-- END header -->
<!-- BEGIN footer --> ... <!-- END footer -->
```

Do not edit inside the markers by hand. To change the menu, the footer, or a page title or description, edit `tools/layout.py` and run:

```bash
python tools/layout.py          # rewrite the shared parts of every page
python tools/layout.py --check  # list pages that are out of date
```

To add a page: copy an existing page, keep the three marker pairs, replace the content inside `<main>`, add the page to `PAGES` in `tools/layout.py`, run the script, and add the page to `sitemap.xml`.

## Common updates

- **News:** add an item at the top of the list in `News.html`. Copy the newest item to the top of the news list in `index.html` and remove the oldest one there, so the home page shows three.
- **Publications:** add an `<li class="pub" data-tag="...">` entry under the right year in `Publications.html`. The tag is `th` (thermodynamic theory), `ml` (data-driven design), `ti` (titanium materials) or `other`. Update the paper count in the page intro and on the home page.
- **People:** edit `People.html`. Students without a photo use a circle with their initials (`<div class="pic">AB</div>`).

## Development

Serve the folder locally and open it in a browser, for example:

```bash
python -m http.server 8000
```

## Deployment

Pushing to `main` deploys the site to GitHub Pages (see `.github/workflows/static.yml`).
