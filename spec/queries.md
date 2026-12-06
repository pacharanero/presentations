# Queries

Open questions for Marcus. Each has a recommendation an agent may act on only after Marcus confirms it. Codes are never reused. When a query is answered, record the decision in `repo.md` and move the query to Resolved.

## Open

- **Q1 - Where private and draft decks live.** This repository is public, so the GitEHR pitch deck, undelivered drafts (`sct` walkthrough, NHS data centres, digital preservation) and anything held back cannot go here. Options: a private repository `pacharanero/presentations-private` with the same layout and no Pages, or keep them in the presentations workspace without Git. Recommendation: the private repository, so drafts get version control without the sync corruption risk. A draft moves here when it is first delivered.
- **Q4 - The duplicate Audit Engine deck.** `pacharanero/about-the-rcpch-audit-engine-epilepsy12` has Pages enabled, but marcusbaw.com embeds the `rcpch` copy. Recommendation: retire the `pacharanero` copy with a redirect to the RCPCH address, if its content matches.

## Resolved

- **Q2 - DNS records.** Resolved 5 December 2026: `marcusbaw.com` is verified for GitHub Pages on the `pacharanero` account (TXT `_github-pages-challenge-pacharanero`), and Cloudflare has CNAME `slides` -> `pacharanero.github.io` with the proxy off. Both resolve publicly. HTTPS follows once the repository sets the custom domain (R2).
- **Q3 - Licence for scripts and workflows.** Resolved 6 December 2026: match marcusbaw.com, with CC-BY-SA-4.0 and Marcus Baw as copyright holder for the repository material, and `LicenseRef-Slides` for deck content.
- **Q5 - Custom domain.** Resolved 5 December 2026: `slides.marcusbaw.com`, rather than `pacharanero.github.io/presentations/`.
