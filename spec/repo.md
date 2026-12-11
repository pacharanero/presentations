# Repository specification

`pacharanero/presentations` holds Marcus Baw's own slide decks and selected Open Health Technology Foundation (OHTF) decks in one public repository and publishes them with GitHub Pages at `https://slides.marcusbaw.com/`. It replaces one repository per talk for these decks.

## Principles

- One folder per talk, named `YYYY-slug`. The folder is served at `slides.marcusbaw.com/YYYY-slug/`.
- Every deck is self-contained: its own `index.html`, its own assets and its own pinned renderer. No shared CSS or JavaScript between decks, so changing one deck can never change another talk.
- marcusbaw.com is the index. It owns titles, dates, events, summaries, tags, PDFs and short URLs. This repository holds the decks themselves and nothing else about them.
- Everything committed here is public. Private decks, undelivered drafts, and material held back for rights or patient-data reasons stay out (see Q1).
- Old addresses keep working: every `pacharanero.github.io/<old-repo>/` address that has ever served a deck redirects to the deck's new home, keeping the `#/slide` part of the address.
- No video or other large binaries. The house-style size budget applies: 10 MB per file, 500 MB for the published site.

## Publishing

- **Branch:** `live` is the default and published branch, as in Marcus's other deck repositories.
- **Deploy:** GitHub Actions with `actions/upload-pages-artifact` and `actions/deploy-pages`, as house-style `docs.md` describes. No Jekyll and no `gh-pages` branch. Repository setting: Settings -> Pages -> Source: GitHub Actions. Pin every action to a full commit SHA confirmed at implementation time.
- **Build:** `s/build` assembles `_site/` from the deck folders (`[0-9][0-9][0-9][0-9]-*/`), the root `index.html`, `404.html` and `CNAME`. Nothing else in the repository is published, so `spec/`, `s/` and `.github/` stay private to the source. There is no compilation step: decks are published byte for byte.
- **Custom domain:** `CNAME` contains `slides.marcusbaw.com`. The DNS record is a Cloudflare CNAME `slides` -> `pacharanero.github.io`, proxy off (DNS only), so GitHub can issue the HTTPS certificate. Enforce HTTPS once the certificate is issued. Verify `marcusbaw.com` under the `pacharanero` account's Pages settings so no other account can claim the subdomain.
- **Root page:** `index.html` redirects to `https://marcusbaw.com/presentations/`. `404.html` says the deck was not found and links to the same page.

