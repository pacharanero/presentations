# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

"""File selection and limits shared by the Pages build and local checks."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from deck_links import check_deck


DECK_GLOB = '[0-9][0-9][0-9][0-9]-*'
DECK_NAME = re.compile(r'[0-9]{4}-[a-z0-9]+(?:-[a-z0-9]+)*')
ROOT_FILES = ('index.html', '404.html', 'CNAME')
FILE_LIMIT = 10_000_000
SITE_LIMIT = 500_000_000
FORBIDDEN = {'node_modules', 's', 'CNAME', 'package.json', 'package-lock.json', 'yarn.lock', 'pnpm-lock.yaml'}
VIDEO = {'.avi', '.m4v', '.mkv', '.mov', '.mp4', '.mpeg', '.mpg', '.ogv', '.webm', '.wmv'}
EXPORTS = {'.csv', '.tsv'}


def deck_files(deck):
    for path in sorted(deck.iterdir()):
        if path.name.lower() in {'data', 'locations.txt'} or path.suffix.lower() in EXPORTS:
            raise ValueError(f'{path}: data exports are not allowed in a published deck')
        if path.name.startswith('.') or path.name in FORBIDDEN or path.suffix.lower() in VIDEO:
            raise ValueError(f'{path}: not allowed in a published deck')
        if path.is_symlink():
            raise ValueError(f'{path}: symlinks cannot be published')
        if path.is_dir():
            yield from deck_files(path)
        elif path.is_file():
            yield path
        else:
            raise ValueError(f'{path}: not a regular file')


def public_files():
    files = [Path(name) for name in ROOT_FILES]
    for path in files:
        if path.is_symlink() or not path.is_file():
            raise ValueError(f'{path}: expected a regular root file')

    decks = {}
    for deck in sorted(Path('.').glob(DECK_GLOB)):
        if not DECK_NAME.fullmatch(deck.name) or deck.is_symlink() or not deck.is_dir():
            raise ValueError(f'{deck}: expected a YYYY-slug deck directory')
        contents = list(deck_files(deck))
        if deck / 'index.html' not in contents or deck / 'README.md' not in contents:
            raise ValueError(f'{deck}: index.html and README.md are required')
        decks[deck] = contents
        files.extend(contents)

    size = sum(check_size(path) for path in files)
    if size >= SITE_LIMIT:
        raise ValueError(f'Pages artefact is {size:,} bytes; it must be under 500 MB')
    return files, decks


def check_size(path):
    size = path.stat().st_size
    if size > FILE_LIMIT:
        raise ValueError(f'{path}: {size:,} bytes exceeds the 10 MB file limit')
    return size


def check_source_sizes():
    names = subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'])
    for name in set(names.split(b'\0')) - {b''}:
        path = Path(os.fsdecode(name))
        if 'node_modules' in path.parts:
            raise ValueError(f'{path}: node_modules must not be committed')
        if path.is_file() and not path.is_symlink():
            check_size(path)


def build(files):
    output = Path('_site')
    if output.is_symlink() or (output.exists() and not output.is_dir()):
        raise ValueError('_site: expected a generated directory, not a link or other file')
    with TemporaryDirectory(dir='.', prefix='.build-') as scratch:
        staging = Path(scratch) / 'site'
        for path in files:
            dest = staging / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dest)
        if output.exists():
            shutil.rmtree(output)
        staging.rename(output)
    print(f'Built _site/ ({len(files)} files).')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('build', 'check'))
    args = parser.parse_args()
    try:
        files, decks = public_files()
        if args.command == 'build':
            build(files)
            return 0
        check_source_sizes()
        errors = [error for deck, contents in decks.items() for error in check_deck(deck, contents)]
        for error in errors:
            print(error, file=sys.stderr)
        if errors:
            return 1
        print(f'Checked {len(decks)} decks and {len(files)} publishable files.', flush=True)
        return subprocess.run(['reuse', 'lint'], check=False).returncode
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
