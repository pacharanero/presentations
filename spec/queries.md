# Queries

Open questions for Marcus. Each has a recommendation an agent may act on only after Marcus confirms it. Codes are never reused. When a query is answered, record the decision in `repo.md` and move the query to Resolved.

## Open

- **Q1 - Where private and draft decks live.** This repository is public, so the GitEHR pitch deck, undelivered drafts (`sct` walkthrough, NHS data centres, digital preservation) and anything held back cannot go here. Options: a private repository `pacharanero/presentations-private` with the same layout and no Pages, or keep them in the presentations workspace without Git. Recommendation: the private repository, so drafts get version control without the sync corruption risk. A draft moves here when it is first delivered.
- **Q2 - DNS records.** Marcus is adding these on Cloudflare: the GitHub Pages domain verification TXT record for `marcusbaw.com`, and the `slides` CNAME to `pacharanero.github.io` (DNS only). Blocks the custom-domain part of R2.
- **Q3 - Licence for scripts and workflows.** Recommendation: CC-BY-SA-4.0 for the whole repository except deck content, which is `LicenseRef-Slides`, matching marcusbaw.com.
- **Q4 - The duplicate Audit Engine deck.** `pacharanero/about-the-rcpch-audit-engine-epilepsy12` has Pages enabled, but marcusbaw.com embeds the `rcpch` copy. Recommendation: retire the `pacharanero` copy with a redirect to the RCPCH address, if its content matches.

## Resolved

- **Q5 - Custom domain.** Resolved 5 December 2026: `slides.marcusbaw.com`, rather than `pacharanero.github.io/presentations/`.
