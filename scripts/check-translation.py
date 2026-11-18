#!/usr/bin/env python3
"""Check the Indonesian translation's source and structural invariants."""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
META = json.loads((ROOT / 'TRANSLATION_QA.json').read_text())
ERRORS = []

def check(condition, message):
    if not condition:
        ERRORS.append(message)

def body(text):
    if not text.startswith('---\n'):
        return text
    # Locale front matter, attribution notice, and navigation precede content.
    return text.split('---\n', 2)[2].lstrip('\n').split('\n\n', 2)[2]

def fences(text):
    return re.findall(r'^```[^\n]*\n.*?^```[^\S\n]*$', text, re.M | re.S)

def prose(text):
    return re.sub(r'^```[^\n]*\n.*?^```[^\S\n]*$', '', text, flags=re.M | re.S)

def headings(text):
    return re.findall(r'^(#{1,6}) (.+)$', prose(text), re.M)

def anchors(text):
    result = {a or b for a, b in re.findall(r'\{#([^}]+)\}|<a id="([^"]+)"', text)}
    counts = {}
    for _, heading in headings(text):
        if '{#' in heading:
            continue
        slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        n = counts.get(slug, 0)
        counts[slug] = n + 1
        result.add(slug + (f'-{n}' if n else ''))
    return result

def links(text):
    return re.findall(r'\]\(([^)]+)\)', prose(text))

expected = {str(p.relative_to(ROOT)) for p in (ROOT / 'review').rglob('*.md')} | {'README.md'}
check(expected == {p['source'] for p in META['pages']}, 'source inventory differs from manifest')
check({'id/' + p for p in expected} == {str(p.relative_to(ROOT)) for p in (ROOT / 'id').rglob('*.md')}, 'locale inventory differs from source')
for page in META['pages']:
    name = page['source']
    source = (ROOT / name).read_text()
    target = ROOT / page['translation']
    check(target.exists(), name + ': translation missing')
    if not target.exists():
        continue
    translated = body(target.read_text())
    check(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == page['source_sha256'], name + ': source changed; review required')
    check([h[0] for h in headings(source)] == [h[0] for h in headings(translated)], name + ': heading hierarchy changed')
    check(fences(source) == fences(translated), name + ': fenced code changed')
    check(len(re.findall(r'^\s*(?:[-*]|\d+\.)\s', prose(source), re.M)) == len(re.findall(r'^\s*(?:[-*]|\d+\.)\s', prose(translated), re.M)), name + ': list item count changed')
    check(anchors(source) <= anchors(translated), name + ': source anchors missing')
    normalize = lambda url: re.sub(r'\s+', '', url)
    original_urls = [normalize(u) for u in links(source)]
    target_urls = [normalize(u) for u in links(translated)]
    if name == 'README.md':
        original_urls = ['../LICENSE' if u == 'LICENSE' else u for u in original_urls]
    check(original_urls == target_urls, name + ': link targets/order changed')
    for pattern in (r'(?<!`)`[^`\n]+`(?!`)', r'<!--.*?-->', r'(?:href|src)="([^"]+)"', r'<(https?://[^>]+)>'):
        check(re.findall(pattern, source, re.S) == re.findall(pattern, translated, re.S), name + ': protected literals changed')
    for url in target_urls:
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc:
            continue
        dest = (target.parent / unquote(parsed.path)).resolve() if parsed.path else target
        check(dest.exists(), name + ': missing local target ' + url)
        if dest.exists() and parsed.fragment and dest.suffix == '.md':
            check(unquote(parsed.fragment) in anchors(dest.read_text()), name + ': missing fragment ' + url)
    print('CHECK', name)
for file in (ROOT / 'id').rglob('*.md'):
    check(not any(line.endswith((' ', '\t')) for line in file.read_text().splitlines()), str(file.relative_to(ROOT)) + ': trailing whitespace')
if ERRORS:
    print('\n'.join('FAIL ' + e for e in ERRORS), file=sys.stderr)
    sys.exit(1)
print(f"PASS: {len(META['pages'])} pages; source hashes, coverage, headings, code, anchors, literals and local links")
