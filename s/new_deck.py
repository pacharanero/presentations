# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

import argparse
from pathlib import Path
import shutil
import sys

from site_config import DECK_NAME


def main():
    parser = argparse.ArgumentParser(description='Start a Marp or Reveal.js deck.')
    renderer = parser.add_mutually_exclusive_group()
    renderer.add_argument('--marp', dest='renderer', action='store_const', const='marp')
    renderer.add_argument('--reveal', dest='renderer', action='store_const', const='reveal')
    parser.set_defaults(renderer='marp')
    parser.add_argument('slug', help='YYYY-slug, matching the planned talk page')
    args = parser.parse_args()
    if not DECK_NAME.fullmatch(args.slug):
        parser.error('deck name must be YYYY-slug in lowercase slug case')
    deck = Path(args.slug)
    try:
        deck.mkdir()  # Refuse to overwrite a directory, file or symlink.
    except FileExistsError:
        parser.error(f'{deck} already exists')

    year, slug = args.slug.split('-', 1)
    talk_url = f'https://marcusbaw.com/presentations/{year}/{slug}/'
    source_url = f'https://github.com/pacharanero/presentations/tree/live/{deck}'
    template = Path('_template') / args.renderer
    try:
        for path in template.iterdir():
            target = deck / path.name
            if path.suffix in {'.md', '.html'}:
                target.write_text(path.read_text(encoding='utf-8').replace('@TALK_URL@', talk_url)
                                  .replace('@SOURCE_URL@', source_url), encoding='utf-8')
            else:
                shutil.copyfile(path, target)
        name = 'Marp' if args.renderer == 'marp' else 'Reveal.js'
        # REUSE-IgnoreStart
        (deck / 'README.md').write_text(
            '<!-- SPDX-FileCopyrightText: 2026 Marcus Baw -->\n'
            '<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->\n\n'
            '# New talk\n\n'
            f'[Talk page]({talk_url})\n\n'
            f'Created from the {name} template in pacharanero/presentations.\n',
            encoding='utf-8',
        )
        # REUSE-IgnoreEnd
    except OSError as exc:
        print(f'{deck}: {exc}. Check the files before trying again.', file=sys.stderr)
        return 1
    print(f'Created {deck}/ ({name}). Edit the placeholders before committing.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
