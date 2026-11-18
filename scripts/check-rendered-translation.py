#!/usr/bin/env python3
"""Audit local links, source anchors and language metadata in Jekyll output."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from importlib.util import spec_from_file_location, module_from_spec

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('site', type=Path)
parser.add_argument('--baseurl', default='')
args = parser.parse_args()
site = args.site.resolve()
base = args.baseurl.rstrip('/')
root = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.lang = None
        self.h1 = 0
        self.feed(text)
    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'html':
            self.lang = attrs.get('lang')
        if tag == 'h1':
            self.h1 += 1
        if tag in ('a', 'link') and 'href' in attrs:
            self.urls.append(attrs['href'])
        if tag in ('img', 'script') and 'src' in attrs:
            self.urls.append(attrs['src'])

spec = spec_from_file_location('source_audit', root / 'scripts/check-translation.py')
module = module_from_spec(spec)
spec.loader.exec_module(module)
count = 0
pages = []
for entry in json.loads((root/'TRANSLATION_QA.json').read_text())['pages']:
    path = Path(entry['translation'])
    rendered = site / ('id/index.html' if path.name == 'README.md' else path.with_suffix('.html'))
    assert rendered.is_file(), rendered
    current = Page(rendered.read_text())
    assert current.lang == 'id', rendered
    assert current.h1 == 1, (rendered, current.h1)
    source = (root/entry['source']).read_text()
    assert module.anchors(source) <= current.ids, rendered
    relative = '/' + str(rendered.relative_to(site))
    for url in current.urls:
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc or url.startswith('//'):
            continue
        resolved = urlsplit(urljoin('https://preview.invalid'+base+relative, url))
        path = unquote(resolved.path)
        assert not base or path.startswith(base+'/'), (rendered, url)
        dest = site/path[len(base):].lstrip('/')
        if dest.is_dir():
            dest = dest/'index.html'
        assert dest.is_file(), (rendered, url, dest)
        if resolved.fragment and dest.suffix == '.html':
            assert unquote(resolved.fragment) in Page(dest.read_text()).ids, (rendered, url)
        count += 1
    pages.append(str(rendered.relative_to(site)))
print(f'PASS: {len(pages)} rendered pages; {count} local links/assets; source anchors, lang=id, one H1 per page')
