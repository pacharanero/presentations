# presentations specification

This repository brings Marcus Baw's slide decks, which currently live in about 24 separate GitHub repositories, into one repository published at `slides.marcusbaw.com`. marcusbaw.com embeds the decks on its talk pages and gives current talks short URLs such as `marcusbaw.com/pews`.

## Reading order

1. [repo.md](repo.md) - what the repository is, how it publishes, and the decisions made.
2. [deck-inventory.md](deck-inventory.md) - every deck to import, its current home, its new folder and its old addresses.
3. [roadmap.md](roadmap.md) - the work queue, with stable `R` codes.
4. [queries.md](queries.md) - open questions for Marcus, with `Q` codes.

## Related repositories

- `pacharanero/marcusbaw.com` (local: `~/code/marcusbaw.com-website`) - the site. Its `spec/site.md` owns talk pages, short URLs and deck PDFs. Its Q25 and R36 track the switch to this repository.
- `pacharanero/house-style` - engineering standards, in particular `presentations.md`, `writing.md`, `ci.md` and `licensing.md`.
- `~/code/presentation-repos/` - local clones of the old per-talk deck repositories, the import source.
- The presentations workspace (Marcus's Insync-synced Drive folder; ask for the path) - pptx, PDF, video and other material that is not under version control. Never create a Git repository inside it.

## Which file owns what

Decisions live in `repo.md`. Work items live only in `roadmap.md`, open questions only in `queries.md`. Codes are never renumbered or reused. When a query is answered, record the decision in `repo.md` and move the query to Resolved.
