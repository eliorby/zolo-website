# Roadmap

Plans and status for the zolo-deals.com website. This file is public: it holds no private plans, account details or personal notes.

## Current state

The site is live at `https://zolo-deals.com`: the bilingual EN/HE landing and legal pages, the social redirects `/ig/`, `/fb/` and `/tt/`, the share-link fallback `/place/` and the Android App Links file. On every push to `main`, GitHub Actions runs the quality gate, then deploys only the files `site-files.txt` lists (item 10). The landing pages show the Zolo 2.0 app (item 12), with the Google Play listing's screenshots in their screenshot carousel (item 13), and every page's link preview is a 1200×630 card in its page's language, the Hebrew card for `/` and `/place/` (item 11). How the site behaves: `docs/SPEC.md`.

- **Conversion to the standard project layout:** done (2026-12-04): a handoff kept outside the repo, this roadmap, `docs/SPEC.md` and a repo `CLAUDE.md` from the template; its ten steps and their outcomes are in this file as of commit `e10b1aa`.

## Roadmap

### Tasks

#### 1. Re-establish the repository and live state
- **Order and why now:** first, because every later item starts from a known state.
- **Desired outcome:** the checkout, the tags and the live site are known before any change.
- **Dependencies:** none.
- **Acceptance criteria:**
  - The branch, HEAD, working tree and tags are inspected.
  - The quality gate is re-run.
  - After a push, the live site is checked against the repo.
- **Status:** done (2026-11-09)
- **Notes:**
  - On 2026-11-09 the site served `4651133`, and the GitHub Pages and `site-check` runs for it succeeded.
  - The five tags on GitHub match the local ones.
  - `make check-static`: 1678 passed. `make check`: 2261 passed, 0 failed.
- **References:** tags `v1.0.0` to `v2.1.0`; commits `709fb14` and `4651133`; the session reports of 2026-11-09 (kept outside the repo).

#### 10. Publish only the site's public files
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
- **Status:** done (2026-12-04)
- **Notes:** the site deploys with GitHub Actions and serves only the files in `site-files.txt`.
  - The first deployment, run 1 of the `deploy-pages` workflow for `f9274e3`, succeeded. The Pages source is "GitHub Actions"; the custom domain `zolo-deals.com` and "Enforce HTTPS" are unchanged.
  - On the live site: `/CLAUDE.md`, `/.claude/settings.json`, `/docs/ROADMAP.md`, `/tests/check_site.py`, `/README.md` and `/site-files.txt` return 404. The home page, `/.well-known/assetlinks.json`, `/place/?id=abc` and `/assets/common/site.css` return 200 and are byte-identical to the files at `f9274e3`. An unknown path gets the branded 404 page with status 404; `/place?id=abc` redirects (301) to `/place/?id=abc`; `http://zolo-deals.com/` redirects to `https://zolo-deals.com/`.
  - At `f9274e3`: `make check-static`: 1683 passed. `make check`: 2266 passed, 0 failed. Planted regressions, run on a copy before the commit, showed that the gate fails when a page needs a file the list omits and when the list names an internal file.
  - `CNAME` and `.nojekyll` are unchanged.
- **References:** `site-files.txt`; `docs/SPEC.md` ("What the site publishes", "Deployment"); `README.md` ("Before deploying"); `.github/workflows/deploy-pages.yml` and `site-check.yml`; `tests/build_site.py`; `site_text_files` in `tests/check_site.py`; the `deploy-pages` run for `f9274e3` on GitHub.

