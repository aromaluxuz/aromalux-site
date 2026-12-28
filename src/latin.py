"""Uzbek Latin -> new Latin (law ZRU-1184): Oʻ -> Ö, Gʻ -> Ğ, Sh -> Ş, Ch -> Ç. The tutuq belgisi (ʼ) stays.

Applied by build.py to the rendered Uzbek pages: text nodes, a few text attributes, the text of Telegram
prefill links and the string values of JSON scripts. Names of brands, aromas, clients, research authors and
English words are kept as they are (KEEP).
"""
import html as _html
import json
import re
import urllib.parse

# Words and names that keep their spelling (matched as whole words, case-sensitive).
KEEP = [
    'Dubai Chocolate', 'Shangri-La', 'Dr. Shirin Atakhan', 'China House', "Ko'hna Chig'atoy", 'Tashkent Perfect University',
    'Toshkent Plast Polimer', 'Wise School', 'Bank-moliya', 'Chebat', 'Michon', 'Research', 'Psychology', 'Physiology',
    'Behavior', 'Marketing', 'Journal', 'Hospitality', 'Management', 'Neuroscience', 'Sport', 'Exercise', 'Consumer',
    'Services', 'Retailing', 'Business', 'Fenko', 'Loock', 'Guéguen', 'Petr', 'Spangenberg', 'Raudenbush',
    'Lehrner', 'Moss', 'Herrmann', 'Leenders', 'Roschk', 'Hosseinpour', 'Denizci Guillet', 'Westin', 'Bluetooth',
    'Wi-Fi', 'HVAC', 'Fosfor', 'Exclusive Mebel', 'Bakery', 'Smart', 'Imperator', 'Harmoniya', 'Cambridge',
    'Learning', 'Center', 'Holding', 'Telegram', 'Instagram', 'Yandex', 'Google', 'BIBINOR', 'Enrico Marinelli',
    'Berra Mode', 'Hotel Marwa', 'Resort House', 'Mix Burger', 'Master IELTS', 'RIKS Education', 'Skillline',
    'Faktura.uz', 'Asakabank', 'Taksim', 'Safia', 'GUDWUD', 'BARTONI', 'NRG BI', 'TIFT University', 'MORO', 'EVOS',
    'ZEEKR', 'MAFF', 'AROMALUX', 'MULTI SPRAY PRODUCTION', 'Ratneshwar',
    'Ko&#39;hna Chig&#39;atoy', 'Ko&#x27;hna Chig&#x27;atoy',
]
_KEEP_RE = re.compile('|'.join(r'(?<![\w])' + re.escape(k) + r'(?![\w])' for k in sorted(KEEP, key=len, reverse=True)))
_URLISH = re.compile(r'(https?://\S+|www\.\S+|[\w.+-]+@[\w-]+\.[\w.]+|@\w+|\b[\w-]+\.(?:webp|png|jpg|mp4|html|css|js|uz)\b)')
_OKINA = 'ʻ‘'  # oʻ gʻ marks used in the sources


def _conv(s):
    s = re.sub('O[%s]' % _OKINA, 'Ö', s)
    s = re.sub('o[%s]' % _OKINA, 'ö', s)
    s = re.sub('G[%s]' % _OKINA, 'Ğ', s)
    s = re.sub('g[%s]' % _OKINA, 'ğ', s)
    s = re.sub(r'S[Hh]', 'Ş', s)
    s = s.replace('sh', 'ş')
    s = re.sub(r'C[Hh]', 'Ç', s)
    s = s.replace('ch', 'ç')
    return s


def text(s):
    """Convert one piece of Uzbek text, keeping protected names, links and file names."""
    if not s:
        return s
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return '\x00%d\x00' % (len(keep) - 1)
    s = _URLISH.sub(hold, s)
    s = _KEEP_RE.sub(hold, s)
    s = _conv(s)
    return re.sub('\x00(\\d+)\x00', lambda m: keep[int(m.group(1))], s)


_SKIP_KEYS = {'@context', '@type', '@id', 'url', 'image', 'logo', 'contentUrl', 'thumbnailUrl', 'sameAs', 'email',
              'telephone', 'taxID', 'inLanguage', 'uploadDate', 'duration', 'citation', 'opens', 'closes', 'dayOfWeek',
              'item', 'mainEntityOfPage', 'tg', 'biznes', 'img', 'id', 'anchor', 'href', 'priceCurrency', 'lowPrice',
              'foundingDate', 'legalName', 'alternateName'}


def _walk(x, key=None):
    if isinstance(x, dict):
        return {k: (v if k in _SKIP_KEYS else _walk(v, k)) for k, v in x.items()}
    if isinstance(x, list):
        return [_walk(v, key) for v in x]
    if isinstance(x, str):
        return text(x)
    return x


_ATTRS = ('alt', 'title', 'aria-label', 'data-label', 'data-cap', 'data-name', 'data-lb-close', 'data-lb-prev', 'data-lb-next',
          'data-lb-title', 'placeholder')
_ATTR_RE = re.compile(r'(\s(?:%s)=")([^"]*)(")' % '|'.join(map(re.escape, _ATTRS)))
_META_RE = re.compile(r'(<meta\s+(?:name="description"|property="og:(?:title|description)")\s+content=")([^"]*)(")')
_HREF_RE = re.compile(r'(href="https://t\.me/[^"?]+\?text=)([^"&]*)(")')


def _tag(t):
    t = _ATTR_RE.sub(lambda m: m.group(1) + text(m.group(2)) + m.group(3), t)
    t = _META_RE.sub(lambda m: m.group(1) + text(m.group(2)) + m.group(3), t)
    t = _HREF_RE.sub(lambda m: m.group(1) + urllib.parse.quote(text(urllib.parse.unquote(m.group(2))), safe='') + m.group(3), t)
    return t


_RAW = re.compile(r'(<ol class="srcs">.*?</ol>)', re.S)  # research sources: English titles and author names


def page(doc):
    """Convert a rendered Uzbek HTML page."""
    chunks = _RAW.split(doc)
    return ''.join(c if c.startswith('<ol class="srcs">') else _page(c) for c in chunks)


def _page(doc):
    out = []
    parts = re.split(r'(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<[^>]+>)', doc, flags=re.S | re.I)
    for p in parts:
        if not p:
            continue
        low = p[:40].lower()
        if low.startswith('<style'):
            out.append(p)
        elif low.startswith('<script'):
            m = re.match(r'(<script\b[^>]*>)(.*?)(</script>)', p, re.S | re.I)
            if m and 'json' in m.group(1):
                data = json.loads(m.group(2))
                body = json.dumps(_walk(data), ensure_ascii=False).replace('</', '<\\/')
                out.append(m.group(1) + body + m.group(3))
            else:
                out.append(p)
        elif p.startswith('<'):
            out.append(_tag(p))
        else:
            out.append(text(p))
    return ''.join(out)


def leftovers(doc):
    """Words in visible text that still hold old letters (for the build report)."""
    vis = re.sub(r'<ol class="srcs">.*?</ol>|<script\b.*?</script>|<style\b.*?</style>|<[^>]+>', ' ', doc, flags=re.S | re.I)
    vis = _KEEP_RE.sub(' ', _URLISH.sub(' ', _html.unescape(vis)))
    return sorted(set(re.findall(r"\w*(?:[OoGg][ʻ‘]|[Ss][Hh]|[Cc][Hh])\w*", vis)))
