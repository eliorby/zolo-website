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
| Production | The static site, published by GitHub Pages from a GitHub Actions deployment (`.github/workflows/deploy-pages.yml`): only the files that `site-files.txt` lists. It serves visitors, search and social crawlers, the app's share links (`/place/`) and Android's App Links verification (`/.well-known/assetlinks.json`) |
| Toolchain | Python 3.9+ with the standard library only, and Chrome or Chromium (`README.md`, `Makefile`). Run it as `python3`: no venv and nothing to install. The gate's options and variables are in the docstring of `tests/check_site.py` |
| Session names | `<project>-<task>`, with `<project>` = `zolo-website` (project standard §11) |

## Docs, in authority order

- The share-link contract, `docs/share-link-contract.md` in the zolo-flutter repo: the authority for every share-link rule. Change it there first, never here (`README.md`, "Share links"). Don't read it; its facts come through your brief.
- `docs/SPEC.md`: none yet. Until it exists, the invariants below, `README.md` and the gate's checks describe the site's behavior.
- `docs/ROADMAP.md`: the plans and their status. It is public, so it holds only public-safe items.
- `README.md`: setup, commands, share links and the post-deploy checks.
- The docstring of `tests/check_site.py`: the gate's options (`--static`, `-v`, `CHROME`, `VNU_JAR`).
- History documents: none. No tracked file is a record.

## Commands

Class: 1 = read-only, local · 2 = read-only, contacts production or an external service · 3 = local side effects (takes a lock, opens a live browser profile, writes local, device or devtest state) · 4 = mutates production, external or admin state. Classes 2–4 need the owner's approval unless the handoff permits them.

| Command | What it does | Class |
|---|---|---|
| `make check` (or `python3 tests/check_site.py`) | The pre-deploy gate: it checks `site-files.txt` and builds the published files into a temporary folder, then runs static checks on that build and the pages in headless Chrome against its own server on a free `127.0.0.1` port, with every external host unresolvable. It removes its server, its temporary build and its temporary Chrome profile at exit. CI runs the same command on every pull request, and on every push to `main` before the deploy | 1 |
| `make check-static` | The static checks only, without a browser | 1 |
| `python3 tests/check_site.py -v` | The gate, listing the passing checks too | 1 |
| `python3 tests/build_site.py <folder>` | Copies the files that `site-files.txt` lists into `<folder>`, which must be missing or empty: the deploy workflow's build step. It writes only that folder; in a session, name one under the runtime's `scratch/` | 3 |
| `make serve` (`make serve PORT=8001`) | The local preview on `http://127.0.0.1:8000/`, with Pages-like 404s and the `/place` redirect. It runs until stopped | 1 |
| `git diff --check`, and `git diff --cached --check` once a new file is staged | Whitespace errors, before each commit | 1 |
| The post-deploy checks in `README.md` ("Share links") | Requests to `zolo-deals.com` and to Google's Digital Asset Links API | 2 |

Run `make check` before every commit that changes a site or test file.

## Invariants

