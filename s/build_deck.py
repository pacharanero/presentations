# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

import argparse
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from site_config import DECK_NAME


def main():
    parser = argparse.ArgumentParser(description='Rebuild a Marp starter deck.')
    parser.add_argument('deck', help='YYYY-slug, or _template/marp for the starter')
    args = parser.parse_args()
    if not (DECK_NAME.fullmatch(args.deck) or args.deck == '_template/marp'):
        parser.error('expected a repository deck name')
    deck = Path(args.deck)
    if deck.is_symlink() or not (deck / 'slides.md').is_file() or not (deck / 'theme.css').is_file():
        parser.error('expected slides.md and theme.css from the Marp starter')
    if not shutil.which('npx'):
        parser.error('install Node.js and npm to rebuild Marp decks')
    with TemporaryDirectory(dir=deck) as tmp:
        path = Path(tmp) / 'index.html'
        try:
            subprocess.run(['npx', '--yes', '@marp-team/marp-cli@4.5.1', 'slides.md',
                            '--html', '--theme-set', './theme.css', '--output', str(path.resolve())],
                           cwd=deck, check=True)
            # REUSE-IgnoreStart
            html = path.read_text(encoding='utf-8').replace('<!DOCTYPE html>', '''<!DOCTYPE html>
<!-- SPDX-FileCopyrightText: 2026 Marcus Baw; Marp team and runtime contributors -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 AND MIT -->
''', 1)
            # REUSE-IgnoreEnd
            path.write_text(html, encoding='utf-8')
            path.replace(deck / 'index.html')
        except (OSError, subprocess.CalledProcessError) as exc:
            print(exc, file=sys.stderr)
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
