# Roadmap

Plans and status for the zolo-deals.com website. This file is public: it holds no private plans, account details or personal notes.

## Current state

The site is live at `https://zolo-deals.com`: the bilingual EN/HE landing, legal and support pages, the social redirects `/ig/`, `/fb/` and `/tt/`, the share-link fallback `/place/` and the association files for Android App Links and iOS Universal Links. On every push to `main`, GitHub Actions runs the quality gate, then deploys only the files `site-files.txt` lists (item 10). The landing pages show the Zolo 2.0 app (item 12), with the Google Play listing's screenshots in their screenshot carousel (item 13), and every page's link preview is a 1200×630 card in its page's language, the Hebrew card for `/` and `/place/` (item 11). How the site behaves: `docs/SPEC.md`.

- **Conversion to the standard project layout:** done (2026-12-04): a handoff kept outside the repo, this roadmap, `docs/SPEC.md` and a repo `CLAUDE.md` from the template; its ten steps and their outcomes are in this file as of commit `e10b1aa`.
- **Milestone cleanup:** done (2026-12-22): its eight parts and their outcomes are in this file as of commit `34d6c40`.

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
- **Status:** done (2026-12-23)
- **Notes:**
  - Live since the push of `43602c5` on 2026-12-22: the 21 published files it changed were byte-identical live, and `/en/?utm_source=test&fbclid=AbC` opened with only `utm_source=test` left in its address. On 2026-12-23, Google Analytics showed a visit from the source "test".
  - The owner first asked about removing `fbclid` on 2026-11-28.
  - It replaces a decision of 2026-09-15 and 2026-10-19, by which the social redirects kept every incoming parameter (`docs/SPEC.md`, "Redirects and tracking routes"; `CLAUDE.md`, "Invariants", "Tracking routes and query parameters").
- **References:** `docs/SPEC.md` ("Pages and languages", "Redirects and tracking routes", "Share links and `/place/`", "Theme, install buttons and analytics"); `assets/common/query.js`, `assets/common/site.js` and `assets/common/place.js`; the scripts in the language redirects and in `ig/index.html`, `fb/index.html` and `tt/index.html`; `tests/check_site.py`.

1. **The owner approves the plan and texts.** Status: done (2026-12-22)
2. **Build, test and describe it.** Status: done (2026-12-22)
3. **The owner's push, then the live check.** Status: done (2026-12-23)

#### 8. Circular manual carousel navigation
- **Order and why now:** after item 12 and the milestone cleanup: the owner chose it on 2026-12-22. A plan comes first, and it is built only if the owner approves that plan.
- **Desired outcome:** on manual navigation, the screenshot carousel wraps from last to first and from first to last.
- **Dependencies:** the owner's approval of its plan.
- **Acceptance criteria:**
  - The current carousel is inspected first: a CSS scroll-snap scroller on narrow screens (`assets/common/site.css`).
  - No autoplay.
  - Swipe, keyboard, focus and reduced-motion behaviour stay correct.
  - `make check` passes.
- **Status:** dropped (2026-12-22)
- **Notes:** the owner chose "Plan it, then ask" on 2026-12-22. The carousel was inspected, and the owner chose the same day to leave it as it is. The reason and the ruled-out options: `docs/SPEC.md`, "Images and performance".
- **References:** `assets/common/site.css` (the carousel rules).

#### 15. Fix four small open issues
- **Order and why now:** after item 8: the owner chose it on 2026-12-23, and it waits for nothing.
- **Desired outcome:** four small flaws are gone: the social redirects lost the fragment, two redirects named another page as canonical, the 404 page's Hebrew install button was counted as English, and the gate's overflow check could fail without naming the element.
- **Dependencies:** none.
- **Acceptance criteria:**
  - With JavaScript, `/ig/`, `/fb/` and `/tt/` pass on the part of the link after `#`, as the language redirects do.
  - `/accessibility/` and `/delete/` name themselves in their canonical link and `og:url`, as the other redirects do.
  - The 404 page's Hebrew install button sends `language` `he`, and every other install button sends what it sent before.
  - The overflow check names an element that is too wide on an emulated phone.
  - Four inexact code comments, in `place/index.html` (two), `Makefile` and `tests/check_site.py`, say what the code does.
  - `docs/SPEC.md` describes the new behavior in the same commit, each changed check is shown to fail on a planted regression, and `make check` passes.
