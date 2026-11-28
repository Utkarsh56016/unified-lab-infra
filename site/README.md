# Local preview and hosting

Open `site/index.html` from the full checkout. If your browser limits file
URLs, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`
from the repository root and open `http://127.0.0.1:8000/`. The site makes
no background network requests. Documentation links open GitHub and require
repository access while it is private.

The website uses a fixed background configured by the maintainer
through the CSS variable `--background-image`. Visitors cannot change it
through the interface. If clipboard permission is unavailable, use the
selected text or **Save .txt**.

## Deployment after approval

Keep hosting disabled until the owner approves the exact release revision,
public visibility and logo distribution. GitHub Pages supports branch
publishing from the repository root or `/docs`; the existing `site/`
layout fits an Actions Pages artifact containing only `site/` or a static
host pointed at that directory. Preserve relative assets and verify the
deployed path, keyboard controls and clipboard over HTTPS. No build is needed.

GitHub Pages eligibility for private source depends on the account plan.
A Pages site can be public even when its source is private. Access-controlled
private Pages has narrower GitHub Enterprise Cloud and organization
requirements. Verify eligibility and published access before enabling it.
For local review, the loopback preview requires no plan or hosting setting.

[GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## GitHub Pages workflow

The manual workflow is `.github/workflows/pages.yml`.

After publication approval, configure Pages to use GitHub Actions.
Run the workflow from main with the exact approved release commit SHA.

Deployment is restricted to the intended public repository, main
branch and approved revision. Only the active website HTML, CSS,
JavaScript and selected background are included in the artifact.

Expected website:
https://utkarsh56016.github.io/unified-lab-infra/

The repository README links to this website, and the generated
onboarding prompt references the reviewed engineering baseline.