- **Every tracked file and every commit message is public.** The repo is public, so every tracked file is readable on GitHub, whether or not the site serves it. Commit no secrets, personal data, private plans or other projects' private facts; private notes belong in the runtime handoff.
- **The site serves only the files that `site-files.txt` lists.** The deploy workflow builds exactly that list (`tests/build_site.py`), and the gate runs on the same build. A new, renamed or removed page or asset changes the list in the same commit. Never list an internal file: `CLAUDE.md`, `README.md`, `Makefile`, `CNAME`, the list itself, anything in `docs/`, `tests/` or `association/`, or a dot-file or dot-folder other than `.well-known/`. The gate rejects each of these.
- **The deploy workflow uploads the build folder whole, and checks what it uploaded.** In `.github/workflows/deploy-pages.yml`, the upload step keeps `path: _site` and `include-hidden-files: true`: without the second, the upload action leaves `.well-known/` out and Android App Links stop verifying; with another path, files that the list doesn't name are published. The step directly after it, `python3 tests/build_site.py --check-archive`, fails the run before the deploy unless the uploaded archive holds exactly the listed files. Never remove, move or weaken either step. Before changing the upload action's version, read that version's `action.yml`: the hidden-file input and the archive's path come from it.
- **Static only:** no backend, server-side or runtime rendering, server function or paid hosting. Images are generated locally and committed as static files. The site needs no backend, and untrusted URL input stays in one small validated page.
- **One share scheme, owned by the app:** `https://zolo-deals.com/place/?id=<placeId>[&deal=<dealKey>]`. `assets/common/place.js` and the share constants at the top of `tests/check_site.py` mirror the contract and change together, after it. No second scheme: no other share path, localized share route, custom URL scheme, Dynamic Links, path-encoded id or per-link metadata. Crawlers don't run JavaScript on a static host, and the gate rejects competing schemes.
- **`/place/` writes nothing from the URL into the page.** It has no backend or Firebase access, no automatic app launch and no deferred deep linking. Its Android "Open in Zolo" intent link is user-initiated and built only from validated values.
- **`/place/` stays out of search:** `noindex,follow`, canonical and `og:url` `/place/`, no hreflang, not in `sitemap.xml`, and crawlable in `robots.txt` so that crawlers see the noindex. It has one static link-preview set. It doesn't use the site-wide `data-lang-btn` toggle, which navigates away from the shared URL.
- **`.well-known/assetlinks.json` names only the production app,** `com.zolo.deals`, with its Google Play App Signing certificate: never the upload key or a debug key. A fingerprint change is a deliberate two-place edit, together with `PLAY_SIGNING_SHA256` in `tests/check_site.py`.
- **`CNAME` and `.nojekyll` stay as they are.** The Actions deployment reads neither: the custom domain is in the repository's Pages settings, and the deployment publishes the build as it is. They are the fallback: publishing from the branch root again needs `CNAME`, which holds exactly `zolo-deals.com`, for the custom domain, and `.nojekyll` so that Pages publishes `.well-known/`. The gate checks both. Never edit, rename or delete either.
- **iOS:** no live `apple-app-site-association` and no App Store link until a real Team ID and an iOS app exist. The template stays in `association/` (`README.md`, "Share links").
- **Tracking routes:** `/ig/`, `/fb/` and `/tt/` keep every incoming parameter and add only the missing UTM defaults that each page names.
- **Metadata assets keep their paths:** `assets/en/zolo_feature_graphic_en.jpg`, `assets/he/zolo_feature_graphic_he.jpg`, `assets/common/icon_zolo.png` and `/favicon.ico`. Social and search caches hold their absolute URLs, so never rename or move them as a side effect.
- **An unreferenced asset isn't deleted for that reason alone:** other sites may link to it directly.
- **The gate stays standard-library Python plus headless Chrome,** with the browser's DNS blackholed. CI's runner ships both and the workflow installs nothing (`.github/workflows/site-check.yml`); an offline run is deterministic and reaches no analytics. Not Node or Playwright.
- **The local preview is `tests/pages_server.py`:** it serves like Pages, but from the working tree, so it also answers for files the site doesn't publish. Not Python's `http.server`, which shows a generic error page and lists directories.

## Canonical artifacts (read-only)

- The annotated release tags (`v*`): never move, re-create or delete one. Their tag objects and commits are recorded in the handoff.

## Production coupling

- **A push to `main` deploys.** The `deploy-pages` workflow runs the gate, builds the published files and deploys them to GitHub Pages (`.github/workflows/deploy-pages.yml`: a push to `main`, no schedule); a failing gate stops the deploy. The `site-check` workflow runs the gate on pull requests (`.github/workflows/site-check.yml`). Never push: the owner pushes, then checks the live site.
- Never change the repo's visibility, its GitHub Pages settings (the source "GitHub Actions", the custom domain, "Enforce HTTPS") or the rules of its `github-pages` environment: the site's hosting depends on all three.
- `git fetch`, `git pull` and `git ls-remote` are denied in the repo settings: `origin` is SSH, and the standard's rule on git network commands applies (§7). Read a remote fact with an unauthenticated GitHub API GET, under an approved live check.
- No scheduler, lock, database or browser profile uses this working tree. The runtime's no-touch window is in the handoff.

## Project-specific protected paths (never read)

- `.claude/settings.local.json`: the repo-local Claude Code settings, git-ignored. The tracked `.claude/settings.json` is public; read it like any tracked file.
- `.idea/`: the IDE's local state, git-ignored.
- The Zolo asset library, `~/drive-sync/zolo-assets` (a Read deny in the repo settings). Asset work that needs it needs an owner-confirmed item that names it.
- The zolo-flutter repo, which holds the share-link contract, like every other project's repo and runtime (standard §8).

## Deviations from the standard

None.

## Working notes

- Port 8000 may already be taken by another local server: pass `PORT=` (`make serve PORT=8001`), and never stop a server you didn't start. `make check` picks a free port itself.
- Give `curl` a `--max-time`, and stop any background server the session started before the session ends.
- macOS has no `timeout` command: bound a wait with the command's own limit, such as `curl --max-time`.
- Mutation-test a new gate check in a scratch copy of the repo under the runtime's `scratch/`, never in the working tree: the gate finds the site from its own path (`ROOT` in `tests/check_site.py`), so a copy checks itself.
- The gate's share-link checks read every `.html`, `.js`, `.css`, `.json`, `.xml` and `.txt` file the site publishes: its build of `site-files.txt`. A share-scheme string in any of them fails the gate. A file the site doesn't publish isn't read.
- Every file in the working tree must be in `site-files.txt` or internal (the internal ones are those the `site-files.txt` invariant names): any other file fails the gate, tracked or not, at the root or in any folder. Names that start with a dot (`.DS_Store`) are skipped at every depth, except `.well-known/`. So an untracked scratch file or build folder in the working tree fails `make check` until it is listed, moved out of the repo or deleted: keep such files in the runtime's `scratch/`.
