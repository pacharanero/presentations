# presentations

Marcus Baw's slide decks, including selected OHTF talks, one folder per talk, published at <https://slides.marcusbaw.com/>.

Each talk is described, embedded and indexed on [marcusbaw.com/presentations](https://marcusbaw.com/presentations/). This repository only holds the decks themselves.

## Preview and validate

```sh
s/serve   # open the localhost URL it prints, then add /YYYY-slug/
s/check   # validate decks and licensing; requires Python 3 and the reuse CLI
s/build   # assemble the Pages artefact in _site/
```

Install the [REUSE CLI](https://reuse.software/tutorial/#install-reuse) before running `s/check`. A deck at `YYYY-slug/` is served at `https://slides.marcusbaw.com/YYYY-slug/`. Pushing to `live` deploys after checks pass.

Use `s/new-deck YYYY-slug` for Marp or `s/new-deck --reveal YYYY-slug` for Reveal.js. See [scripts](s/README.md) for rebuilding Marp decks and exporting review PDFs, and [the specification](spec/README.md) for the deck inventory and roadmap. For corrections, open an issue with the deck URL and slide number.

## Licensing

Scripts, workflows and other repository material are [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt), copyright Marcus Baw. Marcus's legacy decks use [LicenseRef-Slides](LICENSES/LicenseRef-Slides.txt): his own words and diagrams are CC BY-SA 4.0, but these terms do not license third-party material or co-presenters' contributions. Imported OHTF decks retain the terms recorded in their own READMEs.
