# Roadmap

Plans and status for the zolo-deals.com website. This file is public: it holds no private plans, account details or personal notes.

## Conversion to the standard project layout

The project is moving to one handoff kept outside the repo, this roadmap, and a repo `CLAUDE.md` built from a template. Each step is its own round; exact wording and every move or deletion are approved before they happen.

| # | Step | Status |
|---|---|---|
| 1 | Paths and names | done: no rename; every share-link contract reference points to `docs/share-link-contract.md` in the zolo-flutter repo |
| 2 | Consolidation and handoff install | done: one consolidated handoff installed outside the repo; the ordered backlog below added |
| 3 | Minimal consistency edits to the repo `CLAUDE.md` | not applicable: step 8 created the repo `CLAUDE.md` from the template |
| 4 | Archive round | done: closed material (earlier handoffs and the step 2 drafts) archived unchanged, outside the repo |
| 5 | Runtime layout | done, together with step 4: a verified full copy first; the standard layout with no exceptions, since no code in this repo reads or writes the runtime; an index maps every moved file from its old path to its new one |
| 6 | Runtime README | done: a map of the private working folder outside the repo: what each part holds, and what is never done there |
| 7 | Backups | done: the working folder outside the repo is copied off this machine every day, keeping each earlier version of a changed file and deleting nothing; the copy was checked file by file |
| 8 | Repo `CLAUDE.md` from the template, with the auto-memory harvest and the repo settings | done: the repo `CLAUDE.md` is installed from the template, together with the repo's Claude Code settings; the earlier auto-memory notes were archived unchanged, outside the repo |
| 9 | SPEC round | done: `docs/SPEC.md` added, written from an inventory of the docs and code and describing the site as it is; `CLAUDE.md` keeps the rules and points to it for behavior |
| 10 | Close-out | not started |

## Backlog

In order of work; the conversion above comes first. Each item gives its order and why now, the desired outcome, dependencies, acceptance criteria, status and references. Status is one of: not started, in progress, blocked, awaiting verification, awaiting decision, done.

### 1. Re-establish the repository and live state (P0)
- **Order and why now:** first, because every later item starts from a known state.
- **Desired outcome:** the checkout, the tags and the live site are known before any change.
- **Dependencies:** none.
- **Acceptance criteria:**
  - The branch, HEAD, working tree and tags are inspected.
  - The quality gate is re-run.
  - After a push, the live site is checked against the repo.
- **Status:** done (2026-11-09).
  - On that date the site served `4651133`, and the GitHub Pages and `site-check` runs for it succeeded.
  - The five tags on GitHub match the local ones.
  - `make check-static`: 1678 passed. `make check`: 2261 passed, 0 failed.
- **References:** tags `v1.0.0` to `v2.1.0`; commits `709fb14` and `4651133`; the session reports of 2026-11-09 (kept outside the repo).

### 10. Publish only the site's public files
- **Order and why now:** before items 2 to 9, because the site served every tracked file, including this roadmap, the tests and the repository's internal instructions. It is independent of items 2 to 9 and of the conversion's remaining steps, and it keeps its number so that the other items keep theirs.
- **Desired outcome:** the site serves only its pages, their assets and the files that crawlers and the app need. Internal files stay readable in the repository on GitHub, and are no longer on the site. Hosting stays on GitHub Pages, at no cost.
- **Dependencies:** the repository's GitHub Pages source set to "GitHub Actions", a one-time settings change made with the first deployment.
- **Acceptance criteria:**
  - A list in the repository names every published file. On every push to `main`, a GitHub Actions workflow runs the quality gate, then deploys exactly the listed files.
  - `make check` runs on a build of the listed files. It fails when a page needs a file the list omits, and when the list names an internal file.
  - After the switch, on the live site:
    - `/CLAUDE.md`, `/docs/ROADMAP.md` and `/tests/check_site.py` return 404;
    - the home page and `/.well-known/assetlinks.json` are byte-identical to the repository's files;
    - an unknown path gets the branded 404 page with status 404, and `/place?id=x` redirects to `/place/?id=x`;
    - the custom domain and HTTPS still work.
  - `CNAME` and `.nojekyll` stay in the repository, unchanged.
- **Status:** done (2026-12-04): the site deploys with GitHub Actions and serves only the files in `site-files.txt`.
  - The first deployment, run 1 of the `deploy-pages` workflow for `f9274e3`, succeeded. The Pages source is "GitHub Actions"; the custom domain `zolo-deals.com` and "Enforce HTTPS" are unchanged.
  - On the live site: `/CLAUDE.md`, `/.claude/settings.json`, `/docs/ROADMAP.md`, `/tests/check_site.py`, `/README.md` and `/site-files.txt` return 404. The home page, `/.well-known/assetlinks.json`, `/place/?id=abc` and `/assets/common/site.css` return 200 and are byte-identical to the files at `f9274e3`. An unknown path gets the branded 404 page with status 404; `/place?id=abc` redirects (301) to `/place/?id=abc`; `http://zolo-deals.com/` redirects to `https://zolo-deals.com/`.
  - At `f9274e3`: `make check-static`: 1683 passed. `make check`: 2266 passed, 0 failed. Planted regressions, run on a copy before the commit, showed that the gate fails when a page needs a file the list omits and when the list names an internal file.
  - `CNAME` and `.nojekyll` are unchanged.
