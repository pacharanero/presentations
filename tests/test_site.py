# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

from pathlib import Path
import subprocess
import sys
import shutil
from tempfile import TemporaryDirectory
import unittest


SITE = Path(__file__).resolve().parents[1] / 's' / 'site.py'
DECK = '2026-example'


class SiteTest(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        subprocess.run(['git', 'init', '--quiet', self.root], check=True)
        self.write('index.html', 'Index')
        self.write('404.html', 'Not found')
        self.write('CNAME', 'slides.marcusbaw.com\n')
        self.write(f'{DECK}/index.html', '<img src="img/example%20image.png">')
        self.write(f'{DECK}/img/example image.png', 'Asset bytes')
        self.write(f'{DECK}/README.md', 'https://marcusbaw.com/presentations/2026/example/\n\n'
                   'Imported from pacharanero/example at abcdef1\n')

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def run_site(self, action):
        return subprocess.run([sys.executable, '-B', SITE, action], cwd=self.root,
                              capture_output=True, text=True)

    def test_public_tree_is_an_allowlist_and_replaces_stale_output(self):
        self.write('spec/repo.md', 'Spec')
        self.write('.private/draft.html', 'Private')
        self.write('_template/index.html', 'Template')
        self.write('_site/old.html', 'Stale')
        result = self.run_site('build')
        self.assertEqual(result.returncode, 0, result.stderr)
        output = self.root / '_site'
        files = {file.relative_to(output).as_posix() for file in output.rglob('*') if file.is_file()}
        self.assertEqual(files, {'index.html', '404.html', 'CNAME', f'{DECK}/index.html',
                                 f'{DECK}/README.md', f'{DECK}/img/example image.png'})
        for name in files:
            self.assertEqual((output / name).read_bytes(), (self.root / name).read_bytes())

    def test_build_refuses_non_public_and_oversize_deck_files(self):
        for name in ('.private/draft.html', 'node_modules/foo.js', 'video.mp4'):
            with self.subTest(name=name):
                path = self.write(f'{DECK}/{name}', 'Blocked')
                result = self.run_site('build')
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('not allowed', result.stderr)
                if '/' in name:
                    path.unlink()
                    path.parent.rmdir()
                else:
                    path.unlink()
        path = self.root / DECK / 'large.png'
        with path.open('wb') as handle:
            handle.truncate(10_000_001)
        self.assertIn('10 MB file limit', self.run_site('build').stderr)

    def test_build_refuses_symlinks_to_private_files(self):
        private = self.write('.private/draft.html', 'Private')
        (self.root / DECK / 'draft.html').symlink_to(private)
        result = self.run_site('build')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('symlinks cannot be published', result.stderr)
        self.assertFalse((self.root / '_site').exists())

    def test_check_reports_reference_errors_and_accepts_local_assets(self):
        self.write(f'{DECK}/index.html', '''
          <link href="assets/theme.css" rel="stylesheet">
          <script src="https://cdn.jsdelivr.net/npm/reveal.js@6.0.1/dist/reveal.js"></script>
          <script src="https://cdn.jsdelivr.net/npm/reveal.js@latest/dist/reveal.js"></script>
          <img srcset="img/example%20image.png 1x, /absolute.png 2x">
          <section data-markdown="slides.md"></section>
          <section data-background-image="http://example.test/icon.png"></section>
          <a href="#/3">Slide 3</a>
        ''')
        self.write(f'{DECK}/assets/theme.css', '''
          @import "components.css";
          .slide { background: url('../img/example%20image.png'); }
          .other { background: url('../../.private/icon.png'); }
        ''')
        self.write(f'{DECK}/assets/components.css', '/* url(ignored.png) */')
        self.write(f'{DECK}/slides.md', '![missing](img/missing.png)\n')
        result = self.run_site('check')
        self.assertNotEqual(result.returncode, 0)
        errors = result.stderr.splitlines()
        self.assertEqual(len(errors), 5, result.stderr)
        for message in ('pin Reveal.js', 'deck-relative path', 'use HTTPS', 'leaves the deck',
                        'local file is missing'):
            self.assertIn(message, result.stderr)

    def test_check_requires_deck_provenance(self):
        self.write(f'{DECK}/README.md', 'No provenance or talk page.\n')
        result = self.run_site('check')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('expected a talk page URL', result.stderr)

    def test_check_accepts_ohtf_provenance_and_marp_builtin(self):
        self.write(f'{DECK}/README.md', 'https://marcusbaw.com/presentations/2026/example/\n\n'
                   'Imported from ohtf/example at abcdef1\n')
        self.write(f'{DECK}/theme.css', '''/* @theme example */
          @import 'default';
          @import 'missing.css';
        ''')
        self.write(f'{DECK}/other.css', "@import 'default';\n")
        result = self.run_site('check')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stderr.splitlines(), [
            f'{DECK}/other.css: local file is missing from the published deck: default',
            f'{DECK}/theme.css: local file is missing from the published deck: missing.css',
        ])

    def test_build_rejects_data_exports(self):
        for name in ('data/results.json', 'img/results.CSV', 'locations.txt'):
            with self.subTest(name=name):
                path = self.write(f'{DECK}/{name}', 'Fixture')
                self.assertIn('data exports are not allowed', self.run_site('build').stderr)
                path.unlink()
                if path.parent.name == 'data':
                    path.parent.rmdir()

    def test_check_requires_reveal_slide_hashes(self):
        self.write(f'{DECK}/index.html', '<script>Reveal.initialize({hash: false});</script>')
        self.assertIn('set hash: true', self.run_site('check').stderr)

    def test_starters_create_the_right_files_and_do_not_overwrite(self):
        template = SITE.parents[1] / '_template'
        shutil.copytree(template, self.root / '_template')
        script = SITE.with_name('new_deck.py')
        for args, slug in (([], '2026-new-marp'), (['--reveal'], '2026-new-reveal')):
            with self.subTest(slug=slug):
                command = [sys.executable, '-B', script, *args, slug]
                created = subprocess.run(command, cwd=self.root, capture_output=True, text=True)
                self.assertEqual(created.returncode, 0, created.stderr)
                deck = self.root / slug
                index = (deck / 'index.html').read_text()
                self.assertIn(f'https://marcusbaw.com/presentations/2026/{slug[5:]}/', index)
                self.assertNotIn('@TALK_URL@', index)
                self.assertEqual((deck / 'slides.md').exists(), not args)
                self.assertNotEqual(subprocess.run(command, cwd=self.root, capture_output=True).returncode, 0)
        self.assertNotEqual(subprocess.run([sys.executable, '-B', script, '../invalid'], cwd=self.root,
                                          capture_output=True).returncode, 0)
        self.write('snapshots/example.pdf', 'fixture')
        self.assertEqual(self.run_site('build').returncode, 0)
        self.assertFalse((self.root / '_site' / '_template').exists())
        self.assertFalse((self.root / '_site' / 'snapshots').exists())


if __name__ == '__main__':
    unittest.main()
