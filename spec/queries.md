# Queries

Open questions for Marcus. Each has a recommendation an agent may act on only after Marcus confirms it. Codes are never reused. When a query is answered, record the decision in `repo.md` and move the query to Resolved.

## Open

None.

## Resolved

- **Q1 - Where private and draft decks live.** Resolved 9 December 2026: in the private repository `pacharanero/presentations-private` (local `~/code/presentations-private`), with the same `YYYY-slug/` layout and no Pages. It holds `2026-gitehr` (private), and the undelivered `2026-sct-walkthrough`, `2026-nhs-data-centres` and `2026-digital-preservation-in-healthcare`. A draft moves into this repository when it is first delivered, and is deleted there in the same change.
- **Q4 - The duplicate Audit Engine deck.** Resolved 9 December 2026: keep `pacharanero/about-the-rcpch-audit-engine-epilepsy12` as it is, public with Pages, as a copy independent of the RCPCH GitHub organisation, whose future Marcus is unsure of. Do not retire it. marcusbaw.com keeps embedding the RCPCH address.
- **Q2 - DNS records.** Resolved 5 December 2026: `marcusbaw.com` is verified for GitHub Pages on the `pacharanero` account (TXT `_github-pages-challenge-pacharanero`), and Cloudflare has CNAME `slides` -> `pacharanero.github.io` with the proxy off. Both resolve publicly. HTTPS follows once the repository sets the custom domain (R2).
- **Q3 - Licence for scripts and workflows.** Resolved 6 December 2026: match marcusbaw.com, with CC-BY-SA-4.0 and Marcus Baw as copyright holder for the repository material, and `LicenseRef-Slides` for deck content.
- **Q5 - Custom domain.** Resolved 5 December 2026: `slides.marcusbaw.com`, rather than `pacharanero.github.io/presentations/`.
- **Q6 - Two 2014 deck variants.** Resolved 8 December 2026 and confirmed by Marcus on 9 December 2026: the published `#whyopensource` deck carries the 2016 wording (including the thanks to Cory Doctorow and Carl Reynolds), and the published centiles deck leaves out the two demo embeds on a long-dead AWS host. The 2016 snapshot files stay in `~/code/presentation-repos/_backups/` untouched.
- **Q7 - Personal data in old repositories.** Resolved 8 December 2026: migrated the five deck snapshots without the source data exports and made the original repositories private after verifying their redirects. Future imports must omit personal data and raw exports.