R2 verified on 6 December 2026: the [first Pages deployment](https://github.com/pacharanero/presentations/actions/runs/47652428929) passed. HTTPS is enforced, the root redirects in Chromium, and missing paths return the custom 404. `spec/repo.md` is not served by Pages.

## Deck folders

- Name: `YYYY-<site-slug>`, where `<site-slug>` is the slug of the deck's talk page on marcusbaw.com (`docs/presentations/<year>/<slug>.md`). The mapping is then visible from either side. `deck-inventory.md` lists every folder.
- Contents: `index.html`, the assets it loads (`img/`, `css/`, fonts, Markdown slide files), and a short `README.md` giving the title, the talk page URL, and the provenance line `Imported from <owner>/<repo> at <commit>`.
- Never import personal data, respondents' records or workshop exports. The build rejects `data/`, CSV and TSV files, and `locations.txt` (Q7).
- Not kept: `node_modules/`, `package.json` and lockfiles that only served build tooling, vendored Reveal.js copies, submodules, per-deck `.github/` workflows, per-deck `s/` scripts, `CNAME` files, editor workspace files, `.private/`, screenshots made for checking.
- Reveal.js decks load Reveal.js from jsDelivr with a pinned version. Pin each deck to the newest version under which it still renders as it does today, judged by comparing screenshots of every slide against the current live deck. Most old decks currently load whatever the newest release is, because their CDN URLs carry no version.
- Reveal.js decks set `hash: true` so old links retain their position after cutover. Reveal.js may rewrite a numeric hash to a named slide ID; verify the slide itself, not just the string in the address bar. Use native `?print-pdf` rather than legacy stylesheet injection.
- After an import or a Reveal.js pin change, check the rendered deck for: theme and fonts, fragments, vertical stacks, speaker notes, and the `?print-pdf` view.
- Side-by-side content uses Reveal's own layout helpers (`r-hstack`, `r-vstack`, `r-stack`) or a few lines of CSS grid in the deck's own CSS. Do not add Bootstrap or another CSS framework for columns.
- Marp decks commit the built HTML (`index.html`) next to the Marp source. Publishing does not run Marp.
- Root-absolute paths (`src="/..."`) are not allowed, because decks are served under a folder. None of the decks being imported uses them (checked 5 December 2026).
- New decks start from `_template/`, which `s/build` does not publish. `s/new-deck YYYY-slug` defaults to Marp; pass `--reveal` for a deck with vertical drill-down or interactive features. The generated README records the template as its provenance. Create the talk page separately on marcusbaw.com with its `s/new-talk`.
- Final slide: where practical, the last slide links to the talk page on marcusbaw.com.

## Importing a deck

Import a snapshot, not the full history. Each deck arrives in one commit:

```text
feat(decks): import 2015-opensourceistheonlyway

Imported from pacharanero/2015-opensourceistheonlyway at 6a156d41.
```

The full history stays in the old repository, which is archived rather than deleted. Merging every history would bring in about 500 MB of old vendored Reveal.js copies and `node_modules`, including a 36 MB PhantomJS binary in three of them, for little benefit.

Import from the local clones in `~/code/presentation-repos/`, after `git pull --ff-only`, from the branch GitHub Pages currently publishes (recorded in `deck-inventory.md`). Check the clone has no uncommitted or unpushed work first.

Import order: one deck first, all the way through (import, publish, switch the talk page, redirect the old address, archive the old repository), before any batch. Then batches by year, newest first.

For the 2014 open-source and centiles decks, Marcus chose the public versions, not the unpublished 2016 workspace variants (Q6). The published branches of these and the other legacy decks were the source of truth; any divergent local commits were left untouched.

R3 pilot comparison, 6 December 2026: the candidate pins Reveal.js 6.0.2 and uses its `dist/plugin/` paths. All 18 slides matched the live deck pixel for pixel in Chromium at 1280 × 720 and 915 × 412, both on entry and after all fragments were revealed. The comparison fixed the countdown clock and disabled transitions. Both versions opened `#/3` at Reveal index 3. Existing clipping on some slides was left unchanged.

## Old addresses

Two kinds of old address must keep working:

1. **Current Pages addresses** such as `pacharanero.github.io/2015-opensourceistheonlyway/`. marcusbaw.com links to these today, and so may slides, event pages and papers.
2. **Pre-rename addresses** such as `pacharanero.github.io/opensourceistheonlyway/`. Several deck repositories were renamed to `YYYY-slug` names, and GitHub Pages does not follow renames, so these already return 404 (checked 5 December 2026). They are the addresses most likely to be in old slides, papers and event pages; Marcus's own 2017 NHoS deck links to one.

A user-site repository, [`pacharanero/pacharanero.github.io`](https://github.com/pacharanero/pacharanero.github.io), serves redirect pages for the paths in the inventory.

- The user site must never have a custom domain. A user-site custom domain moves every `pacharanero` project Pages site under that domain. marcusbaw.com's spec rejected this for good reasons.
- A project repository with Pages enabled takes its path before the user site does. So the user site only serves an old path once the old repository's Pages site is switched off. That makes the cutover for each deck instant: the redirect is already deployed and waiting.
- Each old path gets an `index.html` that redirects with JavaScript, keeping the slide position: `location.replace("https://slides.marcusbaw.com/<folder>/" + location.search + location.hash)`. It also has a `<meta http-equiv="refresh">` fallback, a canonical link, and a visible link for anyone whose browser blocks both.
- The user site's `404.html` redirects known deeper paths when opened in a browser with JavaScript. It preserves the remaining path, query and hash. GitHub Pages still returns HTTP 404 before the browser runs the script, so images embedded on other sites and clients without JavaScript must use the new asset URLs (R9).
- The redirect table lives in one data file in that repository, generated from `deck-inventory.md`.
- R3 verification, 6 December 2026: the pilot and its [talk page](https://marcusbaw.com/presentations/2015/opensourceistheonlyway/) are live. The [user-site deployment](https://github.com/pacharanero/pacharanero.github.io/actions/runs/47670036020) has no custom domain. The old project served its own path ahead of the waiting redirect. After its Pages site was switched off, both `2015-opensourceistheonlyway/` and `opensourceistheonlyway/` preserved the query and `#/3` and opened Reveal index 3 on the new host. The other 23 project Pages addresses in the import inventory returned 200 without changing URL after the user site was deployed. The original repository was archived after the cutover check passed.

## Retiring an old deck repository

Only after its deck is live at `slides.marcusbaw.com`, the talk page points there, and the redirect is deployed:

1. Replace the README with a pointer to the new folder and the talk page.
2. Switch off GitHub Pages for the repository.
3. Check the old address now redirects, including a `#/3` slide address.
4. Archive the repository. Do not delete it: it keeps the history, issues and stars.

Each step changes a public repository, so Marcus approves each batch before it is done.

The five originals with personal data in their history were made private, not archived publicly, after confirming the redirects (Q7, R13). No raw datasets were imported. Marcus confirmed the clinical demo data in the Centiles, PRSB Child Health and RCPCH Incubator decks is synthetic. The migration retained those screenshots and any existing redactions.

GitHub refused to turn off Pages for `2015-letsmakeehealthservices`. With Marcus's approval, its archived repository serves a redirect from its original `index.html`; the user site handles its pre-rename URL. Both were verified in Chromium before archiving.

The migration compared every slide against the old public deck at 1280 × 720, including fragment states, and checked slide links and print mode. The priority decks omit unneeded workshop embeds and survey material. Two 2017 decks omit local video demos and leave a note on each affected slide.

## Decks that stay where they are

- RCPCH-owned decks, including `rcpch/about-the-rcpch-audit-engine-epilepsy12`, and `NHSbuntu/nhsbuntu-redhat-bristol-2017.06.13` stay with their organisations.
- Google Slides decks, which marcusbaw.com embeds from their publish-to-web URLs.
- PDFs, which marcusbaw.com keeps next to the talk page (its Q19).

Selected OHTF decks can be published here with Marcus's approval. Keep the OHTF attribution and upstream licence terms, and leave the upstream repository and Pages site unchanged unless separately approved. The first is the PCHT 2026 Digital PEWS talk (`ohtf/pcht2026`, short URL `/pews`).

## Local work

- `s/serve` serves the repository root on the first free port in 8000-8030 and prints the address. Use the Rust `http-server` crate when installed, otherwise `python3 -m http.server`. Never open `index.html` straight from disk.
- At an event, a local clone and `s/serve` is the offline fallback if the venue network fails.

## PDF snapshots

`s/snapshot` renders the Pages build in Chromium using Playwright. Reveal.js uses `?print-pdf` and Marp uses its own print stylesheet. The manually dispatched PDF workflow only runs on `live` and uploads temporary artefacts; it cannot commit or deploy. Commit reviewed copies in `snapshots/`, outside Pages. marcusbaw.com still decides which PDFs to publish.

## Checks

`s/check` runs locally and in CI on every branch push and pull request. The Pages workflow calls the same CI before deploying from `live`. CI installs the REUSE CLI directly rather than using the Docker-based REUSE action, so `s/check` runs the same checks in both places.

- Statically declared local references in deck HTML, CSS, SVG and Markdown resolve within that deck, and none uses `http://`. References assembled at runtime need a browser check during import.
- Every jsDelivr Reveal.js URL carries a version, and every Reveal.js deck sets `hash: true`.
- No `node_modules/`, no file over 10 MB, and the published `_site/` under 500 MB.
- No root-absolute paths in decks.
- Every deck folder has a `README.md` with a talk page link and a provenance line.
- `reuse lint` passes.

## Licensing

Marcus's legacy decks use `LicenseRef-Slides`, meaning Marcus's own words and diagrams are CC-BY-SA-4.0 and no licence is granted here for third-party material. OHTF imports retain their upstream terms and record asset-specific licences in their own READMEs and `REUSE.toml`. Other repository material, including scripts and workflows, is CC-BY-SA-4.0, copyright Marcus Baw (Q3).

## House style

`_template/reveal/` replaces `pacharanero/reveal-js-cdn-template` for new personal Reveal.js decks. The old demo URL stays online for existing links. R12 tracks the corresponding house-style proposal.