- **References:** `site-files.txt`; `docs/SPEC.md` ("What the site publishes", "Deployment"); `README.md` ("Before deploying"); `.github/workflows/deploy-pages.yml` and `site-check.yml`; `tests/build_site.py`; `site_text_files` in `tests/check_site.py`; the `deploy-pages` run for `f9274e3` on GitHub.

### 11. Link-preview cards
- **Order and why now:** after item 10, and before the conversion's last step and items 2 to 9: the owner chose it on 2026-12-04, and it needs none of them. It keeps its number so that the other items keep theirs.
- **Desired outcome:** every page's link preview shows a dedicated 1200×630 card in its page's language; the home page `/` and the share page `/place/` show the Hebrew card.
- **Dependencies:** the two cards, made outside this repository.
- **Acceptance criteria:**
  - Two JPEG cards, 1200×630 and sRGB, under new file names, listed in `site-files.txt`; the feature graphics stay published at their paths.
  - Every page's `og:image` and `twitter:image` name its language's card, with `og:image:width` 1200 and `og:image:height` 630. `/` and `/place/` name the Hebrew card; `/` carries the Hebrew landing page's `og:title` and `og:description`, and the `og:title` of `/place/` is "שיתפו אתכם בזולו".
  - `make check` passes.
  - After the push, the live pages serve these tags and the cards, and shared links show the cards, allowing for WhatsApp, Facebook and LinkedIn caches.
- **Status:** awaiting verification (2026-12-04): the cards and the preview tags are committed; the live check follows the push.
- **References:** `docs/SPEC.md` ("Share links and `/place/`", "Metadata and search").

### 2. Finish the read-only asset and metadata audit (P1)
- **Order and why now:** second, because the asset system (items 3 to 7) is designed from it.
- **Desired outcome:** an accurate inventory of every page's social metadata and of every image the site uses, with no change to the site.
- **Dependencies:** none for the remaining checks.
- **Acceptance criteria:**
  - **Per route:** `og:title`, `og:description`, `og:url` and `og:image` (with its dimensions and type), the Twitter metadata, canonical and hreflang, and the JSON-LD image references.
  - **Images:** every image reference in HTML, CSS and JS, with each asset's dimensions, size, variants and duplicates.
  - **Asset hygiene:** imagery that shows the previous app version, unreferenced files, and the gate's limits.
  - **`/place/`:** its static link preview, compared with the language of the message that shares it.
  - **Roles:** which files are live dependencies, source masters, store or social-only assets, or unused.
- **Status:** in progress.
  - **Done** (2026-10-12, at `ccb3177`):
    - image references and roles; dimensions, sizes, formats and variants; lineage;
    - imagery of the previous app version; unreferenced files; the gate's limits;
    - the `og:image`, `twitter:image` and JSON-LD image references.
  - **Remaining:** the text metadata per route. The `/place/` link-preview review gave way to the owner's decision in item 11 (2026-12-04).
- **References:** the asset audit report of 2026-10-12 (kept outside the repo); the budgets in `tests/check_site.py` (lines 50–54).

### 3. Propose the smallest coherent asset system, then stop for approval (P2)
- **Order and why now:** third. Nothing is built before the direction is approved.
- **Desired outcome:** an approved proposal for the site's images (the link previews are item 11).
- **Dependencies:** item 2. Other inputs are tracked outside this file.
- **Acceptance criteria:** the proposal covers:
  - the asset families that live pages need;
  - the source and master structure, templates, a deterministic local generator, export formats and dimensions, a manifest, file names and the regeneration command;
  - copy and visual options for the home page;
  - an exact screenshot checklist: screen, app state, language, theme, map and sheet state, orientation and status bar.

  No final design, metadata change or broad asset replacement happens before approval.
- **Status:** blocked.
- **References:** item 2.

### 4. Build the generator and templates (P3)
- **Order and why now:** after item 3 is approved.
- **Desired outcome:** local, reproducible static outputs that work on GitHub Pages:
  - no paid service and no backend;
  - source images replaceable without rebuilding every export by hand;
  - existing file paths kept where practical.
- **Dependencies:** item 3, approved.
- **Acceptance criteria:**
  - One documented command generates the outputs from the masters.
  - Exports are converted to sRGB.
  - Link-preview images are JPEG or PNG (the gate rejects WebP).
  - The tooling is chosen after inspecting what the repository and machine already have, for example local HTML and CSS rendered by headless Chrome, or SVG.
  - `make check` passes.
- **Status:** not started.
- **References:** `tests/check_site.py` line 281.

