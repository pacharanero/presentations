# Digital PEWS charts everywhere - PCHT 2026

Marp deck for Dr Marcus Baw's talk at the RCPCH Paediatric Clinical Health Technology conference in Sheffield on 3 December 2026. [Talk page](https://marcusbaw.com/presentations/2026/digital-pews-pcht2026/) · [Short URL](https://marcusbaw.com/pews) · [Digital PEWS project](https://github.com/ohtf/digital-pews).

Imported from ohtf/pcht2026 at e6023cbba049be296b5a33add0045bf5e1947cf0

The Digital PEWS chart shown is pre-alpha and not for clinical use. Patient data in the screenshots is synthetic. Procurement durations and invoice figures are illustrative. The slides link and QR code now use the short URL; the [OHTF copy](https://ohtf.github.io/pcht2026/) remains online.

## Rebuild

From this directory, after editing `slides.md` or `ohtf-pews.css`:

```sh
npx --yes @marp-team/marp-cli@4.5.1 slides.md --html --theme-set ./ohtf-pews.css --output index.html
```

Commit the rebuilt HTML with the source. Pages does not run Marp.

## Sources and licences

- Slide text, theme and diagrams: Open Health Technology Foundation contributors, CC BY-SA 4.0.
- NHS England: the [ED-PEWS announcement](https://www.england.nhs.uk/long-read/national-paediatric-early-warning-system-pews-for-emergency-departments/) and [paper PEWS chart for ages 5 to 12](https://www.england.nhs.uk/wp-content/uploads/2026/11/inpatient-npews-chart-5-to-12-years-nov26.pdf) are used under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). No endorsement is implied.
- `img/inpatient-chart.png` and `img/ed-pews-isla.png`: [Digital PEWS](https://github.com/ohtf/digital-pews) screenshots with synthetic patients, LGPL-3.0-or-later, as recorded upstream.
- The [RCPCH growth chart](https://growth.rcpch.ac.uk/) screenshot, portrait and OHTF branding are reproduced in the deck. No separate right to reuse these assets is granted here.
- `img/santa-grid.png` is AI-generated. `img/qr-slides.svg` was generated with `qrencode`.
- The social icons are [Font Awesome Free 7.3.1](https://fontawesome.com/license/free), CC BY 4.0. The Atkinson Hyperlegible fonts retain their SIL Open Font Licence notices in `assets/fonts/`.
- `index.html` includes MIT-licensed Marp runtime code. See [Marp runtime notices](marp-runtime-licenses.txt).
