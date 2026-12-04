# zolo-deals.com

Static site for the Zolo app, served by GitHub Pages: a push to `main` deploys the files that
`site-files.txt` lists. Edit the HTML/CSS/JS in place. Localized pages live under `en/` and `he/`
(`index.html`, `privacy/`, `terms/`, `delete/`, `accessibility/`); the root-level folders are
language redirects, `fb/`, `ig/`, `tt/` are social vanity redirects, `404.html` is the catch-all.

## Share links (`/place/`)

The app shares `https://zolo-deals.com/place/?id=<placeId>[&deal=<dealKey>]`. The contract is owned by
the app (`docs/share-link-contract.md` in the zolo-flutter repo): change it there first,
never here. With the app installed and App Links verified, Android opens the app directly; otherwise
`place/index.html` is the fallback. `assets/common/place.js` validates the query exactly like the app
and only selects static copy (EN/HE, place/deal/invalid); nothing from the URL is written into the page.
It is `noindex`, canonical `/place/`, not in the sitemap. Paths below `/place/` get `404.html`.

- `.well-known/assetlinks.json`: Android App Links for `com.zolo.deals`, Google Play **App Signing**
  certificate only (never the upload or debug key). The app's intent filter limits it to `/place[/]`.
- iOS: no live `apple-app-site-association` until the real Team ID exists. Fill
  `association/apple-app-site-association.template.json`, save it as `.well-known/apple-app-site-association`
  (no extension); `make check` rejects placeholder Team IDs and any path other than `/place[/]`.
- After deploying, verify on the live host: `curl -sI https://zolo-deals.com/.well-known/assetlinks.json`
  (200, `application/json`, no redirect), Google's checker
  `https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://zolo-deals.com&relation=delegate_permission/common.handle_all_urls`,
  and that `https://zolo-deals.com/place?id=x` redirects to `/place/?id=x` with the query intact.

## What the site publishes

`site-files.txt` lists every file the site serves, one path per line. On every push to `main`,
`.github/workflows/deploy-pages.yml` runs the quality gate, copies exactly the listed files
(`python3 tests/build_site.py DEST`), uploads them, checks the uploaded archive against the list and
deploys it; the repository's Pages source is "GitHub Actions".
Nothing else in this repository is on the site: not this README, `CLAUDE.md`, `docs/`, `tests/` or the
workflow files. When you add, rename or remove a page or an asset, update the list in the same commit:
`make check` fails when a page needs a file the list omits, and when any file in the working tree,
tracked or not, is neither on the list nor internal (`CLAUDE.md`, `README.md`, `Makefile`, `CNAME`, the
list itself, and everything in `docs/`, `tests/` and `association/`). Names that start with a dot are
skipped. So a stray untracked file, such as a scratch note or a build folder, fails the gate until it
is listed, moved out of the repository or deleted: build into a folder outside the repository.

`CNAME` and `.nojekyll` are not part of the deployment. They stay in the repository so that the site
can go back to being published from the branch root.

## Local preview

```bash
make serve          # http://127.0.0.1:8000/   (another port: make serve PORT=8001)
```

Serves the repo like GitHub Pages does: any missing path (`/foo/bar`, `/place/x`, a missing image)
gets the branded `404.html` with HTTP status 404, and `/place?id=x` redirects to `/place/?id=x`.
Use it instead of `python3 -m http.server`, which shows Python's generic "Error response" page.
It serves the working tree, so it also answers for files the site does not publish; `make check`
tests a build of the published files.
Open the printed `127.0.0.1` URL; `localhost` can reach a different server still running on `::1`.

## Before deploying

```bash
make check          # or: python3 tests/check_site.py
```

Runs in about a minute with only Python 3.9+ and Chrome. It validates metadata, hreflang,
JSON-LD, sitemap, asset references and size budgets, accessibility basics, and then drives the
real pages in headless Chrome: JS/console errors, failed requests, horizontal overflow at
320/390/768/1280px, install-CTA tracking payloads, theme and language toggles. See the docstring
in `tests/check_site.py` for options (`--static`, `-v`, `VNU_JAR`, `CHROME`).
