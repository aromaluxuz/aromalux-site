"""Tell Yandex, Bing and other IndexNow engines which pages of aromalux.uz changed.

  python3 indexnow.py PREV_DIR NEW_DIR            compare two builds and send the changed pages
  python3 indexnow.py PREV_DIR NEW_DIR --dry-run  only print what would be sent

PREV_DIR is the site that was online before this upload (the html branch), NEW_DIR is the new dist/.
A page counts as changed when its index.html is new, removed or different. The daily cache tag (?v=YYYYMMDD)
and the footer year are ignored, so a rebuild without real edits sends nothing.
If PREV_DIR is missing or has no key file yet (IndexNow just switched on), every page is sent once.

One POST to api.indexnow.org is shared with all engines in the protocol (Bing, Yandex, Naver, Seznam, Yep).
Google does not take part; for Google the sitemap in Search Console is enough.
The script never fails the deploy: on any network or API error it prints a warning and exits with 0.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content_ru as C  # noqa: E402

ENDPOINT = 'https://api.indexnow.org/indexnow'
NOISE = [re.compile(r'\?v=\d{8}'), re.compile(r'© \d{4}')]


def pages(root):
    """{url path: normalized html} for every index.html under root."""
    out = {}
    if not root or not os.path.isdir(root):
        return out
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith('.')]
        if 'index.html' not in files:
            continue
        rel = os.path.relpath(d, root).replace(os.sep, '/')
        path = '/' if rel == '.' else '/' + rel.strip('/') + '/'
        if path.endswith('/404/'):   # error page, not a real address
            continue
        html = open(os.path.join(d, 'index.html'), encoding='utf-8', errors='replace').read()
        for rx in NOISE:
            html = rx.sub('', html)
        out[path] = html
    return out


def changed(prev_dir, new_dir, key=''):
    old, new = pages(prev_dir), pages(new_dir)
    if not old or (key and not os.path.exists(os.path.join(prev_dir, key + '.txt'))):
        return sorted(new), 'first run: all pages'
    paths = sorted(p for p in set(old) | set(new) if old.get(p) != new.get(p))
    return paths, '%d changed of %d' % (len(paths), len(new))


def key_is_live(key, tries=5):
    url = '%s/%s.txt' % (C.SITE, key)
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                if r.read().decode('utf-8', 'replace').strip() == key:
                    return True
        except (urllib.error.URLError, OSError) as e:
            print('key file not reachable yet (%s), retry %d' % (e, i + 1))
        time.sleep(10)
    return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry = '--dry-run' in sys.argv
    if len(args) != 2:
        print(__doc__)
        return 2
    key = getattr(C, 'INDEXNOW_KEY', '')
    paths, why = changed(args[0], args[1], key)
    urls = [C.SITE + p for p in paths][:10000]
    print('IndexNow: %s' % why)
    for u in urls:
        print('  ' + u)
    if not urls:
        print('IndexNow: nothing to send')
        return 0
    if dry or not key:
        print('IndexNow: dry run, nothing sent' if dry else 'IndexNow: no key in content_ru.INDEXNOW_KEY, nothing sent')
        return 0
    if not key_is_live(key):
        print('::warning::IndexNow: %s/%s.txt is not online, nothing sent' % (C.SITE, key))
        return 0
    body = json.dumps({'host': urllib.parse.urlparse(C.SITE).hostname, 'key': key,
                       'keyLocation': '%s/%s.txt' % (C.SITE, key), 'urlList': urls}).encode('utf-8')
    req = urllib.request.Request(ENDPOINT, data=body, method='POST',
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print('IndexNow: sent %d URL, answer %d (200 = accepted, 202 = accepted, key check pending)' % (len(urls), r.status))
    except urllib.error.HTTPError as e:
        print('::warning::IndexNow: answer %d %s' % (e.code, e.read()[:300].decode('utf-8', 'replace')))
    except (urllib.error.URLError, OSError) as e:
        print('::warning::IndexNow: request failed: %s' % e)
    return 0


if __name__ == '__main__':
    sys.exit(main())