#### 11. Link-preview cards
- **Order and why now:** after item 10, and before the conversion's last step and items 2 to 9: the owner chose it on 2026-12-04, and it needs none of them. It keeps its number so that the other items keep theirs.
- **Desired outcome:** every page's link preview shows a dedicated 1200×630 card in its page's language; the home page `/` and the share page `/place/` show the Hebrew card.
- **Dependencies:** the two cards, made outside this repository.
- **Acceptance criteria:**
  - Two JPEG cards, 1200×630 and sRGB, under new file names, listed in `site-files.txt`; the feature graphics stay published at their paths.
  - Every page's `og:image` and `twitter:image` name its language's card, with `og:image:width` 1200 and `og:image:height` 630. `/` and `/place/` name the Hebrew card; `/` carries the Hebrew landing page's `og:title` and `og:description`, and the `og:title` of `/place/` is "שיתפו אתכם בזולו".
  - `make check` passes.
  - After the push, the live pages serve these tags and the cards, and shared links show the cards, allowing for WhatsApp, Facebook and LinkedIn caches.
- **Status:** done (2026-12-04)
- **Notes:** the cards and the preview tags are live since the push of 2026-12-04, and the files that push changed were byte-identical live. Shared in WhatsApp, `/place`, `/he` and `/en` showed their cards, and `/` showed the Hebrew card on a second phone; the first phone still showed the preview WhatsApp had stored for `/` before the push. Facebook and LinkedIn were not checked.
- **References:** `docs/SPEC.md` ("Share links and `/place/`", "Metadata and search").

#### 2. Finish the read-only asset and metadata audit
- **Order and why now:** second, because the asset system (items 3 to 7) is designed from it.
- **Desired outcome:** an accurate inventory of every page's social metadata and of every image the site uses, with no change to the site.
- **Dependencies:** none for the remaining checks.
- **Acceptance criteria:**
  - **Per route:** `og:title`, `og:description`, `og:url` and `og:image` (with its dimensions and type), the Twitter metadata, canonical and hreflang, and the JSON-LD image references.
  - **Images:** every image reference in HTML, CSS and JS, with each asset's dimensions, size, variants and duplicates.
  - **Asset hygiene:** imagery that shows the previous app version, unreferenced files, and the gate's limits.
  - **`/place/`:** its static link preview, compared with the language of the message that shares it.
  - **Roles:** which files are live dependencies, source masters, store or social-only assets, or unused.
- **Status:** dropped (2026-12-04)
- **Notes:** item 12 replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist, made outside this repository. The remaining check below lapses with it.
  - **Done** (2026-10-12, at `ccb3177`):
    - image references and roles; dimensions, sizes, formats and variants; lineage;
    - imagery of the previous app version; unreferenced files; the gate's limits;
    - the `og:image`, `twitter:image` and JSON-LD image references.
  - **Remaining:** the text metadata per route. The `/place/` link-preview review gave way to the owner's decision in item 11 (2026-12-04).
- **References:** the asset audit report of 2026-10-12 (kept outside the repo); the budgets in `tests/check_site.py` (lines 50–54).

#### 3. Propose the smallest coherent asset system, then stop for approval
- **Order and why now:** third. Nothing is built before the direction is approved.
- **Desired outcome:** an approved proposal for the site's images (the link previews are item 11).
- **Dependencies:** item 2. Other inputs are tracked outside this file.
- **Acceptance criteria:** the proposal covers:
  - the asset families that live pages need;
  - the source and master structure, templates, a deterministic local generator, export formats and dimensions, a manifest, file names and the regeneration command;
  - copy and visual options for the home page;
  - an exact screenshot checklist: screen, app state, language, theme, map and sheet state, orientation and status bar.

  No final design, metadata change or broad asset replacement happens before approval.
- **Status:** dropped (2026-12-04)
- **Notes:** item 12 replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist, made outside this repository.
- **References:** item 2.

#### 4. Build the generator and templates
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
- **Status:** dropped (2026-12-04)
- **Notes:** item 12 replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist, made outside this repository.
- **References:** `tests/check_site.py` line 281.

