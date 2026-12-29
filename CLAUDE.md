@~/.claude/project-standard.md

# zolo-website: the zolo-deals.com site

**Guard:** this file imports the owner's project standard. If the standard's numbered sections aren't in your context, stop and tell the owner before doing anything else.

The public website of the Zolo app, which shows happy-hour deals in Tel Aviv: bilingual EN/HE landing and legal pages, the social redirects `/ig/`, `/fb/` and `/tt/`, the share-link fallback `/place/` and the Android App Links file. Its readers are people deciding whether to install the app, people opening a shared link without the app, and search and social crawlers. It is in production: GitHub Pages serves the published files of `main` at `https://zolo-deals.com`.

Live state, decisions in force and the next task are in `~/project-runtimes/zolo-website-runtime/PROJECT-HANDOFF.md`. Read it, and every session report newer than its cutoff, before you start work that has no brief.

## Environment identity

| Item | Value |
|---|---|
| Repo / remote / default branch | This repository; `origin` on GitHub, over SSH; `main` |
| Runtime | `~/project-runtimes/zolo-website-runtime` (the handoff, session reports, artifacts, archive and scratch). No code in this repo reads or writes it, so no variable or flag points to it |
| Durable data | `~/drive-sync/project-data/zolo-website-data` (the runtime's daily backup: `runtime-mirror/`, and the earlier versions of replaced files under `runtime-replaced/`). Only the backup agent writes there; sessions never do |
| Environments | Production: `https://zolo-deals.com`, deployed from `main` by the `deploy-pages` workflow. Local preview: `make serve` on `127.0.0.1`. The gate: its own server on `127.0.0.1`, serving a build of the published files, and an offline headless Chrome. No staging. The site is static files, so nothing picks an environment at run time |
| Production | The static site, published by GitHub Pages from a GitHub Actions deployment (`.github/workflows/deploy-pages.yml`): only the files that `site-files.txt` lists. It serves visitors, search and social crawlers, the app's share links (`/place/`) and the link verification of Android (`/.well-known/assetlinks.json`) and iOS (`/.well-known/apple-app-site-association`) |
| Toolchain | Python 3.9+ with the standard library only, and Chrome or Chromium (`README.md`, `Makefile`). Run it as `python3`: no venv and nothing to install. The gate's options and variables are in the docstring of `tests/check_site.py` |
| Session names | `<project>-<task>`, with `<project>` = `zolo-website` (project standard §11) |

## Docs, in authority order

- The share-link contract, `docs/share-link-contract.md` in the zolo-flutter repo: the authority for every share-link rule. Change it there first, never here (`README.md`, "Share links"). Don't read it; its facts come through your brief.
- `docs/SPEC.md`: normative; how the site behaves and why: what it publishes and how it deploys, its pages, redirects and share-link fallback, App Links, metadata, and what the quality gate checks.
- `docs/ROADMAP.md`: the plans and their status. It is public, so it holds only public-safe items.
- `README.md`: what the project is, setup, commands and the post-deploy checks, with pointers into `docs/`.
- The docstring of `tests/check_site.py`: the gate's options (`--static`, `-v`, `CHROME`, `VNU_JAR`).
- History documents: none. No tracked file is a record.

## Commands

Class: 1 = read-only, local · 2 = read-only, contacts production or an external service · 3 = local side effects (takes a lock, opens a live browser profile, writes local, device or devtest state) · 4 = mutates production, external or admin state. Classes 2–4 need the owner's approval unless the handoff permits them. The class 3 commands below that only test, check or build on this Mac are allowed by the standard (§5). One that touches a phone, live data, a signed-in browser profile or an outside account is not (d721).

| Command | What it does | Class |
|---|---|---|
| `make check` (or `python3 tests/check_site.py`) | The pre-deploy gate: it checks `site-files.txt` and builds the published files into a temporary folder, then runs static checks on that build and the pages in headless Chrome against its own server on a free `127.0.0.1` port, with every external host unresolvable. It removes its server, its temporary build and its temporary Chrome profile at exit. CI runs the same command on every pull request, and on every push to `main` before the deploy | 1 |
| `make check-static` | The gate without its browser checks: the list and build checks, the static checks and the local-server checks | 1 |
| `python3 tests/check_site.py -v` | The gate, listing the passing checks too | 1 |
| `python3 tests/build_site.py <folder>` | Copies the files that `site-files.txt` lists into `<folder>`, which must be missing or empty: the deploy workflow's build step. It writes only that folder; in a session, name one under the runtime's `scratch/` | 3 |
| `make serve` (`make serve PORT=8001`) | The local preview on `http://127.0.0.1:8000/`, with Pages-like 404s and the slash redirect for every folder (`/place?id=x` to `/place/?id=x`). It runs until stopped | 1 |
| `git diff --check`, and `git diff --cached --check` once a new file is staged | Whitespace errors, before each commit | 1 |
| The post-deploy checks in `README.md` ("Share links") | Requests to `zolo-deals.com` and to Google's Digital Asset Links API | 2 |

Run `make check` before every commit that changes a site or test file.

## Invariants

- **Every tracked file and every commit message is public.** The repo is public, so every tracked file is readable on GitHub, whether or not the site serves it. Commit no secrets, personal data, private plans or other projects' private facts; private notes belong in the runtime handoff.
- **The site serves only the files that `site-files.txt` lists** (`docs/SPEC.md`, "What the site publishes"). A new, renamed or removed page or asset changes the list in the same commit. Never list an internal file: `CLAUDE.md`, `README.md`, `Makefile`, `CNAME`, the list itself, anything in `docs/`, `tests/` or `association/`, or a dot-file or dot-folder other than `.well-known/`.
- **The deploy workflow uploads the build folder whole, and checks what it uploaded** (`docs/SPEC.md`, "Deployment"). In `.github/workflows/deploy-pages.yml`, the upload step keeps `path: _site` and `include-hidden-files: true`, and the step directly after it stays `python3 tests/build_site.py --check-archive`. Never remove, move or weaken either step. Before changing the upload action's version, read that version's `action.yml`: the hidden-file input and the archive's path come from it.
- **Static only:** no backend, server-side or runtime rendering, server function or paid hosting. Images are generated locally and committed as static files. Untrusted URL input changes what a page shows only on `/place/`, one small validated page. Apart from that, the scripts only clean the address, pass it on or add missing UTM defaults (`docs/SPEC.md`, "Hosting and domain", "Pages and languages", "Redirects and tracking routes").
- **One share scheme, owned by the app:** `https://zolo-deals.com/place/?id=<placeId>[&deal=<dealKey>]`. `assets/common/place.js` and the share constants at the top of `tests/check_site.py` mirror the contract and change together, after it. `assets/common/query.js` names the link's `id` and `deal` too: a parameter that the contract adds is added there as well. No second scheme: no other share path, localized share route, custom URL scheme, Dynamic Links, path-encoded id or per-link metadata (`docs/SPEC.md`, "Share links and `/place/`").
- **`/place/` writes nothing from the URL into the page.** It has no backend or Firebase access, no automatic app launch and no deferred deep linking. Its Android "Open in Zolo" intent link is user-initiated and built only from validated values (`docs/SPEC.md`, "Share links and `/place/`").
- **`/place/` stays out of search:** `noindex,follow`, canonical and `og:url` `/place/`, no hreflang, not in `sitemap.xml`, and crawlable in `robots.txt` so that crawlers see the noindex. It has one static link-preview set. It doesn't use the site-wide `data-lang-btn` toggle, which navigates away from the shared URL (`docs/SPEC.md`, "Share links and `/place/`").
- **`.well-known/assetlinks.json` names only the production app,** `com.zolo.deals`, with its Google Play App Signing certificate: never the upload key or a debug key. A fingerprint change is a deliberate two-place edit, together with `PLAY_SIGNING_SHA256` in `tests/check_site.py` (`docs/SPEC.md`, "Android App Links and iOS").
- **`CNAME` and `.nojekyll` stay as they are** (`docs/SPEC.md`, "Hosting and domain"). Never edit, rename or delete either.
- **iOS:** `.well-known/apple-app-site-association` names only the app `6H7GYH658Z.com.zolo.deals` (Apple Team ID, then bundle ID) and claims only `/place` and `/place/`, each with `?id=`. A Team ID change is a deliberate two-place edit, together with `APPLE_TEAM_ID` in `tests/check_site.py`. No App Store link until the iOS app is published. The template stays in `association/` (`docs/SPEC.md`, "Android App Links and iOS").
- **Tracking routes and query parameters:** with JavaScript, every page and redirect removes every query parameter except the site's own from the address: `utm_*` everywhere, and `id` and `deal` on `/place/`. The removal runs before the Google tag loads, so that a visit counts as one page view. `/ig/`, `/fb/` and `/tt/` add only the missing UTM defaults that each page names (`docs/SPEC.md`, "Redirects and tracking routes").
- **Metadata assets keep their paths:** `assets/en/zolo_link_preview_v1_en.jpg`, `assets/he/zolo_link_preview_v1_he.jpg`, `assets/en/zolo_feature_graphic_en.jpg`, `assets/he/zolo_feature_graphic_he.jpg`, `assets/en/zolo_feature_graphic_v2_en.jpg`, `assets/he/zolo_feature_graphic_v2_he.jpg`, `assets/common/icon_zolo.png` and `/favicon.ico`. Social and search caches hold their absolute URLs, so never rename or move them as a side effect, and give a changed preview image a new file name (`docs/SPEC.md`, "Metadata and search").
- **An unreferenced asset isn't deleted for that reason alone:** other sites may link to it directly.
- **The gate stays standard-library Python plus headless Chrome,** with the browser's DNS blackholed (`docs/SPEC.md`, "The quality gate"). Not Node or Playwright.
- **The local preview is `tests/pages_server.py`** (`README.md`, "Local preview"). Not Python's `http.server`, which shows a generic error page and lists directories.

## Canonical artifacts (read-only)

- The annotated release tags (`v*`): never move, re-create or delete one. Their tag objects and commits are recorded in the handoff.

## Production coupling

- **A push to `main` deploys,** through the `deploy-pages` workflow (`.github/workflows/deploy-pages.yml`; what it runs: `docs/SPEC.md`, "Deployment"). The `site-check` workflow runs the gate on pull requests (`.github/workflows/site-check.yml`). Never push: the owner pushes, then checks the live site.
- Never change the repo's visibility, its GitHub Pages settings (the source "GitHub Actions", the custom domain, "Enforce HTTPS") or the rules of its `github-pages` environment: the site's hosting depends on all three.
- `git fetch`, `git pull` and `git ls-remote` are denied in the repo settings: `origin` is SSH, and the standard's rule on git network commands applies (§7). Read a remote fact with an unauthenticated GitHub API GET, under an approved live check.
- No scheduler, lock, database or browser profile uses this working tree. The runtime's no-touch window is in the handoff.

## Project-specific protected paths (never read)

- `.claude/settings.local.json`: the repo-local Claude Code settings, git-ignored. The tracked `.claude/settings.json` is public; read it like any tracked file.
- `.idea/`: the IDE's local state, git-ignored.
- The Zolo asset library, `~/drive-sync/zolo-assets`: never read, except the files that a session's brief names, read-only, from `screenshot-row/`, `play/`, `web/` and `social/`; the repo settings deny the folders the site doesn't use. Nothing there is written, moved or renamed, and what a session makes from it goes only into this repo.
- The zolo-flutter repo, which holds the share-link contract, like every other project's repo and runtime (standard §8).

## Deviations from the standard

None.

## Working notes

- Port 8000 may already be taken by another local server: pass `PORT=` (`make serve PORT=8001`), and never stop a server you didn't start. `make check` picks a free port itself.
- Give `curl` a `--max-time`, and stop any background server the session started before the session ends.
- macOS has no `timeout` command: bound a wait with the command's own limit, such as `curl --max-time`.
- Mutation-test a new gate check in a scratch copy of the repo under the runtime's `scratch/`, never in the working tree: the gate finds the site from its own path (`ROOT` in `tests/check_site.py`), so a copy checks itself.
- A share-scheme string in any file the site publishes fails the gate; what the share-link checks read is in `docs/SPEC.md`, "The quality gate".
- Any file in the working tree that is neither in `site-files.txt` nor internal fails the gate, tracked or not (`docs/SPEC.md`, "The quality gate"). So an untracked scratch file or build folder in the working tree fails `make check` until it is listed, moved out of the repo or deleted: keep such files in the runtime's `scratch/`.
