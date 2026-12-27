"""Keep the shared page head, header and footer identical on every page.

The site is plain static HTML (GitHub Pages serves the files as they are),
so each page carries its own copy of the header and footer. This script
rewrites those copies from the templates below.

Each page marks the shared parts with comments:

    <!-- BEGIN head -->   ... <!-- END head -->
    <!-- BEGIN header --> ... <!-- END header -->
    <!-- BEGIN footer --> ... <!-- END footer -->

Everything outside the markers is the page's own content and is not touched.

Usage (from the repository root):

    python tools/layout.py          # update all pages listed in PAGES
    python tools/layout.py --check  # report pages that are out of date

To change the navigation or the footer, edit NAV or FOOTER below and run
the script. To add a page, add an entry to PAGES and put the three marker
pairs in the new file.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://vijindal.github.io/MML_Group/"
LAB = "Materials Modeling Lab, IIT (BHU)"

# (file, label) in menu order. The home page is reached from the lab name.
NAV = [
    ("Research.html", "Research"),
    ("Software.html", "Software &amp; Data"),
    ("Publications.html", "Publications"),
    ("People.html", "People"),
    ("Teaching.html", "Teaching"),
    ("Openings.html", "Join"),
]

# file -> (page title, description, menu item to mark as current, write head?)
PAGES = {
    "index.html": ("Materials Modeling Lab, IIT (BHU) Varanasi",
                   "Materials Modeling Lab (MML) at IIT (BHU) Varanasi: computational thermodynamics, "
                   "the cluster variation method, data-driven alloy design, and titanium materials.",
                   None, True),
    "Research.html": ("Research", "Research programmes of the Materials Modeling Lab: thermodynamic theory "
                      "and software, data-driven alloy design, and titanium materials for defence and biomedical applications.",
                      "Research.html", True),
    "Software.html": ("Software & Data", "Thermodynamic databases (.tdb) and codes developed at the "
                      "Materials Modeling Lab, IIT (BHU): expCVM and expMCS.", "Software.html", True),
    "Publications.html": ("Publications", "Journal publications of the Materials Modeling Lab, IIT (BHU), "
                          "by research programme and year.", "Publications.html", True),
    "People.html": ("People", "Members and alumni of the Materials Modeling Lab, IIT (BHU) Varanasi.",
                    "People.html", True),
    "Teaching.html": ("Teaching", "Courses taught by Prof. Vikas Jindal, Department of Metallurgical "
                      "Engineering, IIT (BHU).", "Teaching.html", True),
    "Openings.html": ("Join the lab", "PhD, M.Tech and post-doctoral openings at the Materials Modeling "
                      "Lab, IIT (BHU) Varanasi.", "Openings.html", True),
    "News.html": ("News", "News from the Materials Modeling Lab, IIT (BHU): papers, grants and events.",
                  None, True),
    "Contact_Us.html": ("Contact", "How to reach the Materials Modeling Lab, IIT (BHU) Varanasi.", None, True),
    "Lab_facilities.html": ("Lab facilities", "Computing and experimental facilities of the Materials "
                            "Modeling Lab, IIT (BHU).", "Research.html", True),
    "user_charges.html": ("Instrument usage charges", "Usage charges for the vacuum hot press, vacuum arc "
                          "melting and Charpy test at the Materials Modeling Lab.", "Research.html", True),
    "computational_thermodynamics.html": ("Computational thermodynamics", "Background on computational "
                                          "thermodynamics (CALPHAD) at the Materials Modeling Lab.",
                                          "Research.html", True),
    "gibbs_cvm.html": ("Gibbs energy and the cluster variation method", "Gibbs energy models with the "
                       "cluster variation method (CVM) and cluster expansion (CE).", "Research.html", True),
    "data.html": ("Data for thermodynamic modelling", "First-principles and experimental data used in "
                  "thermodynamic modelling.", "Research.html", True),
    "Optimization.html": ("Thermodynamic assessment and databases", "Thermodynamic assessments with "
                          "CE-CVM and the resulting databases.", "Research.html", True),
    "poster.html": ("Research Poster: Multicomponent CVM for HEAs",
                    "Research poster: Multicomponent cluster variation method for high entropy alloys, "
                    "V. Jindal and S. Lele, Calphad 89 (2025) 102825.",
                    "Research.html", True),
}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600'
         '&amp;family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&amp;display=swap" rel="stylesheet">')


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def head(file, title, desc):
    full = title if file == "index.html" else f"{title} | {LAB}"
    url = SITE if file == "index.html" else SITE + file
    return f"""<!-- BEGIN head -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{LAB}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}image/og-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" type="image/x-icon">
{FONTS}
<link rel="stylesheet" href="style.css">
<!-- END head -->"""


def header(current):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ""
        items.append(f'<a href="{href}"{cur}>{label}</a>')
    nav = "\n    ".join(items)
    return f"""<!-- BEGIN header -->
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">Materials Modeling Lab <span>IIT (BHU) Varanasi</span></a>
    <nav class="site-nav" aria-label="Main">
    {nav}
    </nav>
  </div>
</header>
<!-- END header -->"""


FOOTER = """<!-- BEGIN footer -->
<footer class="site-footer">
  <div class="wrap">
    <div class="fcol">Materials Modeling Lab<br>Department of Metallurgical Engineering<br>IIT (BHU), Varanasi 221005, India</div>
    <div class="fcol"><a href="mailto:vjindal.met@iitbhu.ac.in">vjindal.met@iitbhu.ac.in</a><br>+91-542-7165640<br>Room 034, Met. Engg. Block &middot; <a href="Contact_Us.html">Contact</a></div>
    <div class="fcol"><a href="News.html">News</a><br><a href="Lab_facilities.html">Lab facilities</a><br><a href="https://scholar.google.com/citations?user=IEVIvqEAAAAJ&amp;hl=en" rel="noopener">Google Scholar</a></div>
    <div class="copy">Funded by SERB, DRDO, SRTMI-SAIL, I-DAPT Hub and IIT (BHU).</div>
  </div>
</footer>
<!-- END footer -->"""


def replace_block(text, name, new, file):
    pat = re.compile(r"<!-- BEGIN %s -->.*?<!-- END %s -->" % (name, name), re.S)
    if not pat.search(text):
        raise SystemExit(f"{file}: missing <!-- BEGIN {name} --> ... <!-- END {name} --> markers")
    return pat.sub(lambda m: new, text, count=1)


def render(file, text):
    title, desc, current, with_head = PAGES[file]
    if with_head:
        text = replace_block(text, "head", head(file, title, desc), file)
    text = replace_block(text, "header", header(current), file)
    text = replace_block(text, "footer", FOOTER, file)
    return text


def main():
    check = "--check" in sys.argv
    stale = []
    for file in PAGES:
        path = ROOT / file
        old = path.read_text(encoding="utf-8")
        new = render(file, old)
        if new != old:
            stale.append(file)
            if not check:
                path.write_text(new, encoding="utf-8", newline="\n")
    if check:
        print("out of date: " + ", ".join(stale) if stale else "all pages up to date")
        sys.exit(1 if stale else 0)
    print(f"updated {len(stale)} page(s)" + (": " + ", ".join(stale) if stale else ""))


if __name__ == "__main__":
    main()