#### 5. Capture current app screenshots
- **Order and why now:** after item 3, which supplies the checklist.
- **Desired outcome:** authentic screenshots of the current app for every state the checklist names, with no fabricated UI.
- **Dependencies:** item 3's checklist. Other inputs are tracked outside this file.
- **Acceptance criteria:** every checklist entry is captured in each language and theme it names.
- **Status:** dropped (2026-12-04)
- **Notes:** item 12 replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist, made outside this repository.
- **References:** item 3.

#### 6. Generate and integrate the final assets
- **Order and why now:** after items 4 and 5.
- **Desired outcome:** the approved images are live on the site, with matching captions, alt text and metadata.
- **Dependencies:** item 3 (approved), item 4 and item 5.
- **Acceptance criteria:**
  - The outputs are optimised within the gate's budgets: at most 250 KB per landing image, 1000 KB of light-theme payload per landing page, and 40 KB for icons shown at 64 px or less.
  - Captions, alt text and metadata are updated in EN and HE, and the manifest and docs are updated.
  - Semantic tests cover dimensions, route metadata, asset references and outdated content, without pixel-perfect assertions.
  - `make check` passes.
- **Status:** dropped (2026-12-04)
- **Notes:** item 12 replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist, made outside this repository.
- **References:** `tests/check_site.py` lines 50–54; the screenshot captions in `en/index.html` and `he/index.html`.

#### 7. Verify, review and deploy
- **Order and why now:** after item 6.
- **Desired outcome:** the new assets are reviewed, approved and live.
- **Dependencies:** item 6, and approval of the outputs.
- **Acceptance criteria:**
  - `make check-static`, `make check` and `git diff --check` pass.
  - A visual inspection at desktop and narrow mobile widths, in EN and HE, in light and dark.
  - The outputs are approved before the manual push.
  - After the push, the live site, the `/place/` metadata and the rendered link previews are verified, allowing for WhatsApp, Facebook and LinkedIn caches, and the results are recorded.
- **Status:** dropped (2026-12-04)
- **Notes:** item 12 replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist, made outside this repository.
- **References:** `README.md` ("Before deploying").

#### 12. Apply the 2.0 look
- **Order and why now:** next after the conversion's last step, and before the milestone cleanup and items 8 and 9: the owner chose it on 2026-12-04, with high priority. It replaces items 2 to 7, because the Zolo 2.0 screenshots and graphics already exist.
- **Desired outcome:** the landing pages' screenshot carousel (its slots, captions and look) and their hero show the Zolo 2.0 app in its 2.0 design, in English and Hebrew, live on zolo-deals.com.
- **Dependencies:** the Zolo 2.0 screenshots and graphics, made outside this repository. They exist.
- **Acceptance criteria:**
  - The carousel's slots and the hero show Zolo 2.0 screenshots, each landing page in its own language, with captions and alt text in English and Hebrew.
  - Each new landing image has a light and a dark 2.0 variant, as today's images do; only the link-preview cards are light by design (the owner, 2026-12-05).
  - The published images are converted to sRGB, listed in `site-files.txt` and within the gate's budgets.
  - The metadata images keep their paths; the structured data names the 2.0 banners under new file names, and today's feature graphics stay published, named by no page (the owner, 2026-12-05).
  - `docs/SPEC.md` describes the new images, and `make check-static`, `make check` and `git diff --check` pass.
  - A visual inspection at desktop and narrow mobile widths, in English and Hebrew, in each theme the pages serve.
  - The outputs and the copy are approved before the manual push.
  - After the push, the live landing pages serve the new images.
- **Status:** done (2026-12-06)
- **Notes:** the Zolo 2.0 images, captions and alt text are live since the push of `e10b1aa`.
  - The owner approved the landing pages' renders before the push.
  - After the push, the `deploy-pages` run succeeded; `/en/index.html`, `/he/index.html`, `/assets/common/site.css` and the 30 new images returned 200 and were byte-identical to the files at `e10b1aa`.
  - At `e10b1aa`: `make check-static`: 1707 passed. `make check`: 2290 passed, 0 failed.
