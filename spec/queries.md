# Queries

Open questions for Marcus. Each has a recommendation an agent may act on only after Marcus confirms it. Codes are never reused. When a query is answered, record the decision in `repo.md` and move the query to Resolved.

## Open

- **Q1 - Where private and draft decks live.** This repository is public, so the GitEHR pitch deck, undelivered drafts (`sct` walkthrough, NHS data centres, digital preservation) and anything held back cannot go here. Options: a private repository `pacharanero/presentations-private` with the same layout and no Pages, or keep them in the presentations workspace without Git. Recommendation: the private repository, so drafts get version control without the sync corruption risk. A draft moves here when it is first delivered.
- **Q6 - Uncommitted 2016 edits to two 2014 decks.** The 2016 workspace tarballs of `2014-nhsopensource-centiles` and `2014-nhsopensource-opensource` contain an `index.html` that matches no commit in either repo's history; every other file in all ten Git-backed tarballs is in history (checked 6 December 2026). The two files are saved as `~/code/presentation-repos/_backups/2014-nhsopensource-*-index-2016-snapshot.html`. The `#whyopensource` one adds "with thanks to Cory Doctorow and Carl Reynolds" and some wording changes; the centiles one embeds two live demos on a long-dead AWS host. They may be the versions actually presented. Recommendation: when importing these decks (R7), carry over the `#whyopensource` wording, and leave the dead demo iframes out of the centiles deck. Marcus decides.
- **Q4 - The duplicate Audit Engine deck.** `pacharanero/about-the-rcpch-audit-engine-epilepsy12` has Pages enabled, but marcusbaw.com embeds the `rcpch` copy. Recommendation: retire the `pacharanero` copy with a redirect to the RCPCH address, if its content matches.

## Resolved

- **Q2 - DNS records.** Resolved 5 December 2026: `marcusbaw.com` is verified for GitHub Pages on the `pacharanero` account (TXT `_github-pages-challenge-pacharanero`), and Cloudflare has CNAME `slides` -> `pacharanero.github.io` with the proxy off. Both resolve publicly. HTTPS follows once the repository sets the custom domain (R2).
- **Q3 - Licence for scripts and workflows.** Resolved 6 December 2026: match marcusbaw.com, with CC-BY-SA-4.0 and Marcus Baw as copyright holder for the repository material, and `LicenseRef-Slides` for deck content.
- **Q5 - Custom domain.** Resolved 5 December 2026: `slides.marcusbaw.com`, rather than `pacharanero.github.io/presentations/`.
- **Q6 - Two 2014 deck variants.** Resolved 8 December 2026: migrate the public versions of the open-source and centiles decks. Keep the unpublished 2016 workspace variants untouched.
- **Q7 - Personal data in old repositories.** Resolved 8 December 2026: migrated the five deck snapshots without the source data exports and made the original repositories private after verifying their redirects. Future imports must omit personal data and raw exports.
