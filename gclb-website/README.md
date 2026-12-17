# Gulf Coast Limb and Brace website (draft)

A static site for gclimbandbrace.com that covers the O&P services and the post-op wound care program (GulfCoast PostOp Kit).

- `src/pages/`: one HTML fragment per page. The comment lines at the top set the title, description and active menu item.
- `src/static/css/site.css`: all styles, using the brand colors from the logo.
- `assets/brand/`: original logo files plus web versions.
- `build.py`: adds the shared header and footer and writes the finished site to `site/`.

Build and preview:

    python3 build.py
    cd site && python3 -m http.server 8000   # open http://localhost:8000

Deploy: connect the repo to Netlify with the base directory `gclb-website`; `netlify.toml` sets the build. The contact and practice forms use Netlify Forms and are **not for patient information**.

To finish the draft, search the pages for "Placeholder" and "Draft".
