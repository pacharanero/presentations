# Roadmap

Legend: [x] done, [~] in progress, [ ] not started. Codes are stable: never renumber or reuse them. Refer to items by code (`implements R5`).

Anything that changes a public repository other than this one (the old deck repositories, the user-site repository, marcusbaw.com, house-style) needs Marcus's approval before it is pushed. Pushing to `live` here deploys `slides.marcusbaw.com`.

## Phase 1 - the repository and one deck end to end

- [x] **R1 - Agent instructions.** Add `agent-instructions.md` with thin `AGENTS.md` and `CLAUDE.md` pointers, per house-style `agents.md`: read-first order (`spec/README.md`), the validation command (`s/check`), the rule that pushing to `live` deploys, and the rules against committing private decks, media or other people's material, and against creating Git repositories in the presentations workspace.
- [x] **R2 - Repository skeleton.** `s/build`, `s/serve`, `s/check`; root `index.html` (redirect to marcusbaw.com/presentations/), `404.html` and `CNAME`; `.gitignore` (`_site/`, `node_modules/`, `.private/` and the house-style agent artefacts); the Pages workflow and a CI workflow running `s/check`, both with SHA-pinned actions; `LICENSES/` and `REUSE.toml`. Create the public GitHub repository `pacharanero/presentations`, set Pages to GitHub Actions and the custom domain to `slides.marcusbaw.com`, and enforce HTTPS once the certificate is issued. DNS is ready (Q2).
- [x] **R3 - Pilot: `2015-opensourceistheonlyway`.** Take one deck through the whole process in `repo.md`: import, pin Reveal.js after comparing screenshots with the live deck, publish, and point the marcusbaw.com talk page at the new address (marcusbaw.com R36). Then create the user-site repository `pacharanero/pacharanero.github.io` with no custom domain and with redirect pages for `2015-opensourceistheonlyway` and `opensourceistheonlyway`. Confirm that `opensourceistheonlyway/#/3` reaches slide 3 at the new address, and that the user site does not change any other project site's address. Switch off Pages on the old repository and confirm `2015-opensourceistheonlyway/#/3` now redirects too. Archive the old repository with Marcus's approval. Record the results in `repo.md`.

## Phase 2 - the rest of the decks

- [x] **R13 - Migrate the five priority decks.** Published the five replacements without the source exports, verified their redirects and made the old repositories private (Q7).
- [x] **R4 - Find other old addresses.** Checked the site, forum notes, decks and web; the inventory records the 31 confirmed paths.
- [x] **R5 - Import 2020-2025.** Published all nine inventoried decks and switched their talk pages.
- [x] **R6 - Import 2016-2018.** Published all six inventoried decks and switched their talk pages.
- [x] **R7 - Import 2014-2015.** Published the remaining inventoried decks and switched their talk pages.
- [x] **R8 - Retire the old repositories.** Nineteen archived, five made private, none deleted. One archived repository still serves its own redirect because GitHub would not disable Pages; see `repo.md`.
- [x] **R9 - Catch-all 404 redirect.** The user site's `404.html` maps known deeper old paths through the same table, keeping the path, query and fragment in browsers with JavaScript.

## Phase 3 - new decks start here

- [ ] **R10 - Deck template.** Move `pacharanero/reveal-js-cdn-template` into `_template/` with the current pinned Reveal.js and Marcus's visual identity, and add `s/new-deck YYYY-slug`. Archive the old template repository with Marcus's approval. When an agent starts a deck, it asks Marcus, in order: title; subtitle or tagline; presenter name and roles; event and date; short URL; theme; must-have slides or sections. Optional answers left blank are left out of the deck. Fold `marcus-style-guide.md` from the presentations workspace (Marcus's tone, headings, fragment pacing and closing-slide conventions) into `_template/` as the deck-writing guide agents read, then tell Marcus so the workspace copy can be deleted.
- [ ] **R11 - PDF snapshots in CI.** Optional. Generate the snapshot PDFs that marcusbaw.com keeps (its R25) from this repository with Reveal's `?print-pdf` mode in headless Chromium, so a deck change and its PDF stay in step. marcusbaw.com still decides where PDFs are published.
- [ ] **R12 - Update house style.** Propose a change to house-style `presentations.md` (Publishing) describing one deck repository with a custom domain, and the end of per-talk repositories and the per-talk template. Marcus approves it in the house-style repository.
