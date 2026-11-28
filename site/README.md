# Local preview and hosting

Open `site/index.html` from the full checkout. If your browser limits file
URLs, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`
from the repository root and open `http://127.0.0.1:8000/`. The site makes
no background network requests. Documentation links open GitHub and require
repository access while it is private.

Change the background with the local file control, or replace
`assets/background.svg` and keep its path in the CSS variable
`--background-image`. Reset restores the configured default. The temporary
image stays in browser memory. If clipboard permission is unavailable, use
the selected text or **Save .txt**.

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