- **References:** `docs/SPEC.md` ("Images and performance", "Theme, install buttons and analytics"); `CLAUDE.md` ("Invariants", "Metadata assets keep their paths"); the hero and the screenshot captions in `en/index.html` and `he/index.html`; item 8, the carousel's navigation, stays a separate item.

#### 13. Play screenshot row and hero
- **Order and why now:** after item 12, and before the milestone cleanup: the owner chose it, and its place, on 2026-12-15 and 2026-12-16, with `make check` before the push (the owner, 2026-12-16). The hero stays as it is (see Notes).
- **Desired outcome:** the landing pages' screenshot carousel shows the five Zolo 2.0 screenshots of the Google Play listing, each with a dark version for the dark theme, instead of today's five app screens with HTML captions; the hero, the large image at the top of the landing pages, stays as it is, because it is already made from the Zolo 2.0 framed phone (the owner, 2026-12-16). Both in English and Hebrew, live on zolo-deals.com.
- **Dependencies:** the five Play listing screenshots in English and Hebrew, their dark versions, and the other Zolo 2.0 graphics, made outside this repository. They exist.
- **Acceptance criteria:**
  - The carousel shows the five screenshots in today's order: map live, place, filters, plan, display. Each landing page shows its language's set, light or dark by the page's theme, as today.
  - The carousel's captions are removed: each screenshot's headline is inside the image, and its alt text carries the headline.
  - The hero is made from the Zolo 2.0 screenshots and graphics, each landing page in its own language, with a light and a dark variant.
  - The carousel's images are WebP at their display size. Every new image is converted to sRGB, listed in `site-files.txt` and within the gate's budgets.
  - `docs/SPEC.md` describes the new images, and `make check-static`, `make check` and `git diff --check` pass.
  - A visual inspection of both landing pages at desktop and narrow mobile widths, in English and Hebrew, light and dark.
  - The outputs are approved before the manual push.
  - After the push, the live landing pages serve the new images.
- **Status:** done (2026-12-16)
- **Notes:** the carousel shows the Google Play listing's screenshots in English and Hebrew, light and dark, live since the push of `8d98191`; the hero stays as it is, because it is already made from the Zolo 2.0 framed phone (the owner, 2026-12-16).
- **References:** item 12; the hero and the screenshot carousel in `en/index.html` and `he/index.html`; `docs/SPEC.md` ("Images and performance"); item 8, the carousel's navigation, stays a separate item.

#### 14. Keep only our own query parameters
- **Order and why now:** after item 13 and before the milestone cleanup: the owner chose it, and its place, on 2026-12-17.
- **Desired outcome:** the address a visitor sees on the site keeps only the site's own query parameters and loses every other one, such as the `fbclid` that Facebook adds to links. The site's own are the campaign parameters, `utm_*`, and, on `/place/`, the share link's `id` and `deal`.
- **Dependencies:** none outside this repository.
- **Acceptance criteria:**
  - With JavaScript, no page or redirect of the site leaves another parameter in the address, and the `utm_*` parameters keep their values.
  - `/place/` keeps `id` and `deal`, and still reads every link as the share-link contract says.
  - Google Analytics still records each visit with its `utm_*` campaign data.
  - Each page keeps the canonical link it has today.
  - Without JavaScript a static page can't change its address: `docs/SPEC.md` names that limit.
  - `docs/SPEC.md` and `CLAUDE.md` describe the new behavior in the same commit, `CLAUDE.md` in the exact text the owner approved.
  - The gate checks the new behavior, each new check is shown to fail on a planted regression, and `make check` passes.
  - After the push, the live site behaves this way.