### 5. Capture current app screenshots (P4)
- **Order and why now:** after item 3, which supplies the checklist.
- **Desired outcome:** authentic screenshots of the current app for every state the checklist names, with no fabricated UI.
- **Dependencies:** item 3's checklist. Other inputs are tracked outside this file.
- **Acceptance criteria:** every checklist entry is captured in each language and theme it names.
- **Status:** blocked.
- **References:** item 3.

### 6. Generate and integrate the final assets (P5)
- **Order and why now:** after items 4 and 5.
- **Desired outcome:** the approved images are live on the site, with matching captions, alt text and metadata.
- **Dependencies:** item 3 (approved), item 4 and item 5.
- **Acceptance criteria:**
  - The outputs are optimised within the gate's budgets: at most 250 KB per landing image, 1000 KB of light-theme payload per landing page, and 40 KB for icons shown at 64 px or less.
  - Captions, alt text and metadata are updated in EN and HE, and the manifest and docs are updated.
  - Semantic tests cover dimensions, route metadata, asset references and outdated content, without pixel-perfect assertions.
  - `make check` passes.
- **Status:** blocked.
- **References:** `tests/check_site.py` lines 50–54; the screenshot captions in `en/index.html` and `he/index.html`.

### 7. Verify, review and deploy (P6)
- **Order and why now:** after item 6.
- **Desired outcome:** the new assets are reviewed, approved and live.
- **Dependencies:** item 6, and approval of the outputs.
- **Acceptance criteria:**
  - `make check-static`, `make check` and `git diff --check` pass.
  - A visual inspection at desktop and narrow mobile widths, in EN and HE, in light and dark.
  - The outputs are approved before the manual push.
  - After the push, the live site, the `/place/` metadata and the rendered link previews are verified, allowing for WhatsApp, Facebook and LinkedIn caches, and the results are recorded.
- **Status:** not started.
- **References:** `README.md` ("Before deploying").

### 8. Circular manual carousel navigation (P7)
- **Order and why now:** independent of items 2 to 7, and only if approved.
- **Desired outcome:** on manual navigation, the screenshot carousel wraps from last to first and from first to last.
- **Dependencies:** a decision to do it.
- **Acceptance criteria:**
  - The current carousel is inspected first: a CSS scroll-snap scroller on narrow screens (`assets/common/site.css`).
  - No autoplay.
  - Swipe, keyboard, focus and reduced-motion behaviour stay correct.
  - `make check` passes.
- **Status:** awaiting decision (not approved).
- **References:** `assets/common/site.css` (the carousel rules).

### 9. iOS links, once an iOS app exists
- **Order and why now:** last, because it waits for an iOS app.
- **Desired outcome:** iPhone users get an App Store link, and `/place/` links open the app through Universal Links.
- **Dependencies:** a real Apple Team ID and a published iOS app. Neither exists.
- **Acceptance criteria:**
  - `.well-known/apple-app-site-association` is made from `association/apple-app-site-association.template.json` with the real Team ID, covering only `/place` and `/place/`.
  - App Store links are added to the landing pages' hero and bottom CTAs.
  - The URL is added to `STORE_URLS` in `tests/check_site.py`, and the JSON-LD `operatingSystem` is updated.
  - After deploying, the file is checked through Apple's CDN (`https://app-site-association.cdn-apple.com/a/v1/zolo-deals.com`).
  - `make check` passes.
- **Status:** blocked.
- **References:** `docs/SPEC.md` ("Android App Links and iOS"); `tests/check_site.py` line 56.

## Unscheduled open issues

- **The social redirects drop the fragment.** With JavaScript, `/ig/`, `/fb/` and `/tt/` keep the incoming query parameters but drop the part of the link after `#` (`ig/index.html:108`, and the same line in `fb/index.html` and `tt/index.html`), while the language redirects keep it (`index.html:98`, and `privacy/index.html:92` and the same line in `terms/`, `delete/` and `accessibility/index.html`). The gate checks neither: it checks only that each redirect lands on a localized page, and that `/` keeps the query (`tests/check_site.py:1314-1320`). A fix needs the owner's decision. Behavior: `docs/SPEC.md`, "Redirects and tracking routes".
- **The language redirects' canonical links differ.** `/`, `/privacy/` and `/terms/` name themselves as canonical, while `/accessibility/` and `/delete/` name the English page, `/en/accessibility/` and `/en/delete/` (`index.html:10`; `privacy/index.html:9`, `terms/index.html:9`, `accessibility/index.html:9` and `delete/index.html:9`). All five pages are `noindex`. The gate checks only that each has exactly one canonical (`tests/check_site.py:250`). Which form is right needs the owner's decision. Behavior: `docs/SPEC.md`, "Metadata and search".
- **The 404 page's Hebrew install button reports English.** The `install_click` event takes its `language` from the page's `lang` attribute (`assets/common/site.js:7` and `:157`), and `404.html` is `lang="en"` (`404.html:2`), so the Google Play button in its Hebrew block (`404.html:110`) sends `language` `en`. The gate expects `en` for both of the page's buttons: it checks each button's `language` against the page's (`tests/check_site.py:1364`). A fix needs the owner's decision. Behavior: `docs/SPEC.md`, "Theme, install buttons and analytics".
