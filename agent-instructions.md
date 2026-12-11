# Agent instructions

This public repository publishes Marcus Baw's slide decks at `slides.marcusbaw.com`. The talk index, embeds and PDFs belong to marcusbaw.com.

## Read first

Start with [spec/README.md](spec/README.md), then the [repository README](README.md) and the relevant [house-style standards](https://github.com/pacharanero/house-style/blob/main/AGENTS.md). Follow the reading order in the specification and track work against its existing `R` codes.

## Invariants

- Keep each `YYYY-slug/` deck self-contained, with its own assets and a pinned renderer. Preview through HTTP, not `file://`.
- Commit only cleared public decks. Selected OHTF decks can come here with approval and their original attribution and licences. RCPCH-owned decks stay with RCPCH. Keep out private or undelivered material, patient data, video, large media and uncleared third-party material.
- Never create a Git repository inside the Insync presentations workspace. Keep local captures and drafts out of Git.
- Do not switch off an old Pages site before its replacement and redirect are live and checked.

## Workflow

- `s/serve` previews the source tree on localhost. `s/build` assembles the Pages artefact in `_site/`.
- Before drafting a new deck, read the [template instructions](_template/README.md) and [slide-writing guide](_template/marcus-style-guide.md). `s/new-deck YYYY-slug` defaults to Marp; use `--reveal` for Reveal.js.
- Before each commit, run `s/check` and `python3 -B -m unittest discover -s tests`. `s/check` also runs `reuse lint`. CI separately audits workflow changes with Zizmor.
- Commit each validated parcel on `live`. Push only with Marcus's approval: pushing to `live` deploys `slides.marcusbaw.com`. Changes to other public repositories, including the website, redirect user site and old deck repositories, require separate approval before pushing or changing settings.

## Publicity

- Owner: Marcus Baw.
- Channel: [marcusbaw.com](https://marcusbaw.com/). Do not publish announcements without approval.