- **Status:** awaiting verification (2026-12-22)
- **Notes:**
  - Live since the push of `43602c5` on 2026-12-22: the 21 published files it changed were byte-identical live, and `/en/?utm_source=test&fbclid=AbC` opened with only `utm_source=test` left in its address. One check is open: that Google Analytics shows this visit under the source "test".
  - The owner first asked about removing `fbclid` on 2026-11-28.
  - It replaces a decision of 2026-09-15 and 2026-10-19, by which the social redirects kept every incoming parameter (`docs/SPEC.md`, "Redirects and tracking routes"; `CLAUDE.md`, "Invariants", "Tracking routes and query parameters").
- **References:** `docs/SPEC.md` ("Pages and languages", "Redirects and tracking routes", "Share links and `/place/`", "Theme, install buttons and analytics"); `assets/common/query.js`, `assets/common/site.js` and `assets/common/place.js`; the scripts in the language redirects and in `ig/index.html`, `fb/index.html` and `tt/index.html`; `tests/check_site.py`.

1. **The owner approves the plan and texts.** Status: done (2026-12-22)
2. **Build, test and describe it.** Status: done (2026-12-22)
3. **The owner's push, then the live check.** Status: awaiting verification (2026-12-22)

### Milestone cleanup
The cleanup at the end of the conversion milestone, part by part, after item 14.

1. **Retrospective.** Status: done (2026-12-22)
2. **Inventory and fixes.** Status: done (2026-12-22)
3. **Planning notes outside the repo.** Status: done (2026-12-22)
4. **Review notes outside the repo.** Status: done (2026-12-22)
5. **Apply the approved moves and fixes.** Status: done (2026-12-22)
6. **Auto-memory.** Status: not applicable (2026-12-22)
7. **Cross-project lessons and records.** Status: not started (2026-12-22)
8. **Fresh start.** Status: not started (2026-12-22)

### Tasks

#### 8. Circular manual carousel navigation
- **Order and why now:** after item 12 and the milestone cleanup: the owner chose it on 2026-12-22. A plan comes first, and it is built only if the owner approves that plan.
- **Desired outcome:** on manual navigation, the screenshot carousel wraps from last to first and from first to last.
- **Dependencies:** the owner's approval of its plan.
- **Acceptance criteria:**
  - The current carousel is inspected first: a CSS scroll-snap scroller on narrow screens (`assets/common/site.css`).
  - No autoplay.
  - Swipe, keyboard, focus and reduced-motion behaviour stay correct.
  - `make check` passes.
- **Status:** not started (2026-12-22)
- **Notes:** the owner chose "Plan it, then ask" on 2026-12-22: after the milestone cleanup, the carousel is inspected and the owner gets a short plan. No build is approved.
- **References:** `assets/common/site.css` (the carousel rules).

#### 9. iOS links, once an iOS app exists
- **Order and why now:** last, because it waits for an iOS app.
- **Desired outcome:** iPhone users get an App Store link, and `/place/` links open the app through Universal Links.
- **Dependencies:** a real Apple Team ID and a published iOS app. Neither exists.
- **Acceptance criteria:**
  - `.well-known/apple-app-site-association` is made from `association/apple-app-site-association.template.json` with the real Team ID, covering only `/place` and `/place/`.
  - App Store links are added to the landing pages' hero and bottom CTAs.
  - The URL is added to `STORE_URLS` in `tests/check_site.py`, and the JSON-LD `operatingSystem` is updated.
  - After deploying, the file is checked through Apple's CDN (`https://app-site-association.cdn-apple.com/a/v1/zolo-deals.com`).
  - `make check` passes.
- **Status:** blocked (2026-12-04)
- **Notes:** it waits for a real Apple Team ID and a published iOS app.
- **References:** `docs/SPEC.md` ("Android App Links and iOS"); `tests/check_site.py` line 56.

## Unscheduled open issues

