# zolo-deals.com: specification

How the site behaves, and why. This document is normative: a change to the site's behavior updates it in the same commit. It describes what visitors, crawlers, the Zolo app and the deployment can observe, as the code implements it.

Other files are the authority for their own facts, and this document points to them:
- share links: the app's contract, `docs/share-link-contract.md` in the zolo-flutter repo;
- the list of published files: `site-files.txt`;
- the workflows' settings: `.github/workflows/deploy-pages.yml` and `.github/workflows/site-check.yml`;
- the quality gate's options: the docstring of `tests/check_site.py`;
- setup and commands: `README.md`;
- plans, their status and open issues: `docs/ROADMAP.md`.

Each decision gives its status, its reason, and its source and date: the owner's decision of a date, or a file or commit in this repository. Where a decision's record is kept outside this repository, the text says so. The options a decision rules out follow it, one line each: "Not X: <reason>."

## What the site is

The public website of the Zolo app. It serves:
- the landing pages `/en/` and `/he/`;
- the legal pages in both languages: privacy, terms, account deletion and accessibility (`/en/privacy/`, `/en/terms/`, `/en/delete/` and `/en/accessibility/`, and the same paths under `/he/`);
- the support page in both languages (`/en/support/` and `/he/support/`);
- the language redirects `/`, `/privacy/`, `/terms/`, `/delete/`, `/accessibility/` and `/support/`;
- the social redirects `/ig/`, `/fb/` and `/tt/`;
- the share-link fallback `/place/`;
- the 404 page;
- the files for crawlers and the apps: `robots.txt`, `sitemap.xml`, `/.well-known/assetlinks.json` and `/.well-known/apple-app-site-association`.

Its readers are people deciding whether to install the app, people who open a shared link without the app, and search and social crawlers. The site links to one app store, Google Play.

## Hosting and domain

The site is static files that GitHub Pages serves at `https://zolo-deals.com`, at no cost. Nothing runs on a server for it: there is no backend, no server-side or runtime rendering and no server function, and every image is a committed static file.

