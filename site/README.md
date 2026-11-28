# Local preview and hosting

Open `site/index.html` from the full checkout. If your browser limits file
URLs, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`
from the repository root and open `http://127.0.0.1:8000/`. The site makes no background network requests. Documentation links open the public repository.

The website uses a fixed background configured by the maintainer
through the CSS variable `--background-image`. Visitors cannot change it
through the interface. If clipboard permission is unavailable, use the
selected text or **Save .txt**.

## GitHub Pages workflow

The manual workflow is `.github/workflows/pages.yml`.

The public site uses GitHub Actions as its Pages source. To deploy an approved update, run the workflow from main with the exact release commit SHA.

Deployment is restricted to the intended public repository, main
branch and approved revision. Only the active website HTML, CSS,
JavaScript and selected background are included in the artifact.

Expected website:
https://utkarsh56016.github.io/unified-lab-infra/

The repository README links to this website, and the generated
onboarding prompt references the reviewed engineering baseline.