- **The social redirects drop the fragment.** With JavaScript, `/ig/`, `/fb/` and `/tt/` pass on the site's own query parameters but drop the part of the link after `#` (`ig/index.html:109`, and the same line in `fb/index.html` and `tt/index.html`), while the language redirects keep it (`index.html:99`, and `privacy/index.html:93` and the same line in `terms/`, `delete/` and `accessibility/index.html`). The gate checks that the language redirects keep it (`tests/check_site.py:1304`), and compares only the path and the query for the social redirects (`tests/check_site.py:1301-1302`), so it checks nothing about their lost fragment. A fix needs the owner's decision. Behavior: `docs/SPEC.md`, "Redirects and tracking routes".
- **The language redirects' canonical links differ.** `/`, `/privacy/` and `/terms/` name themselves as canonical, while `/accessibility/` and `/delete/` name the English page, `/en/accessibility/` and `/en/delete/` (`index.html:10`; `privacy/index.html:9`, `terms/index.html:9`, `accessibility/index.html:9` and `delete/index.html:9`). All five pages are `noindex`. The gate checks only that each has exactly one canonical (`tests/check_site.py:250`). Which form is right needs the owner's decision. Behavior: `docs/SPEC.md`, "Metadata and search".
- **The 404 page's Hebrew install button reports English.** The `install_click` event takes its `language` from the page's `lang` attribute (`assets/common/site.js:7` and `:157`), and `404.html` is `lang="en"` (`404.html:2`), so the Google Play button in its Hebrew block (`404.html:111`) sends `language` `en`. The gate expects `en` for both of the page's buttons: it checks each button's `language` against the page's (`tests/check_site.py:1576`). A fix needs the owner's decision. Behavior: `docs/SPEC.md`, "Theme, install buttons and analytics".
- **Four code comments are inexact.** `place/index.html:5` says nothing from the URL is written into the page, without the one exception that `assets/common/place.js:12-13` names: the validated `id` and `deal` reach the `href` of the Android "Open in Zolo" button. `Makefile:7` and `tests/check_site.py:5` call `--static` "static checks only", though it also runs the list, build and local-server checks. `place/index.html:36` calls the link-preview text bilingual, though only the description is (`place/index.html:37-38`): the preview title, `og:title`, is Hebrew only (`:34`), and the page's `<title>` is English (`:33`). The behavior is described in `docs/SPEC.md`, "Share links and `/place/`" and "The quality gate".
- **The gate's overflow check can fail without naming the element.** The check rightly fails when a page is wider than its screen (`tests/check_site.py:1150` and `:1558`, `scrollWidth` over `clientWidth`). But it names only the elements that stick out of `window.innerWidth` (`tests/check_site.py:730` and `:740`). Below 700 px the gate emulates a phone (`tests/check_site.py:894`), where `window.innerWidth` can grow with the content that is too wide, so the list of elements can be empty. Comparing with `document.documentElement.clientWidth` would name them. The gap costs search time, not safety. A fix needs the owner's decision. What the check covers: `docs/SPEC.md`, "The quality gate".

## About this roadmap

- **Order:** the roadmap lists the work in the order it ran and will run, so `### Tasks`, the items that belong to no milestone phase, appears twice. The group before the milestone cleanup holds the items done or to be done before it, in that order, with the dropped items where they were closed; the group after it holds the items that wait for the cleanup, in the order they will be done.
- **Items:** each item gives its order and why now, the desired outcome, dependencies, acceptance criteria, status, notes and references. An item that takes more than one round ends with a numbered list of its parts, each with its own status; the milestone cleanup is such a list.
- **Status:** one word and its date, for each item and each part: not started, in progress, paused (started, but not under way now), blocked, awaiting verification, awaiting owner decision, done, dropped (planned work given up; its notes say why) or not applicable (a step that never applied). The date is the day the status was set; for done, the day the work was finished. The details are in the item's notes. At most one item is in progress at a time, and in it at most one part.
- **Hold:** a planned stop is written only in the line under the title.
- **IDs:** an item keeps its number when its place changes, because other records cite it, and a new item takes the next free number. Older records also cite items 1 to 8 by their earlier labels, P0 to P7.
