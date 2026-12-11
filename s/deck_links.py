# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0

"""Check the static URL forms used by Reveal.js and Marp decks."""

from html.parser import HTMLParser
import posixpath
import re
from urllib.parse import unquote, urlsplit


URL_ATTRS = {
    'href', 'xlink:href', 'src', 'poster', 'action', 'formaction', 'cite',
    'background', 'data-src', 'data-markdown', 'data-background',
    'data-background-image', 'data-background-iframe', 'parallaxbackgroundimage',
}
CSS_URL = re.compile(
    r'''url\(\s*(?:"([^"]*)"|'([^']*)'|([^\s)]+))\s*\)|@import\s+(?:"([^"]*)"|'([^']*)')''',
    re.IGNORECASE,
)
MD_URL = re.compile(
    r'\]\(\s*(?:<([^>]+)>|([^\s()]*(?:\([^()]*\)[^\s()]*)*))'
    r'|^ {0,3}\[[^\]\n]+\]:[ \t]*(?:<([^>]+)>|(\S+))|<(https?://[^>\s]+)>',
    re.MULTILINE | re.IGNORECASE,
)
PROVENANCE = re.compile(r'^(?:Imported from (?:pacharanero|ohtf)/[\w.-]+ at [0-9a-fA-F]{7,40}\.?|'
                        r'Created from the (?:Marp|Reveal\.js) template in pacharanero/presentations\.)[ \t]*$', re.MULTILINE)
TALK_LINK = re.compile(r'https://marcusbaw\.com/presentations/\d{4}/[a-z0-9-]+/?(?=$|[\s)>])')
VERSION = re.compile(r'\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?')
MARP_THEME = re.compile(r'/\*\s*@theme\s+[\w-]+\s*\*/')
MARP_BUILTINS = {'default', 'gaia', 'uncover'}


def matches(pattern, text):
    return (next(part for part in match.groups() if part is not None) for match in pattern.finditer(text))


def css_urls(text):
    return matches(CSS_URL, re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL))


def srcset_urls(value):
    # A data URI contains a comma in the URL itself, not between candidates.
    while value := value.lstrip(' ,\t\n\r\f'):
        url, _, tail = re.match(r'(\S+)(\s*)(.*)', value, re.DOTALL).groups()
        if url.endswith(','):
            yield url.rstrip(',')
            value = tail
        else:
            yield url
            _, _, value = tail.partition(',')


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.inline = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key, value in attrs.items():
            if not value:
                continue
            if key in URL_ATTRS or (tag == 'object' and key == 'data'):
                self.urls.append(value)
            elif key in {'srcset', 'data-srcset', 'imagesrcset'}:
                self.urls.extend(srcset_urls(value))
            elif key in {'data-background-video', 'ping'}:
                self.urls.extend(re.split(r'\s*,\s*|\s+', value.strip()))
            elif key == 'style' or (value.lstrip().startswith('url(') and tag in {'path', 'rect', 'g', 'use', 'svg'}):
                self.urls.extend(css_urls(value))
        if tag == 'style':
            self.inline = 'style'
        elif tag == 'textarea' and 'data-template' in attrs:
            self.inline = 'textarea'
        elif tag == 'script' and attrs.get('type') == 'text/template':
            self.inline = 'script'
        elif tag == 'meta' and (attrs.get('http-equiv') or '').lower() == 'refresh':
            match = re.search(r';\s*url\s*=\s*(.*)', attrs.get('content') or '', re.IGNORECASE)
            if match:
                self.urls.append(match[1].strip(' \t\"\''))

    def handle_endtag(self, tag):
        if tag == self.inline:
            self.inline = None

    def handle_data(self, text):
        if self.inline == 'style':
            self.urls.extend(css_urls(text))
        elif self.inline in {'script', 'textarea'}:
            self.urls.extend(matches(MD_URL, text))
            embedded = LinkParser()
            embedded.feed(text)
            self.urls.extend(embedded.urls)


def references(path):
    suffix = path.suffix.lower()
    if suffix not in {'.html', '.svg', '.css', '.md', '.markdown'}:
        return []
    text = path.read_text(encoding='utf-8-sig')
    if suffix == '.css':
        if MARP_THEME.search(text):
            # Marp resolves bare built-in theme imports during HTML generation.
            return (url for url in css_urls(text) if url not in MARP_BUILTINS)
        return css_urls(text)
    if suffix in {'.md', '.markdown'}:
        text = re.sub(r'^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$', '', text,
                      flags=re.MULTILINE | re.DOTALL)
    parser = LinkParser()
    parser.feed(text)
    parser.close()
    if suffix in {'.md', '.markdown'}:
        parser.urls.extend(matches(MD_URL, text))
    return parser.urls


def url_error(url, relative_to, published):
    url = url.strip()
    try:
        parts = urlsplit(url)
    except ValueError as exc:
        return f'invalid URL ({exc})'
    if parts.scheme.lower() == 'http':
        return 'use HTTPS instead of HTTP'
    if parts.hostname == 'cdn.jsdelivr.net':
        package = re.match(r'^/npm/reveal\.js(?:@([^/]+))?(?:/|$)', unquote(parts.path), re.IGNORECASE)
        if package and not VERSION.fullmatch(package[1] or ''):
            return 'pin Reveal.js to an exact version'
        github = re.match(r'^/gh/hakimel/reveal\.js(?:@([^/]+))?(?:/|$)', unquote(parts.path), re.IGNORECASE)
        if github and not VERSION.fullmatch((github[1] or '').removeprefix('v')):
            return 'pin Reveal.js to an exact version'
    if parts.scheme or parts.netloc or not parts.path:
        return None
    path = unquote(parts.path).replace('\\', '/')
    if path.startswith('/'):
        return 'use a deck-relative path'
    target = posixpath.normpath((relative_to.parent / path).as_posix())
    if target == '..' or target.startswith('../'):
        return 'reference leaves the deck'
    if not (target in published or posixpath.join(target, 'index.html').removeprefix('./') in published):
        return 'local file is missing from the published deck'
    return None


def check_deck(deck, contents):
    readme = (deck / 'README.md').read_text(encoding='utf-8-sig')
    if not TALK_LINK.search(readme) or not PROVENANCE.search(readme):
        yield f'{deck}/README.md: expected a talk page URL and import or template provenance'
    published = {path.relative_to(deck).as_posix() for path in contents}
    index = (deck / 'index.html').read_text(encoding='utf-8-sig')
    reveal = re.search(r'Reveal\.initialize\s*\(\s*\{(.*?)\}\s*\)', index, re.DOTALL)
    if reveal and re.findall(r'\bhash\s*:\s*(true|false)\b', reveal[1])[-1:] != ['true']:
        yield f'{deck}/index.html: set hash: true in Reveal.initialize to preserve slide links'
    for path in contents:
        for url in dict.fromkeys(references(path)):
            error = url_error(url, path.relative_to(deck), published)
            if error:
                yield f'{path}: {error}: {url}'