**Decided** (2026-10-19, and the owner's decision of 2026-11-09 for the free plan; the records are kept outside this repo): static files only, on GitHub Pages's free plan. Reason: the site needs no backend, and untrusted URL input changes what a page shows only on `/place/`, one small validated page.
- Not paid hosting, a server function or runtime rendering of link previews: the site needs none of them.

`https://zolo-deals.com` is the site's one host: every canonical URL, link preview, share link and both association files (Android's and Apple's) use it. Other hosts redirect to it; that redirect is configured outside this repository, and nothing in this repository checks it.

**Decided** (2026-10-19; the record is kept outside this repo): one host. Reason: one host for search, share links and App Links.

GitHub Pages serves the site over HTTPS: `http://zolo-deals.com/` redirects to `https://zolo-deals.com/` (the owner's live check of 2026-12-04, recorded in `docs/ROADMAP.md`, item 10). The custom domain, "Enforce HTTPS" and the Pages source are settings of the repository on GitHub, not files in it.

The Pages source is "GitHub Actions": the site is the build that the `deploy-pages` workflow uploads ("Deployment").

**Decided** (the owner's decision of 2026-12-04): the Pages source is "GitHub Actions"; the other Pages settings stay as they are. Reason: an Actions deployment serves only the build the workflow uploads, while publishing from the branch root serves every tracked file.

`CNAME`, which holds exactly `zolo-deals.com`, and `.nojekyll` stay in the repository and are not published. The Actions deployment reads neither: the custom domain is a Pages setting, and the deployment publishes the build as it is. They are what publishing from the branch root would need: `CNAME` for the custom domain, and `.nojekyll` so that Pages publishes `.well-known/`. The gate checks that `CNAME` holds the site's host and that `.nojekyll` exists.

**Decided** (the owner's decision of 2026-12-04): both stay in the repository, unchanged and unpublished.
- Not publishing them: neither has a function on an Actions deployment.
- Not deleting them: publishing from the branch root would need a commit that restores them.

## What the site publishes

`site-files.txt` lists every file the site serves, one path per line, relative to the repository root. A file it doesn't list is not served. The list never names a file internal to the repository: `CLAUDE.md`, `README.md`, `Makefile`, `CNAME`, the list itself, anything in `docs/`, `tests/` or `association/`, and any path in which a name starts with a dot, except the top-level folder `.well-known/` (`is_internal` in `tests/check_site.py`).

- **Format:** lines that start with `#` and blank lines are skipped. Every other line is a plain relative path: not absolute, with no `..`, no backslash and no leading or trailing space. The list is sorted and names no file twice. Each listed path is a regular file of the repository, reached through no symbolic link.
- **Required entries:** every page, and six files that the checks read or that crawlers and the apps fetch: `.well-known/apple-app-site-association`, `.well-known/assetlinks.json`, `assets/common/place.js`, `assets/common/query.js`, `robots.txt` and `sitemap.xml`.
- **The build:** `tests/build_site.py` copies each listed file, and nothing else, to the same path in a folder that is missing or empty. It sets every folder to mode 755 and every file to mode 644, whatever the umask: Pages rejects an artifact whose files aren't readable.
- **Files no page uses:** 51 listed files are used by no published page, script or stylesheet: the two App Store badges, four of the six Google Play badge files, the three `assets/common/ic_launcher*.webp` icons, the two feature graphics `assets/en/zolo_feature_graphic_en.jpg` and `assets/he/zolo_feature_graphic_he.jpg`, the 20 landing images that the Zolo 2.0 images replaced (`map_01_*`, `map_02_*` and `place_details_*` under `assets/en/` and `assets/he/`), and the 20 screenshots that the Google Play listing's screenshots replaced in the screenshot row (`<screen>_<lang>_<theme>_v1.webp` for `map_live`, `place`, `filters`, `plan` and `display`, under `assets/en/` and `assets/he/`). They stay published: other sites may link to them directly.

**Decided** (the owner's decision of 2026-12-04; commit `9aaaec2`): an allowlist, one line per file, read by the build, the gate and people. Reason: a file that isn't listed isn't published, so an internal file can't reach the site by accident, and publishing a page or an asset is a visible one-line change.
- Not a denylist: it publishes whatever nobody thought to exclude.
- Not folder entries: a folder entry copies whatever lies in the folder where the build runs, untracked files included, and hides what a commit publishes.
- Not publishing `README.md`, the Apple template, `.gitignore`, `Makefile` or `site-check.yml`: none of them has a reader on the site, and each would need its own list line and an exception in the gate.

## Deployment

A push to `main` runs the `deploy-pages` workflow (`.github/workflows/deploy-pages.yml`). It has no other trigger: no pull request, no manual trigger and no schedule.

- **Job `build`:** it checks out the commit, runs the quality gate (`python3 tests/check_site.py`), builds the listed files into `_site` (`python3 tests/build_site.py _site`), uploads `_site` as the Pages artifact, and checks the uploaded archive (`python3 tests/build_site.py --check-archive`).
- **Job `deploy`:** it starts only when `build` succeeds, and deploys the artifact to GitHub Pages.
- **A failure deploys nothing:** a failing gate or archive check fails `build`, so `deploy` doesn't start and the site keeps its previous version.
- **The upload:** its `path` is `_site`, so it uploads the build and nothing else, and it sets `include-hidden-files: true`: without that, the upload action leaves `.well-known/` out, and Android App Links and iOS Universal Links stop verifying.
- **The archive check:** it reads the archive that the upload action packed (`$RUNNER_TEMP/artifact.tar`) and fails unless the archive holds every listed file with the repository's bytes, and nothing else but folders. A link or any other kind of member fails it, and so does a missing archive. If a version of the upload action packs its archive elsewhere, the check fails on the missing file, and nothing deploys until someone has read that version's `action.yml`.
- **Safety settings:** each job has only the permissions it needs, every action is pinned to a fixed commit, the checkout keeps no credentials, and one deployment runs at a time, with a running one never cancelled. The values are in the workflow file.

The `site-check` workflow (`.github/workflows/site-check.yml`) runs the same gate on every pull request. A push to `main` runs the gate once, inside `deploy-pages`.

**Decided** (the owner's decision of 2026-12-04; commit `0081435`): the gate is the deploy workflow's own step, before the build, and `site-check` checks pull requests only. Reason: a deployment can't go out broken, and one gate run per push leaves one result to read.
- Not the gate twice on every push, in both workflows: two results to read for one push.
- Not a deployment without the gate: a broken commit, or a wrong list, would reach the site unchecked.
- Not a pull-request trigger on `deploy-pages`: a pull request never starts a job with deploy permissions.
- Not a manual trigger: a push to `main` stays the one way to deploy.
- Not `actions/configure-pages`: the smallest design, and the deployment works without it.
- Not a gate check of the workflow's build and upload lines in place of the archive check: such a check knows only the lines someone thought of, while the archive check reads what was uploaded, whatever made it differ.

## Pages and languages

Every page under `/en/` has a counterpart at the same path under `/he/`, and the other way round. Hebrew pages are `lang="he" dir="rtl"`, with a Hebrew title and Hebrew button labels; English pages are `lang="en"`, left to right.

**Language redirects.** `/`, `/privacy/`, `/terms/`, `/delete/`, `/accessibility/` and `/support/` pick a language and replace themselves with the matching page under `/en/` or `/he/`, keeping the site's own query parameters (below) and the fragment. They pick, in this order: the saved preference (`preferredLang` in the browser's local storage); Hebrew, when one of the browser's languages is `he` or starts with `he-`; English. Without JavaScript they refresh to the English page. They also show links to both languages.

**The saved preference.** With JavaScript, each localized page saves its own language as the preference when it loads, so a returning visitor's language redirect follows it.

**The language toggle** on the localized pages goes to the counterpart page, keeping the site's own query parameters (below) and the fragment, and saves the new language as the preference. It maps `/en/<rest>` to `/he/<rest>` and back, adding a trailing slash when the path has none, and any other path to `/en/` or `/he/`.

**The support page** gives the support mail address, `support@zolo-deals.com`, and links to the account deletion and privacy pages of its language. The other localized pages, the 404 page and `/place/` link to it in the row of links at their bottom.

**Decided** (2026-12-29, the owner; the record is kept outside this repo): a short support page of its own, at `/support/`. Reason: the App Store asks for a support link that leads to real contact details, and the site had no page for it.

**The site's own query parameters.** With JavaScript, every page and redirect keeps only the site's own query parameters in its address. It removes every other one, such as the `fbclid` that Facebook adds to links, and the `gclid`, `gbraid` and `wbraid` of Google Ads. The decision and its reasons: "Redirects and tracking routes".
- **Ours:** every parameter whose name starts with `utm_`, on every page; and `id` and `deal`, only on the exact path `/place/`.
- **Names** are compared decoded, as `place.js` reads them, and are case-sensitive: `%69d` is `id`, and `UTM_SOURCE` isn't ours. A name with malformed encoding isn't ours.
- **What stays** is the site's own parameters, byte for byte and in their order, repeated ones included, with the path and the fragment. The script never decodes a value. When no parameter is left, the `?` goes too.
- **How and when:** `assets/common/query.js` loads synchronously in `<head>` and replaces the address in place, with no reload and no new history entry; when there is nothing to remove, it does nothing. It runs before the Google tag, which can count a later change of the address as a second page view. On `/place/` it runs after `place.js`, which decides on the link as it arrived. The redirects' own scripts and the language toggle read the address later, so they pass on the cleaned one.
- **Limits:** without JavaScript, or when `query.js` fails to load, the address stays as it arrived ("Known limits").

## Redirects and tracking routes

`/ig/`, `/fb/` and `/tt/` are the social redirects for Instagram, Facebook and TikTok. They pick the language like the language redirects. Each names four UTM defaults:

| Route | `utm_source` | `utm_medium` | `utm_campaign` | `utm_content` |
|---|---|---|---|---|
| `/ig/` | `instagram` | `social` | `launch` | `bio` |
| `/fb/` | `facebook` | `social` | `launch` | `page` |
| `/tt/` | `tiktok` | `social` | `launch` | `bio` |

- **With JavaScript:** the route keeps the site's own query parameters ("Pages and languages"), adds each default they lack, and replaces itself with `/en/` or `/he/`, that query, re-encoded by the browser's `URLSearchParams`, and the fragment (the part of the URL after `#`).
- **Without JavaScript:** the route refreshes to `/en/` with the four defaults, and the incoming parameters are lost ("Known limits"). Its links to both languages carry the defaults.

**Decided** (2026-12-17 and 2026-12-22, the owner; it replaces a decision of 2026-09-15 and 2026-10-19): the site keeps only its own query parameters, the tracking routes add their defaults to them, and that logic stays on `zolo-deals.com`. Reason: a clean address, and attribution without account-side logic. Not keeping every incoming parameter, as before: `fbclid` and the like stayed in the visible address. Not removing them after the Google tag has loaded: Analytics can count the change as a second page view.

## Share links and `/place/`

The Zolo app shares one kind of link: `https://zolo-deals.com/place/?id=<placeId>[&deal=<dealKey>]`. The app owns its contract, `docs/share-link-contract.md` in the zolo-flutter repo, which sets the rules for `id`, `deal`, other parameters, encoding, length and the fragment. `assets/common/place.js` and the share constants at the top of `tests/check_site.py` mirror it. `assets/common/query.js` names `id` and `deal` too: a parameter that the contract adds must be added there as well, or the address loses it.

When the app is installed and its App Links are verified, Android opens the link in the app; the app's intent filter limits that to `/place` and `/place/` (the app's behavior, not checked here). Otherwise the browser shows `/place/`, a static page.

**What the page shows.** `place.js` reads the link and selects one of four static messages, each in English and Hebrew:
- **place:** a valid link without `deal`;
- **deal:** a valid link with `deal`;
- **invalid:** any other link: the generic message, with a notice that the link looks incomplete;
- **generic:** without JavaScript.

A link counts as valid only on the exact path `/place/`: `/place/index.html?id=…` shows the invalid message. A link that only someone else's parameter breaks, by its malformed encoding or its length, shows the invalid message when it is opened and the shared place or deal after a reload: by then the address has lost that parameter. Exactly one `<h1>` is visible. The site never looks up a place or a deal: it has no data access.

**Nothing from the URL is written into the page** as text or markup. `place.js` sets attributes on `<html>` (`data-share`, `data-lang`, `lang`, `dir`) and the document title from its own fixed values, and the page's CSS shows the matching copy. The link's validated `id` and `deal` reach exactly one attribute: the `href` of the Android "Open in Zolo" button.

- **"Open in Zolo":** shown only on an Android browser with a valid link. Its `intent://` URL has a fixed host, path, package (`com.zolo.deals`) and Google Play fallback, and carries only the validated `id` and `deal`. The visitor taps it: the page never opens the app by itself, has no deferred deep linking and never navigates on its own. On iPhone and desktop browsers it stays hidden, and the page shows no App Store link.
- **Google Play:** one badge per language block, visible without scrolling, with the placement `share` ("Theme, install buttons and analytics"). A link to that language's home page (`/en/` or `/he/`) keeps the page from being a dead end, and the brand links to `/`.
- **Language:** in this order, the saved preference, Hebrew when the browser prefers it, and English, as on the language redirects. The page's own language toggle switches the copy in place, leaves the address as it is, saves the preference and keeps focus on the toggle; the theme label follows the language.
- **Before the page is drawn:** `place.js` loads synchronously in `<head>`, so the language and the message are set before the page is drawn, and so is a saved dark or light theme.
- **Without JavaScript:** English, the generic message, the Google Play badge visible without scrolling, and no buttons: the theme, language and "Open in Zolo" buttons need JavaScript and are hidden.
- **Keyboard:** the Tab order is skip link, theme, language, "Open in Zolo", Google Play, and a focused "Open in Zolo" or Google Play link shows an outline.

**Out of search.** `/place/` is `noindex,follow`; its canonical and `og:url` are `https://zolo-deals.com/place/` for every shared link; it has no hreflang; it isn't in `sitemap.xml`; and `robots.txt` lets crawlers fetch it, so they see the noindex.

**One static link preview** for every shared link: the Hebrew title "שיתפו אתכם בזולו", a description in English and Hebrew, and the Hebrew link-preview card at 1200×630. A Hebrew page switches its document title to Hebrew at run time, but link-preview crawlers don't run JavaScript, so they always see the static set.

**Other paths.** `/place?id=…` redirects (301) to `/place/?id=…` with the query intact ("The 404 page"), and every path below `/place/`, such as `/place/<id>/<deal>`, gets the 404 page.

**Decided** (2026-09-26; the app's contract): one language-neutral share link, owned by the app. Reason: the app is the only producer of share links.
- Not `/en/place/`, `/he/place/`, `/p/`, `/share/`, a `zolo://` scheme, Firebase Dynamic Links or a path-encoded id: one scheme, and the gate rejects competing ones in the published files.
- Not per-place or per-deal link previews, and not localized share routes (2026-10-19): crawlers don't run JavaScript on a static host.

**Decided** (2026-09-26; commit `ccb3177`): a static `/place/` page with static copy and the behavior above. Reason: a static host, no data access, and nothing from the URL in the page.
- Not Firebase or Firestore reads: the page has no data access by design.
- Not an indexable `/place/`, a sitemap entry, hreflang or a `robots.txt` rule that blocks it: crawlers must see the noindex.
- Not the site-wide language toggle (`data-lang-btn`): it navigates away from the shared URL.

**Decided** (2026-12-04; the record is kept outside this repo): the share page's link preview is Hebrew: the Hebrew card, unchanged, and the Hebrew title. Reason: a card's map and markers show one language, and almost all of the app's users are Israeli.
- Not a bilingual or language-neutral card: the bilingual versions didn't look good.

## Android App Links and iOS

`/.well-known/assetlinks.json` holds one statement: the relation `delegate_permission/common.handle_all_urls` only, for the Android app `com.zolo.deals`, with exactly one certificate fingerprint, that of the app's Google Play App Signing certificate. It names no other app and has no other field. The fingerprint's value is in the file and in `PLAY_SIGNING_SHA256` in `tests/check_site.py`; the gate requires the two to match, and rejects known example values and the upload key.

The file is served with status 200 as `application/json`, with no redirect. The gate checks that on its local server; on production, the owner's live check of 2026-12-04 found the file served with status 200 and byte-identical to the repository's (`docs/ROADMAP.md`, item 10). `.well-known/` publishes only association files, and no Apple file sits at a legacy path.

Digital Asset Links can't limit paths: the app's intent filter limits its App Links to `/place` and `/place/` (the app's behavior). Nothing in this repository checks App Links on a device ("Known limits").

**Decided** (2026-09-26 and 2026-10-19; the records are kept outside this repo): Android App Links for `com.zolo.deals`, with the Play App Signing certificate. Reason: Digital Asset Links can't limit paths, and the app's intent filter limits its App Links to `/place` and `/place/`.
- Not the upload key's or a debug key's fingerprint: the app installed from Google Play is signed with the App Signing certificate.

**iOS.** `/.well-known/apple-app-site-association` names one app, `6H7GYH658Z.com.zolo.deals`: the Apple Team ID, then the bundle ID. It claims only `/place` and `/place/`, each requiring `?id=`. It is the template, `association/apple-app-site-association.template.json`, with the Team ID filled in; the template is not published. The Team ID's value is in the file and in `APPLE_TEAM_ID` in `tests/check_site.py`; the gate requires the two to match, and rejects a placeholder Team ID, any other app or path, legacy path rules, any other field in `applinks` or in the app's entry, and an App Store link in any published page.

That the app's ID starts with the Team ID is confirmed (2026-12-24): Apple's registration of the app shows it.

The file has no extension, and Apple asks for HTTPS and no redirect. The gate checks on its local server that it is served with status 200, no redirect and its own bytes. It checks no content type: Apple's pages, read on 2026-12-23, name none, and the local server's says nothing about GitHub Pages', which sent the file as `application/octet-stream` in the owner's live check of 2026-12-24. The file takes effect only on an iPhone that has the app, and no iOS app is published yet (`docs/ROADMAP.md`, item 9).

**Decided** (2026-09-26, and the owner's decisions of 2026-12-23 and 2026-12-24 to publish the association file before the app; the records are kept outside this repo): the association file is published with the real Team ID, before the app is registered with Apple, and there is no App Store link until the iOS app is published. Reason: the app's Universal Links need the file live before the app is published, and the file does nothing until an app uses it.
- Not a placeholder association file: it is invalid. Not an App Store URL.

## Metadata and search

**Indexable pages.** The twelve localized pages are indexable. Each has:
- one canonical link, its own URL, and an `og:url` equal to it;
- hreflang links for exactly `en`, `he` and `x-default`, where `x-default` is the language redirect of its section (`/`, `/privacy/`, `/terms/`, `/delete/`, `/accessibility/` or `/support/`);
- `og:locale` `en_US` or `he_IL`, `twitter:card` `summary_large_image`, and the full Open Graph set;
- its own language's link-preview card as the preview image: `assets/en/zolo_link_preview_v1_en.jpg` or `assets/he/zolo_link_preview_v1_he.jpg`.

**Helper pages.** The language redirects, the social redirects, `/place/` and the 404 page are `noindex,follow`. The redirects carry a full Open Graph set with the English link-preview card, except `/`, whose set has the Hebrew landing page's title and description and the Hebrew card. Each redirect names itself: its canonical link and its `og:url` are its own URL.

**Preview images** are 1200×630, JPEG or PNG. The two link-preview cards, the two feature graphics, the two Zolo 2.0 banners, `assets/common/icon_zolo.png` (the logo in the structured data) and `/favicon.ico` keep their paths: social and search caches hold their absolute URLs, so a changed preview image gets a new file name. The feature graphics are no longer preview images, and no page names them.

**Structured data.** Each landing page has one JSON-LD block with an `Organization` (its logo and the three social profiles) and a `MobileApplication` (Android, the Google Play install URL, a free offer in ILS, the page's own URL, and as its image its own language's Zolo 2.0 banner, a 1024×500 JPEG: `assets/en/zolo_feature_graphic_v2_en.jpg` or `assets/he/zolo_feature_graphic_v2_he.jpg`).

**`sitemap.xml`** lists exactly the twelve indexable pages, each with `en`, `he` and `x-default` alternates that include itself, and no `lastmod` in the future. It is edited by hand. **`robots.txt`** allows everything, names the sitemap and disallows nothing.

**Decided** (2026-09-15; `tests/check_site.py`, `check_page_metadata`): link-preview images are JPEG or PNG.
- Not WebP: social scrapers need JPEG or PNG.

**Decided** (2026-12-04; the record is kept outside this repo): link previews are dedicated 1200×630 cards under new file names, and the home page `/` previews in Hebrew. Reason: chat apps and social sites show that shape, caches keep a preview image under its URL, and almost all of the app's users are Israeli.
- Not the 1024×500 Google Play feature graphic.
- Not a new card under an old file name: caches would keep showing the old one.

**Decided** (2026-12-05, the owner; the record is kept outside this repo): the structured data names the Zolo 2.0 banners under new file names, and the old feature graphics stay published at their paths. Reason: search caches keep an image under its URL.
- Not a 2.0 banner under an old file name: caches would keep showing the old one.

**Decided** (2026-12-23, the owner; the record is kept outside this repo): every redirect names itself as its canonical link. Reason: the redirects behave alike.
- Not the English page, which `/accessibility/` and `/delete/` named: the other redirects name themselves.

## Images and performance

- **Formats:** the landing pages' screenshots, mockups and logo are WebP, with no fallback. Light and dark variants are `<picture>` pairs, so a browser downloads one of them, and a script sets the hero's background image for the current theme.
- **The landing images:** each landing page shows the Zolo 2.0 app in its own language, each picture in a light and a dark variant. The hero shows the app in a phone frame (`place_<lang>_<theme>_mockup_v1.webp`, 840×1777, with real transparency, which the hero's drop shadow needs) over a crop of the live map (`map_live_<lang>_<theme>_cropped_v1.webp`, 1080×960, shown from 860 px wide). Five screenshots follow, in the order of the app's story: the live map, a venue, the filters, planning an outing and what the map shows (`map_live`, `place`, `filters`, `plan` and `display`, each `<screen>_<lang>_<theme>_v2.webp`, 810×1440). They are made from the Google Play listing's screenshots: each screen's headline is inside its image, no caption stands under them, and each alt text gives the headline, then a description of the screen. The hero's pictures come from captures of the app with a fictional catalog of venues. All of them are made outside this repository and converted to sRGB before they are encoded.
- **File names:** a landing image's name ends in a version, such as `_v1` or `_v2`. A changed picture gets the next version, so no cache keeps an old picture under a current name.
- **Loading:** each landing page loads its hero mockup eagerly, with high priority, and its screenshots lazily.
- **Budgets** (`tests/check_site.py`, lines 50–54): at most 250 KB for each image a landing page references, 1000 KB of light-theme images for each landing page, and 40 KB for an image shown at 64 px or less on any page.
- **Hygiene:** an unreferenced raster image over 300 KB under `assets/` fails the gate, and no `.psd` file may sit under `assets/`.
- **The screenshot carousel:** on screens narrower than 720 px, a landing page's screenshots form a horizontal swipe carousel that snaps to one screenshot per view (`assets/common/site.css`). Nothing scrolls it automatically, and it stops at the first and the last screenshot. When the visitor asks for reduced motion, it doesn't snap. From 1000 px wide, the five screenshots stand in one row; between 720 and 999 px they wrap into rows.

**Decided** (2026-09-15; the record is kept outside this repo): WebP page images, with `<picture>` for light and dark. Reason: browser support is near-universal, and only one variant downloads.

**Decided** (2026-12-05, the owner; the record is kept outside this repo): the Zolo 2.0 landing images have light and dark variants, like the images they replaced; only the link-preview cards are light by design.

**Decided** (2026-12-05, the owner; the record is kept outside this repo): versioned file names for the Zolo 2.0 landing images. Reason: a changed picture under a new name never shows stale from a cache.
- Not content fingerprints: a version set by hand changes only when the picture does, so the trade-off below stands.

**Decided** (2026-12-16, the owner; the record is kept outside this repo): the screenshot row shows the Google Play listing's five screenshots, each in a light and a dark variant, in frames of the images' own 9:16 shape, and each screenshot's alt text gives its headline, then the screen's description.

**Decided** (2026-12-22, the owner; the record is kept outside this repo): the screenshot carousel stops at its ends and doesn't go round. Reason: the first screenshot is at most four swipes from the last, so the gain is small.
- Not previous and next buttons that go round: they push the install button under the carousel down by 54 px at 390 px wide, and a swipe would still stop at the ends.
- Not an endless swipe: in headless Chrome, fast swipes ran into its end until it came to rest, and its behavior on a real phone is unknown.

**Accepted trade-offs** (decided 2026-09-15; the record is kept outside this repo):
- A theme forced opposite to the operating system's downloads both hero variants, about 60 KB more: a static host can't avoid it.
- No fingerprinted file names: on 2026-09-15 Pages served files with `max-age=600`, so a stale file cleared within ten minutes. Whether the Actions deployment sends the same header is unchecked ("Known limits").

## Theme, install buttons and analytics

**Theme.** Every page except the redirects has a theme button that cycles system, dark, light and back to system, and saves the choice (`zolo_theme` in local storage). A saved dark or light theme is applied before the page is drawn. The light and dark image variants, the browser's `theme-color` and the hero background follow the theme, and the button's label is in the page's language. Without JavaScript the button stays visible on the landing, legal, support and 404 pages and does nothing ("Known limits"); `/place/` hides it.

**Install buttons.** Every install button links to the Zolo app's Google Play listing. Placements: `hero` and `bottom` on each landing page, `404` on the 404 page (one per language block), and `share` on `/place/` (one per language block). The legal, support and redirect pages have none. On a landing page without JavaScript, the headline and the hero button are visible without scrolling; the Tab order is skip link, theme, language, hero button, and the focused hero button shows an outline.

**Analytics.** The Google tag (Google Analytics) loads on the two landing pages, `/place/` and the 404 page, and on no other page. A click on an install button sends one `install_click` event with four fields:
- `store`: `google_play` for a Google Play link (`app_store` or `other` otherwise);
- `placement`: the button's placement, above;
- `language`: `he` or `en`: on the 404 page, the language of the block the button stands in; on every other page, the page's `lang` attribute, which on `/place/` is the language shown;
- `link_url`: the button's link.

The event uses beacon transport, so it survives the navigation, and the link opens as usual. Without the Google tag, a click sends nothing.

## The 404 page

Any path the site doesn't publish, at any depth and with any query or fragment, gets `404.html` with status 404: never a redirect and never a 200. A folder requested without its trailing slash gets a 301 to the slash, with the query intact. On production, the owner's live check of 2026-12-04 found both: an unknown path got the branded 404 page with status 404, and `/place?id=abc` redirected (301) to `/place/?id=abc` (`docs/ROADMAP.md`, item 10). The local preview and the gate's server answer the same way for every path and folder.

`404.html` is one bilingual page: English, with a Hebrew block below it. It is `noindex,follow` and has no canonical, `og:url` or Open Graph set, because it answers for every missing URL. It links to both home pages (`/en/` and `/he/`), has one Google Play button per language and a theme button, and has no language toggle. All its links and assets are root-relative or absolute, so it works at any depth.

**Decided** (2026-09-26; commit `07d0101`): the 404 page is GitHub Pages's own custom 404, `404.html`. Reason: Pages serves it for every missing path, with status 404.
- Not a single-page-app fallback, script routing or status workarounds for missing pages: Pages serves the branded 404 page with status 404 by itself.

## The quality gate

`make check` (`python3 tests/check_site.py`) is the gate. The deploy workflow runs it before every deployment, and `site-check` runs it on every pull request. Its options are in the docstring of `tests/check_site.py`.

**The list and the build.** The gate checks `site-files.txt` and the working tree, builds the listed files into a temporary folder with the build function the deploy workflow uses, and checks that the build holds exactly the listed files, byte for byte. Every other check reads or serves that build. When the list or the build fails, the gate stops there and runs no other check. The list fails when:
- a line isn't a plain relative path, or the list isn't sorted, or it names a file twice;
- it names an internal file ("What the site publishes");
- it omits a page or a required file;
- a file in the working tree, tracked or not, is neither listed nor internal. Names that start with a dot are skipped at every depth, and their folders never entered, except the top-level `.well-known/`; a folder that is a symbolic link counts as a file.

**Static checks**, on the build: each page's metadata, language attributes and install buttons; that every local reference exists in the build, so a page that needs a file the site doesn't publish fails; image `alt` text and dimensions; the budgets and the hygiene rule ("Images and performance"); real `href` values, and `rel="noopener"` on links that open a new tab; a skip link and its target; unique ids; one `<h1>` on the indexable pages and the 404 page; `type="button"` and accessible names on controls, and no nested controls; no relative URLs on the 404 page and `/place/`; the landing pages' structured data; the support pages' mail address and links, and the link to them at the bottom of the other pages; `sitemap.xml` and `robots.txt`; the tag of `query.js`, once in the `<head>` of every page, before the Google tag and after `place.js`; the share-link rules; a word scan of `place.js` and `query.js` for code that writes markup, runs strings as code, navigates or reaches a backend; and the association files.

**The share-link scans** (no competing share scheme, no hard-coded shared-link URL, no App Store link) read the text files of the build: every `.html`, `.js`, `.css`, `.json`, `.xml` and `.txt` file, and for App Store links its `.html` files. A share-scheme string in a file the site doesn't publish doesn't fail them.

**Local-server checks:** on the gate's own server on `127.0.0.1`, serving the build, every missing path gets the branded 404 page with status 404, a folder without its trailing slash gets the 301 with the query intact, and sample published files are served byte for byte with their content types; for Apple's association file, which has no extension, the content type isn't checked. The checks also start `tests/pages_server.py` as `make serve` does, and check that it prints its URL, serves the branded 404 page and stops cleanly.

**Browser checks**, in headless Chrome against that server:
- each page loads with no uncaught exception, console error or failed request; a missing image counts, though the 404 page's body loads;
- no horizontal overflow at 320, 390, 768 and 1280 px on the landing pages, the 404 page and `/place/`, and at 320 and 1280 px on the legal and support pages;
- the redirects land on a localized page;
- the site's own query parameters ("Pages and languages"): the address that every page and redirect ends at; the address that each redirect and the language toggle requests; odd and malformed names and values; no reload, one history call before the Google tag starts, and none when there is nothing to remove; and the unchanged address without JavaScript;
- the install buttons' `install_click` events, the theme cycle, the language toggle, the Tab order and focus outlines, and the landing pages and `/place/` without JavaScript;
- `/place/` with 32 valid, malformed and hostile links, each with the address it ends at, on Android, iPhone and desktop browsers and in both languages; and a reload of two links that only a foreign parameter breaks;
- the branded 404 page at any depth.

**Offline.** The browser resolves no external host, so the run reaches no external service, analytics included, and is deterministic. The English landing page's request for the Google tag must fail to resolve, which proves the isolation, and any external request that reaches the network fails the gate.

**What it doesn't check:** visual quality, copy, and Lighthouse or axe scores. Its accessibility checks are structural, so a passing gate is not a visual check. It doesn't run the deploy workflow's archive check ("Deployment"): that check runs only in the workflow, and if its code broke, nothing would deploy.

`make check-static` (`--static`) runs everything except the browser checks: the list and the build, the static checks and the local-server checks.

**Decided** (2026-09-15; `tests/check_site.py`): the gate is standard-library Python plus a Chrome or Chromium binary, driven over the DevTools pipe, with the browser's DNS blackholed. Reason: GitHub's Ubuntu runner ships Python and Chrome, so neither workflow (`deploy-pages.yml`, `site-check.yml`) installs anything, and an offline run is deterministic.
- Not Node or Playwright: the gate needs only what the runner ships.
- Not Chrome's `--dump-dom` with `--virtual-time-budget` and iframe navigations as the gate's runner: it hung.

**Decided** (the owner's decision of 2026-12-04; commit `9aaaec2`): the gate runs every site check on the published build. Reason: the list can be wrong in two directions. Too long, and an internal file is served; too short, and a page breaks or a file leaves the site. The list checks catch both for every file that exists, and the checks on the build catch a page that needs a file the site doesn't publish.
- Not site checks on the whole working tree: they would pass a page that references an internal file, and the share-link scans would read files the site doesn't publish.

## Known limits

- **Query parameters without JavaScript,** or when `query.js` fails to load: the address keeps every parameter it arrived with, because only a script can change a static page's address ("Pages and languages").
- **The social redirects without JavaScript** drop the visitor's incoming parameters: their fallback is a `<meta http-equiv="refresh">` with a fixed target, which can't carry the incoming query ("Redirects and tracking routes").
- **The theme button without JavaScript** is visible and does nothing on the landing, legal, support and 404 pages ("Theme, install buttons and analytics").
- **The cache header** that the Actions deployment sends is unchecked ("Images and performance").
- **App Links and Universal Links on a device:** nothing in this repository checks them. The gate checks both association files, and the post-deploy checks in `README.md` ("Share links") check how production serves both and that Google's statement API reads Android's.
- **Other hosts' redirect** to `zolo-deals.com` is configured outside this repository and unchecked from it ("Hosting and domain").
- **The gate is not a visual check** ("The quality gate").
