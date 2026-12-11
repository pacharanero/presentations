# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urlsplit

from site_config import DECK_GLOB, DECK_NAME


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def render(browser, url, marp, output):
    page = browser.new_page(viewport={'width': 1280, 'height': 720}, timezone_id='UTC', service_workers='block')
    page.set_default_timeout(15000)
    errors = set()
    origin = urlsplit(url).netloc

    def route_asset(route):
        request = route.request
        parts = urlsplit(request.url)
        if parts.netloc == origin or parts.scheme in {'data', 'blob'}:
            route.continue_()
        elif (parts.scheme == 'https' and parts.hostname in
              {'cdn.jsdelivr.net', 'fonts.googleapis.com', 'fonts.gstatic.com'}
              and request.resource_type in {'script', 'stylesheet', 'font', 'image'}):
            route.continue_()
        else:
            route.abort()

    def record_response(response):
        if response.status >= 400 and urlsplit(response.url).path != '/favicon.ico':
            errors.add(f'{response.status} {response.url}')

    try:
        page.route('**/*', route_asset)
        page.on('response', record_response)
        if not marp:
            # Reveal creates its print layout at startup, before page.pdf().
            page.add_init_script('''
              let renderer;
              Object.defineProperty(window, 'Reveal', {
                configurable: true,
                get() { return renderer; },
                set(value) {
                  renderer = value;
                  if (typeof value?.initialize !== 'function') return;
                  const initialize = value.initialize;
                  value.initialize = function (options) {
                    return initialize.call(this, {...options, pdfMaxPagesPerSlide: 1,
                      pdfSeparateFragments: false, showNotes: false});
                  };
                },
              });
            ''')
        response = page.goto(url if marp else url + '?print-pdf', wait_until='load')
        if not response or not response.ok:
            raise ValueError('deck did not load')
        if marp:
            page.wait_for_selector('svg[data-marpit-svg]', state='attached')
            expected = page.locator('svg[data-marpit-svg]').count()
        else:
            page.wait_for_selector('.pdf-page', state='attached')
            expected = page.locator('.pdf-page').count()
        page.evaluate('''async () => {
          for (const item of document.querySelectorAll('iframe, video')) {
            const link = document.createElement('a');
            link.href = item.src || item.dataset.src || '';
            link.textContent = item.title || 'Open the original media';
            if (link.protocol === 'https:') item.replaceWith(link);
            else item.remove();
          }
          for (const link of document.querySelectorAll('a[href]')) {
            if (link.origin === location.origin && !link.getAttribute('href').startsWith('#')) {
              link.href = new URL(link.pathname + link.search + link.hash, 'https://slides.marcusbaw.com/').href;
            }
          }
          await document.fonts.ready;
          await Promise.all([...document.images].map(async image => {
            try {
              await image.decode();
            } catch (error) {
              const source = new URL(image.currentSrc || image.src, location.href);
              if (source.protocol !== 'https:' || source.origin === location.origin) throw error;
              const link = document.createElement('a');
              link.href = source.href;
              link.textContent = image.alt || 'Open the original image';
              image.replaceWith(link);
            }
          }));
        }''')
        if errors:
            raise ValueError('; '.join(sorted(errors)))
        page.pdf(path=output, prefer_css_page_size=True, print_background=True)
    finally:
        page.close()
    info = subprocess.check_output(['pdfinfo', output], text=True)
    pages = re.search(r'^Pages:\s+(\d+)$', info, re.MULTILINE)
    if not pages or int(pages[1]) != expected:
        raise ValueError(f'PDF has {pages[1] if pages else "unknown"} pages; expected {expected}')
    if output.stat().st_size > 10_000_000:
        raise ValueError('PDF exceeds 10 MB')
    return expected


def main():
    parser = argparse.ArgumentParser(description='Render deck PDFs from the Pages build for review.')
    parser.add_argument('decks', nargs='*', help='YYYY-slug names; no names renders all decks')
    parser.add_argument('--output', type=Path, default=Path('.private/pdf-snapshots'))
    parser.add_argument('--browser', help='path to a local Chromium executable; defaults to Playwright Chromium')
    args = parser.parse_args()
    if not shutil.which('pdfinfo'):
        parser.error('install Poppler (pdfinfo) to validate the output')
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        parser.error('install Playwright and Chromium as described in s/README.md')
    decks = args.decks or sorted(path.name for path in Path().glob(DECK_GLOB))
    if not decks or any(not DECK_NAME.fullmatch(name) or not (Path(name) / 'index.html').is_file()
                        for name in decks):
        parser.error('expected an existing YYYY-slug deck for each name')
    subprocess.run(['s/build'], check=True)
    args.output.mkdir(parents=True, exist_ok=True)
    args.output = args.output.resolve()
    failed = False
    with ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory='_site')) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as playwright:
                with playwright.chromium.launch(executable_path=args.browser) as browser:
                    for name in decks:
                        try:
                            with TemporaryDirectory(dir=args.output) as tmp:
                                output = Path(tmp) / f'{name}.pdf'
                                html = (Path('_site') / name / 'index.html').read_text(encoding='utf-8')
                                pages = render(browser, f'http://127.0.0.1:{server.server_port}/{name}/',
                                               '<svg data-marpit-svg' in html or 'data-marpit-svg=' in html, output)
                                output.replace(args.output / output.name)
                                print(f'{name}: {pages} pages', flush=True)
                        except (OSError, ValueError, subprocess.CalledProcessError, Error) as exc:
                            print(f'{name}: {exc}', file=sys.stderr, flush=True)
                            failed = True
        finally:
            server.shutdown()
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
