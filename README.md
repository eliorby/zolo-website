# zolo-deals.com

The static website of the Zolo app, served by GitHub Pages at `https://zolo-deals.com`: bilingual
EN/HE landing, legal and support pages, the social redirects `/ig/`, `/fb/` and `/tt/`, the share-link
fallback `/place/` and the Android and iOS link files. A push to `main` deploys the files that
`site-files.txt` lists. Edit the HTML/CSS/JS in place: the content has no build step.

- `docs/SPEC.md`: how the site behaves, and why.
- `docs/ROADMAP.md`: the plans, their status and the open issues.

## Share links (`/place/`)

The app shares links to `/place/`. Their contract is owned by the app
(`docs/share-link-contract.md` in the zolo-flutter repo): change it there first, never here.
What the site does with them is in `docs/SPEC.md` ("Share links and `/place/`", "Android App Links
and iOS").

After deploying, verify on the live host: `curl -sI https://zolo-deals.com/.well-known/assetlinks.json`
(200, `application/json`, no redirect), `https://zolo-deals.com/.well-known/apple-app-site-association` the same way (200, no redirect), Google's checker
`https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://zolo-deals.com&relation=delegate_permission/common.handle_all_urls`,
and that `https://zolo-deals.com/place?id=x` redirects to `/place/?id=x` with the query intact.
Google's checker reading the statement doesn't show that App Links work on a device.

## Adding, renaming or removing a file

When you add, rename or remove a page or an asset, update `site-files.txt` in the same commit. Keep
scratch notes and build folders outside the repository: `make check` fails on any file in the
working tree, tracked or not, that is neither listed nor internal (`docs/SPEC.md`, "The quality
gate").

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

Runs in about a minute with only Python 3.9+ and Chrome. It checks a build of the published files,
statically and in headless Chrome; `docs/SPEC.md` ("The quality gate") says what it checks. See the
docstring in `tests/check_site.py` for options (`--static`, `-v`, `VNU_JAR`, `CHROME`).
