# Repository scripts

- `s/new-deck YYYY-slug` copies the Marp starter. Use `s/new-deck --reveal YYYY-slug` for Reveal.js. Edit the title and other placeholders before committing. See the [slide-writing guide](../_template/marcus-style-guide.md).
- `s/build-deck YYYY-slug` rebuilds a draft from the Marp starter with Node.js, npm and the pinned Marp CLI. Commit `slides.md`, `theme.css` and the rebuilt `index.html` together. Decks with their own build command keep it in their README.
- `s/serve` serves the repository on a free local port. Open the URL it prints, then add the deck folder.
- `s/check` checks deck links, file sizes and licensing. Install Python 3 and the [REUSE CLI](https://reuse.software/tutorial/#install-reuse).
- `s/build` copies the public site to `_site/`. It does not publish templates or PDF snapshots.
- `s/snapshot YYYY-slug` renders a deck to `.private/pdf-snapshots/`. With no names it renders all decks. `--output` selects a different directory; `--browser /path/to/chromium` uses system Chromium instead of Playwright's bundled version.

## PDF export setup

Install Poppler (`pdfinfo`), then run:

```sh
python3 -m venv .private/pdf-venv
.private/pdf-venv/bin/pip install playwright==1.66.0
.private/pdf-venv/bin/python -m playwright install chromium
PATH="$PWD/.private/pdf-venv/bin:$PATH" s/snapshot YYYY-slug
```

The script renders Reveal.js in `?print-pdf` and Marp with its built-in print stylesheet. It blocks third-party embeds and replaces unavailable remote images with links. CI can render the same PDFs on demand; review them before copying them to `snapshots/`.
