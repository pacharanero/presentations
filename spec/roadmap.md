# Roadmap

Legend: [x] done, [~] in progress, [ ] not started. Codes are stable: never renumber or reuse them. Refer to items by code (`implements R5`).

Anything that changes a public repository other than this one (the old deck repositories, the user-site repository, marcusbaw.com, house-style) needs Marcus's approval before it is pushed. Pushing to `live` here deploys `slides.marcusbaw.com`.

## Phase 1 - the repository and one deck end to end

- [ ] **R1 - Agent instructions.** Add `agent-instructions.md` with thin `AGENTS.md` and `CLAUDE.md` pointers, per house-style `agents.md`: read-first order (`spec/README.md`), the validation command (`s/check`), the rule that pushing to `live` deploys, and the rules against committing private decks, media or other people's material, and against creating Git repositories in the presentations workspace.
- [ ] **R2 - Repository skeleton.** `s/build`, `s/serve`, `s/check`; root `index.html` (redirect to marcusbaw.com/presentations/), `404.html` and `CNAME`; `.gitignore` (`_site/`, `node_modules/`, `.private/` and the house-style agent artefacts); the Pages workflow and a CI workflow running `s/check`, both with SHA-pinned actions; `LICENSES/` and `REUSE.toml`. Create the public GitHub repository `pacharanero/presentations`, set Pages to GitHub Actions and the custom domain to `slides.marcusbaw.com`, and enforce HTTPS once the certificate is issued. Needs Marcus's DNS records (Q2).
- [ ] **R3 - Pilot: `2015-opensourceistheonlyway`.** Take one deck through the whole process in `repo.md`: import, pin Reveal.js after comparing screenshots with the live deck, publish, and point the marcusbaw.com talk page at the new address (marcusbaw.com R36). Then create the user-site repository `pacharanero/pacharanero.github.io` with no custom domain and with redirect pages for `2015-opensourceistheonlyway` and `opensourceistheonlyway`. Confirm that `opensourceistheonlyway/#/3` reaches slide 3 at the new address, and that the user site does not change any other project site's address. Switch off Pages on the old repository and confirm `2015-opensourceistheonlyway/#/3` now redirects too. Archive the old repository with Marcus's approval. Record the results in `repo.md`.

## Phase 2 - the rest of the decks

- [ ] **R4 - Find other old addresses.** Look for other old names before they are needed. Search marcusbaw.com, the forum migration notes, the decks and the web for `pacharanero.github.io/` links, and add any old name found to `deck-inventory.md`.
- [ ] **R5 - Import 2020-2025.** Nine decks: `2020-howto-opensource-rewired-dev-conf`, `2020-ositowfm-rewired-dev-conf`, `2020-rewired-dev-conf-intro`, `2021-hett-dgc-rc3-ositowfm`, `2021-ositowfm-odsl`, `2022-lets-talk-digital-debate`, `2024-ositowfm-lets-do-digital`, `2025-lets-talk-digital-clinical-safety` and `2025-rcpch-incubator-cht2025`, following the R3 process, with redirects deployed before Pages is switched off.
- [ ] **R6 - Import 2016-2018.** `2016-creative-business-launcher-workshop`, `2016-hackyourproductivity`, `2017-nhos-redhat-leeds`, `2017-nhsbuntu-summer-school`, `2017-prsb-child-health-gp-perspective`, `2018-nhsopensource-at-pint-of-science-nottm`.
- [ ] **R7 - Import 2014-2015.** The remaining 2014 and 2015 decks, which carry most of the pre-rename addresses.
- [ ] **R8 - Retire the old repositories.** For each imported deck, once its redirect works: README pointer, Pages off, archive, in batches Marcus approves. Update `deck-inventory.md` as each one is retired.
- [ ] **R9 - Catch-all 404 redirect.** The user site's `404.html` maps deeper old paths (images, `?print-pdf`) through the same table, keeping the rest of the path.

## Phase 3 - new decks start here

- [ ] **R10 - Deck template.** Move `pacharanero/reveal-js-cdn-template` into `_template/` with the current pinned Reveal.js and Marcus's visual identity, and add `s/new-deck YYYY-slug`. Archive the old template repository with Marcus's approval.
- [ ] **R11 - PDF snapshots in CI.** Optional. Generate the snapshot PDFs that marcusbaw.com keeps (its R25) from this repository with Reveal's `?print-pdf` mode in headless Chromium, so a deck change and its PDF stay in step. marcusbaw.com still decides where PDFs are published.
- [ ] **R12 - Update house style.** Propose a change to house-style `presentations.md` (Publishing) describing one deck repository with a custom domain, and the end of per-talk repositories and the per-talk template. Marcus approves it in the house-style repository.