- **Status:** done (2026-12-23)
- **Notes:** the changed pages and script are live since the push of `5e5b743` on 2026-12-24. Install clicks recorded before it keep the language they were sent with.
- **References:** `docs/SPEC.md` ("Redirects and tracking routes", "Metadata and search", "Theme, install buttons and analytics", "The quality gate").

#### 16. A support page
- **Order and why now:** before item 9's second part, which waits for the published iOS app: the owner chose it on 2026-12-29, and it waits for nothing.
- **Desired outcome:** a short page in English and Hebrew tells people how to reach support, and can stand as the support link on the app's App Store page.
- **Dependencies:** none.
- **Acceptance criteria:**
  - `/en/support/` and `/he/support/` give the support mail address and link to the account deletion and privacy pages, in the texts the owner approved; `/support/` opens the visitor's language.
  - The other localized pages, the 404 page and `/place/` link to it at their bottom.
  - The pages are listed in `site-files.txt` and `sitemap.xml`, and `docs/SPEC.md` describes them in the same commit.
  - The gate checks the pages and the links, each new check is shown to fail on a planted regression, and `make check` passes.
- **Status:** done (2026-12-29)
- **Notes:** the page goes live with the push of the commit that adds it.
- **References:** `docs/SPEC.md` ("Pages and languages"); `check_support_links` in `tests/check_site.py`.

#### 9. iOS links
- **Order and why now:** last, because its second part waits for the published iOS app. The first part came before that: the app's Universal Links need the association file live before the app is published (the owner, 2026-12-23).
- **Desired outcome:** iPhone users get an App Store link, and `/place/` links open the app through Universal Links.
- **Dependencies:** for part 2, a published iOS app, which doesn't exist yet.
- **Acceptance criteria:**
  - Part 1, the association file:
    - `.well-known/apple-app-site-association` is made from `association/apple-app-site-association.template.json` with the real Team ID, covering only `/place` and `/place/`.
    - After deploying, the file is checked through Apple's CDN (`https://app-site-association.cdn-apple.com/a/v1/zolo-deals.com`).
    - `make check` passes.
  - Part 2, the App Store links:
    - App Store links are added to the landing pages' hero and bottom CTAs, and to `/place/` and `404.html`, in English and Hebrew.
    - The texts on `/place/` and `404.html` that name only Android name iPhone too.
    - The URL is added to `STORE_URLS` in `tests/check_site.py`, and the JSON-LD `operatingSystem` is updated.
    - `make check` passes.
- **Status:** blocked (2026-12-04) (on the published iOS app)
- **Notes:** the association file is live since 2026-12-24 (commit `49bf46c`), served with status 200, no redirect and the content type `application/octet-stream`. On 2026-12-25, Apple's CDN returned its content. It names the app by the Apple Team ID, known since 2026-12-23. That the app's ID starts with it is confirmed (2026-12-24): Apple's registration of the app shows it. Apple's CDN requests a domain's file within 24 hours, so a check after a change of the file comes a day after its push. Apple's pages, read on 2026-12-23, don't name the CDN address above.
- **References:** `docs/SPEC.md` ("Android App Links and iOS"); `APPLE_TEAM_ID` and `STORE_URLS` in `tests/check_site.py`.

1. **The association file.** Status: done (2026-12-25)
2. **The App Store links.** Status: blocked (2026-12-04) (on the published iOS app)

## Unscheduled open issues

None.

## About this roadmap

- **Order:** the roadmap lists the work in the order it ran and will run. `### Tasks` holds the items that belong to no milestone phase, with the dropped items where they were closed.
- **Items:** each item gives its order and why now, the desired outcome, dependencies, acceptance criteria, status, notes and references. An item that takes more than one round ends with a numbered list of its parts, each with its own status.
- **Status:** one word and its date, for each item and each part: not started, in progress, paused (started, but not under way now), blocked, awaiting verification, awaiting owner decision, done, dropped (planned work given up; its notes say why) or not applicable (a step that never applied). The date is the day the status was set; for done, the day the work was finished. The details are in the item's notes. At most one item is in progress at a time, and in it at most one part.
- **Hold:** a planned stop is written only in the line under the title.
- **IDs:** an item keeps its number when its place changes, because other records cite it, and a new item takes the next free number. Older records also cite items 1 to 8 by their earlier labels, P0 to P7.
