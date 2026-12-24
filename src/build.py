"""Build the AROMALUX site.

  python3 build.py prod     -> ../dist        (static site for Sprinthost: pretty URLs, self-hosted fonts, SEO files)
  python3 build.py preview  OUT_DIR           (draft preview: relative links, inline CSS/JS, Google Fonts, draft banner)

Two languages: Russian at / and /biznes/, Uzbek (Latin) at /uz/ and /uz/biznes/ (preview: uz.html, uz-biznes.html).

In preview mode index.html is a body fragment (the preview host wraps it in a document); biznes.html is a full page.
"""
import datetime
import json
import os
import shutil
import sys
import re
import urllib.parse

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup, escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content_ru as C  # noqa: E402
import content_biznes_ru as B  # noqa: E402
import content_uz as CU  # noqa: E402
import content_biznes_uz as BU  # noqa: E402
import content_aromas as A  # noqa: E402
import content_samarkand as S  # noqa: E402
import content_dilery as DL  # noqa: E402
import content_cases as V  # noqa: E402
import content_pages as P  # noqa: E402
import content_masla as OILS  # noqa: E402
import latin  # noqa: E402
import stati  # noqa: E402

ARTICLES = stati.load()

# Uzbek pages in the new Latin (Ö Ğ Ş Ç, law ZRU-1184), project rule since 12.2026. False = current Latin (oʻ gʻ sh ch).
UZ_NEW_LATIN = True
CU.T.update(P.T_EXTRA)

TG_ICON = ('<svg class="tg-ico" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M21.9 4.3 18.7 19.4c-.2 1-.9 1.3-1.8.8'
           'l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.3-5 9.2-8.3c.4-.4-.1-.6-.6-.2L6.2 13.1l-4.9-1.5c-1-.3-1.1-1 .2-1.5L20.6 2.8c.9-.3 1.6.2 1.3 1.5Z"/></svg>')


def q(text):
    return urllib.parse.quote(text, safe='')



PAGES = {  # (lang, page) -> prod path, preview file
    ('ru', 'home'): ('/', 'index.html'), ('ru', 'biznes'): ('/biznes/', 'biznes.html'),
    ('uz', 'home'): ('/uz/', 'uz.html'), ('uz', 'biznes'): ('/uz/biznes/', 'uz-biznes.html'),
    ('ru', 'aromaty'): ('/aromaty/', 'aromaty.html'), ('uz', 'aromaty'): ('/uz/aromaty/', 'uz-aromaty.html'),
    ('ru', 'samarkand'): ('/samarkand/', 'samarkand.html'), ('uz', 'samarkand'): ('/uz/samarkand/', 'uz-samarkand.html'),
}
_NEW = {'diffuzory': 'diffuzory', 'arenda': 'arenda', 'dom': 'dlya-doma-i-avto'}
for _pid, _slug in _NEW.items():
    PAGES[('ru', _pid)] = ('/%s/' % _slug, '%s.html' % _slug)
    PAGES[('uz', _pid)] = ('/uz/%s/' % _slug, 'uz-%s.html' % _slug)
for _slug in P.IND_ORDER:
    PAGES[('ru', 'ind-' + _slug)] = ('/biznes/%s/' % _slug, 'biznes-%s.html' % _slug)
    PAGES[('uz', 'ind-' + _slug)] = ('/uz/biznes/%s/' % _slug, 'uz-biznes-%s.html' % _slug)
if DL.ACTIVE:
    PAGES[('ru', 'dilery')] = ('/dileram/', 'dileram.html')
    PAGES[('uz', 'dilery')] = ('/uz/dileram/', 'uz-dileram.html')
# Error page: written to /404/ and /uz/404/ for Apache ErrorDocument. Not in PAGE_IDS, so not in sitemap.xml or llms.txt.
PAGES[('ru', '404')] = ('/404/', '404.html')
PAGES[('uz', '404')] = ('/uz/404/', 'uz-404.html')
PINNED = next((a for a in ARTICLES if a.get('pin')), None)   # shown on the home, diffusers and articles pages
PAGES[('ru', 'stati')] = ('/stati/', 'stati.html')
PAGES[('uz', 'stati')] = ('/uz/stati/', 'uz-stati.html')
for _a in ARTICLES:
    PAGES[('ru', 'st-' + _a['slug'])] = ('/stati/%s/' % _a['slug'], 'stati-%s.html' % _a['slug'])
    PAGES[('uz', 'st-' + _a['slug'])] = ('/uz/stati/%s/' % _a['slug'], 'uz-stati-%s.html' % _a['slug'])
PAGE_IDS = (('home', 'biznes', 'diffuzory', 'aromaty', 'arenda', 'dom') + tuple('ind-' + x for x in P.IND_ORDER) + ('samarkand',)
            + (('dilery',) if DL.ACTIVE else ())
            + (('stati',) + tuple('st-' + a['slug'] for a in ARTICLES) if ARTICLES else ()))
LASTMOD = {'st-' + a['slug']: a['updated'] for a in ARTICLES}
MODEL_IDS = {m['name']: m['id'] for m in C.MODELS}


def aroma_slug(name):
    return name.lower().replace(' ', '-').replace('.', '').replace('é', 'e')


def model_id(token):
    for n in sorted(MODEL_IDS, key=len, reverse=True):
        if token.startswith(n):
            return MODEL_IDS[n]
    return None


def webp_size(path):
    """(width, height) of a .webp file from its header (VP8, VP8L or VP8X), or None. No Pillow needed."""
    with open(path, 'rb') as f:
        b = f.read(30)
    if len(b) < 30 or b[:4] != b'RIFF' or b[8:12] != b'WEBP':
        return None
    kind = b[12:16]
    if kind == b'VP8 ':
        return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    if kind == b'VP8L':
        v = int.from_bytes(b[21:25], 'little')
        return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1
    if kind == b'VP8X':
        return int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1
    return None


def img_wh(name):
    """width="…" height="…" for an image in static/img, so the browser knows its shape before it loads."""
    wh = webp_size(os.path.join(HERE, 'static', 'img', name))
    return Markup(' width="%d" height="%d"' % wh) if wh else Markup('')


def ld(x):
    return Markup(json.dumps(x, ensure_ascii=False).replace('</', '<\\/'))


def jsonld_home(K, lang):
    home = C.SITE + PAGES[(lang, 'home')][0]
    out = []
    if lang == 'ru':
        out.append({
            '@context': 'https://schema.org', '@type': 'Organization', '@id': C.SITE + '/#org',
            'name': 'AROMALUX', 'alternateName': ['Арома Люкс', 'Aroma Lux', 'Аромалюкс'],
            'legalName': 'ООО «MULTI SPRAY PRODUCTION»', 'url': C.SITE + '/',
            'logo': C.SITE + '/assets/img/favicon-192.png', 'foundingDate': str(C.FOUNDED),
            'email': C.CONTACT['email'], 'telephone': C.CONTACT['phone1_href'], 'taxID': '306217870',
            'sameAs': ['https://t.me/' + C.CONTACT['tg'], 'https://t.me/' + C.CONTACT['tg_channel'],
                       'https://instagram.com/' + C.CONTACT['ig']],
            'description': 'Ароматизация помещений для бизнеса в Узбекистане: диффузоры и масла AROMALUX, подбор аромата и установка.',
            'areaServed': {'@type': 'Country', 'name': 'Узбекистан'},
        })
        days = {'Mo': 'Monday', 'Tu': 'Tuesday', 'We': 'Wednesday', 'Th': 'Thursday', 'Fr': 'Friday', 'Sa': 'Saturday', 'Su': 'Sunday'}
        order = list(days)
        for p in C.POINTS:
            d0, d1, o, c = p['spec'][0]
            out.append({
                '@context': 'https://schema.org', '@type': 'Store', '@id': C.SITE + '/#' + p['id'],
                'name': 'AROMALUX ' + p['city'], 'parentOrganization': {'@id': C.SITE + '/#org'},
                'url': C.SITE + '/', 'telephone': p['phone'], 'image': C.SITE + '/assets/img/og-aromalux.jpg',
                'priceRange': 'от 550 000 сум',
                'address': {'@type': 'PostalAddress', 'streetAddress': p['street'] + ' (' + p['note'] + ')',
                            'addressLocality': p['locality'], 'addressRegion': p['region'], 'addressCountry': 'UZ'},
                'geo': {'@type': 'GeoCoordinates', 'latitude': p['lat'], 'longitude': p['lon']},
                'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
                                               'dayOfWeek': [days[x] for x in order[order.index(d0):order.index(d1) + 1]],
                                               'opens': o, 'closes': c}],
            })
    out.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'url': home,
                'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in K.FAQ]})
    return [ld(x) for x in out]


def jsonld_biznes(Bk, lang, headline):
    art = {'@context': 'https://schema.org', '@type': 'Article', 'headline': headline,
           'description': Bk.LEAD, 'inLanguage': lang, 'author': {'@id': C.SITE + '/#org'}, 'publisher': {'@id': C.SITE + '/#org'},
           'mainEntityOfPage': C.SITE + PAGES[(lang, 'biznes')][0],
           'citation': ['https://doi.org/' + d for _, d in Bk.SOURCES]}
    return [ld(art)]


def render_lang(env, lang, prod, css, js, fonts_css=''):
    K, Bk = (C, B) if lang == 'ru' else (CU, BU)
    T = getattr(K, 'T', {})

    def _(text):
        return T.get(text, text)

    def url(name, lg=lang):
        return PAGES[(lg, name)][0 if prod else 1]

    def asset(p):
        return ('/assets/' if prod else 'assets/') + p

    def nav_for(page):
        items = []
        for href, label in P.NAV[lang]:
            if not href.startswith('#'):
                items.append((url(href), label))
            else:
                items.append((href if page == 'home' else url('home') + href, label))
        return items

    def alts(page):
        return [('ru', C.SITE + PAGES[('ru', page)][0]), ('uz', C.SITE + PAGES[('uz', page)][0]),
                ('x-default', C.SITE + PAGES[('ru', page)][0])]

    other = 'uz' if lang == 'ru' else 'ru'
    switch_label = 'Oʻzbekcha' if lang == 'ru' else 'Русский'
    common = dict(
        prod=prod, lang=lang, _=_, c=C.CONTACT, trk=C.TRACKING, points=K.POINTS, url=url, asset=asset, tg_icon=Markup(TG_ICON),
        css=Markup(css), js=Markup(js), fonts_css=Markup(fonts_css), site=C.SITE, founded=C.FOUNDED, year=datetime.date.today().year,
        ver=datetime.date.today().strftime('%Y%m%d'), font_preload='bx6ANxqUneKx06UkIXISn3F4Cl2I.woff2',
        img_wh=img_wh, price_from=C.PRICE_FROM, oil_from=C.OIL_FROM, switch_label=switch_label, proj_more=Bk.PROJECT['more'],
        has_stati=bool(ARTICLES), pinned=dict(h1=PINNED[lang]['h1'], lead=PINNED[lang]['lead'], url=url('st-' + PINNED['slug']),
                                              icons=[Markup(ART_ICONS[k]) for k in ('diffuser', 'reeds', 'spray')]) if PINNED else None, dealers=DL.TEXT[lang] if DL.ACTIVE else None,
        tg_kp=q(_('Здравствуйте! Мы юрлицо, хотим получить коммерческое предложение. Компания, объект и площадь: ')),
        tg_hello=q(_('Здравствуйте! Хочу подобрать аромат для бизнеса.')),
        tg_samples=q(_('Здравствуйте! Хочу получить пробники ароматов. Мой бизнес и площадь: ')),
        tg_price=q(_('Здравствуйте! Хочу узнать цену. Мой бизнес и площадь: ')),
        oil=dict(K.OIL, tg=q(_('Здравствуйте! Сколько стоит аромамасло AROMALUX? Аромат и объём (100 г или 200 г): '))),
    )
    cv = V.CASES[lang]
    cases = {k: dict(cv[k], tg_q=q(cv[k]['tg']), play=cv['play'] % cv[k]['secs'], note=cv['note']) for k in ('dom', 'barbershop')}
    common['cases'] = cases

    ind_by = {x['id']: x for x in Bk.INDUSTRIES}
    ind_pages = [dict(id=k, title=ind_by[k]['title'], tag=ind_by[k]['tag'], page=url('ind-' + k)) for k in P.IND_ORDER]

    def ind_url(i):
        return url('ind-' + i) if i in P.IND_ORDER else url('biznes') + '#' + i

    def link_models(text):
        names = sorted(MODEL_IDS, key=len, reverse=True)
        parts = re.split('(' + '|'.join(re.escape(n) for n in names) + ')', text)
        return Markup(''.join('<a href="%s#%s">%s</a>' % (url('diffuzory'), MODEL_IDS[x], x) if x in MODEL_IDS else str(escape(x))
                              for x in parts))

    def crumbs_for(*items):
        return [(_('Главная'), url('home'))] + list(items)

    def crumbs_ld(crumbs):
        return ld({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': C.SITE + (u if prod else '/')} for i, (n, u) in enumerate(crumbs)]})
    common.update(ind_pages=ind_pages, ind_url=ind_url, ind_has_page=lambda i: i in P.IND_ORDER, link_models=link_models,
                  aroma_slug=aroma_slug, model_id=model_id, crumbs_for=crumbs_for, crumbs_ld=crumbs_ld,
                  includes=K.PACKAGE_INCLUDES)

    def case_ld(cs):
        return ld({'@context': 'https://schema.org', '@type': 'VideoObject', 'name': cs['title'], 'description': cs['text'],
                   'thumbnailUrl': C.SITE + '/assets/img/vid/case-%s-%s.webp' % (cs['id'], lang),
                   'contentUrl': C.SITE + '/assets/video/case-%s-%s.mp4' % (cs['id'], lang),
                   'uploadDate': '2026-11-30', 'duration': cs['iso'], 'inLanguage': lang})

    packages = []
    for p0 in K.PACKAGES:
        p = dict(p0, inspect=p0 is K.PACKAGES[-1])
        if p['inspect']:
            p['tg'] = q(_('Здравствуйте! Хочу заказать осмотр объекта для ароматизации (%s). Адрес и площадь: ') % p['area'])
        else:
            p['tg'] = q(_('Здравствуйте! Сколько стоит ароматизация помещения %s (%s)?') % (p['area'], p['for_']))
        packages.append(p)

    models = [dict(m, tg=q((_('Здравствуйте! Сколько стоит диффузор %s? Площадь моего помещения: ') if m['id'] != 'pro-drive' else
                              _('Здравствуйте! Сколько стоит диффузор %s для автомобиля? Сколько машин: ')) % m['name'])) for m in K.MODELS]

    js_keys = ['Площадь: ', '. Для больших объектов сначала осмотр.', 'Через вентиляцию или несколько диффузоров. Сначала осмотрим объект.',
               'Подробнее: ', 'Здравствуйте! Хочу подобрать аромат. Бизнес: ', ', площадь: ', ', настроение: ',
               '. На сайте предложили ', ' и ', 'Диффузор AROMALUX']
    quiz = dict(
        biz=K.QUIZ_BIZ, moods=K.QUIZ_MOODS, areas=K.QUIZ_AREAS, tg=C.CONTACT['tg'], biznes=url('biznes'), img=asset('img/model-MODEL.webp'),
        models=[dict(id=m['id'], name=m['name'], area=m['area'], max=m['max']) for m in K.MODELS if m['max'] is not None],
        t={k: _(k) for k in js_keys}, lower=(lang == 'ru'),
    )
    quiz_json = ld(quiz)

    industries = []
    for s in Bk.INDUSTRIES:
        s = dict(s)
        s.setdefault('world', '')
        s['tg'] = q(_('Здравствуйте! Хочу подобрать аромат. Бизнес: %s. Площадь примерно: ') % s['title'])
        s['page'] = url('ind-' + s['id']) if s['id'] in P.IND_ORDER else None
        industries.append(s)
    b = dict(LEAD=Bk.LEAD, RULES=Bk.RULES, INDUSTRIES=industries, BOUTIQUE_ROWS=Bk.BOUTIQUE_ROWS, MORE=Bk.MORE,
             MISTAKES=Bk.MISTAKES, SOURCES=Bk.SOURCES, PROJECT=dict(Bk.PROJECT, tg_q=q(Bk.PROJECT['tg'])))

    M = P.META[lang]
    home_title, home_desc = M['home']
    biz_title, biz_desc = M['biznes']
    if not prod:
        home_title = ('Черновик сайта AROMALUX' if lang == 'ru' else 'AROMALUX sayt qoralamasi (UZ)')
        biz_title = ('Для бизнеса · черновик AROMALUX' if lang == 'ru' else 'Biznes uchun · AROMALUX qoralamasi (UZ)')

    home = env.get_template('index.html').render(
        **common, fragment=(not prod and lang == 'ru'), title=home_title, current='home', nav=nav_for('home'),
        description=home_desc, canonical=C.SITE + PAGES[(lang, 'home')][0], alts=alts('home'),
        switch_href=url('home', other), jsonld=jsonld_home(K, lang) + [case_ld(cases['dom'])],
        quiz_biz=K.QUIZ_BIZ, quiz_moods=K.QUIZ_MOODS, quiz_areas=K.QUIZ_AREAS, quiz_json=quiz_json, models=models, packages=packages,
        families=K.FAMILIES, home_eyebrow=P.HOME_EYEBROW[lang], studies=K.STUDIES, industries=Bk.INDUSTRIES,
        steps=K.STEPS, objects=K.OBJECTS, faq=K.FAQ, clients=K.CLIENTS, reviews=K.REVIEWS)
    biz = env.get_template('biznes.html').render(
        **common, fragment=False, title=biz_title, current=url('biznes'), nav=nav_for('biznes'),
        description=biz_desc, canonical=C.SITE + PAGES[(lang, 'biznes')][0], alts=alts('biznes'),
        switch_href=url('biznes', other), crumbs=crumbs_for((_('Для бизнеса'), url('biznes'))),
        jsonld=jsonld_biznes(Bk, lang, _('Аромамаркетинг для бизнеса: что работает в мировой практике')) + [case_ld(cases['barbershop'])]
        + [crumbs_ld(crumbs_for((_('Для бизнеса'), url('biznes'))))], b=b, quiz_json='')
    # aroma catalog
    groups = A.catalog(lang)
    for g in groups:
        for a in g['items']:
            a['tg'] = q(_('Здравствуйте! Хочу пробник аромата %s. Мой бизнес и площадь: ') % a['name'])
    cat_title, cat_desc = M['aromaty']
    cat_crumbs = crumbs_for((_('Каталог ароматов'), url('aromaty')))
    cat_ld = [ld({'@context': 'https://schema.org', '@type': 'ItemList', 'name': _('Каталог ароматов'), 'inLanguage': lang,
                  'url': C.SITE + PAGES[(lang, 'aromaty')][0],
                  'itemListElement': [{'@type': 'ListItem', 'position': i + 1,
                                       'item': {'@type': 'Product', 'name': 'AROMALUX ' + a['name'], 'description': a['text'],
                                                'brand': {'@type': 'Brand', 'name': 'AROMALUX'}, 'category': g['name'],
                                                'url': C.SITE + PAGES[(lang, 'aromaty')][0] + '#' + a['slug'],
                                                'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'UZS',
                                                           'lowPrice': int(C.OIL_FROM.replace(' ', ''))}}}
                                      for i, (g, a) in enumerate((g, a) for g in groups for a in g['items'])]}), crumbs_ld(cat_crumbs),
              faq_ld(OILS.TEXT[lang]['faq'], lang, C.SITE + PAGES[(lang, 'aromaty')][0])]
    cat = env.get_template('aromaty.html').render(
        **common, fragment=False, title=cat_title if prod else 'Ароматы · черновик AROMALUX', current=url('aromaty'), nav=nav_for('aromaty'),
        description=cat_desc, canonical=C.SITE + PAGES[(lang, 'aromaty')][0], alts=alts('aromaty'),
        switch_href=url('aromaty', other), jsonld=cat_ld, groups=groups, quiz_json='', crumbs=cat_crumbs, h1=P.AROMATY_H1[lang], p=OILS.TEXT[lang])
    # Samarkand point
    st = dict(S.TEXT[lang]); st['tg_q'] = q(st['tg'])
    st['title'], st['desc'] = M['samarkand']
    if lang == 'uz':
        st['h1'] = 'Samarqandda xonalarni aromatlash'
    sam_crumbs = crumbs_for(('Самарканд' if lang == 'ru' else 'Samarqand', url('samarkand')))
    pt = dict(next(x for x in K.POINTS if x['id'] == 'samarkand'))
    pt['phone_txt'] = '+998 94 661 02 02'
    sam_ld = [ld({'@context': 'https://schema.org', '@type': 'Store', '@id': C.SITE + '/#samarkand', 'name': 'AROMALUX Самарканд',
                  'url': C.SITE + PAGES[(lang, 'samarkand')][0], 'telephone': pt['phone'], 'priceRange': 'от 550 000 сум',
                  'parentOrganization': {'@id': C.SITE + '/#org'}, 'image': C.SITE + '/assets/img/og-aromalux.jpg',
                  'address': {'@type': 'PostalAddress', 'streetAddress': 'ул. Рудаки, 103 (магазин Fosfor, 2-й этаж)',
                              'addressLocality': 'Самарканд', 'addressRegion': 'Самаркандская область', 'addressCountry': 'UZ'},
                  'geo': {'@type': 'GeoCoordinates', 'latitude': pt['lat'], 'longitude': pt['lon']},
                  'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'opens': '09:00', 'closes': '22:00',
                                                 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']}]}),
              ld({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'url': C.SITE + PAGES[(lang, 'samarkand')][0],
                  'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in st['faq']]}),
              crumbs_ld(sam_crumbs)]
    sam = env.get_template('samarkand.html').render(
        **common, fragment=False, title=st['title'] if prod else 'Самарканд · черновик AROMALUX', current=url('samarkand'), nav=nav_for('samarkand'),
        description=st['desc'], canonical=C.SITE + PAGES[(lang, 'samarkand')][0], alts=alts('samarkand'),
        switch_href=url('samarkand', other), jsonld=sam_ld, s=st, p=pt, quiz_json='', crumbs=sam_crumbs)
    out = dict(home=home, biznes=biz, aromaty=cat, samarkand=sam)
    out.update(render_new(env, lang, K, Bk, _, url, common, packages, models, cases, case_ld, alts, nav_for, other))
    if ARTICLES:
        out.update(render_stati(env, lang, _, url, common, alts, nav_for, other))
    return out


def faq_ld(items, lang, page_url):
    return ld({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'url': page_url,
               'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in items]})


def render_new(env, lang, K, Bk, _, url, common, packages, models, cases, case_ld, alts, nav_for, other):
    """Pages added 09.12.2026: /diffuzory/, /arenda/, /dlya-doma-i-avto/ and /biznes/<industry>/."""
    out = {}
    crumbs_for, crumbs_ld = common['crumbs_for'], common['crumbs_ld']
    SEE = P.SEE[lang]

    def see(*ids):
        res = []
        for i in ids:
            t, d = SEE[i]
            res.append((t, url('biznes') + '#proekt' if i == 'proekt' else url(i), d))
        return res

    def page_url(pid):
        return C.SITE + PAGES[(lang, pid)][0]

    def render(tpl, pid, title, desc, crumbs, jsonld, current=None, **kw):
        return env.get_template(tpl).render(
            **common, fragment=False, title=title, description=desc, current=current or url(pid), nav=nav_for(pid),
            canonical=page_url(pid), alts=alts(pid), switch_href=url(pid, other), crumbs=crumbs,
            jsonld=jsonld + [crumbs_ld(crumbs)], quiz_json='', **kw)

    by_name = {m['name']: m for m in models}
    by_id = {m['id']: m for m in models}
    aro = {a['name']: a for g in A.catalog(lang) for a in g['items']}

    # diffusers
    d = dict(P.DIFFUZORY[lang]); d['tg_q'] = q(d['tg'])
    cr = crumbs_for((d['crumb'], url('diffuzory')))
    items = [{'@type': 'ListItem', 'position': i + 1, 'name': 'AROMALUX ' + m['name'], 'url': page_url('diffuzory') + '#' + m['id']}
             for i, m in enumerate(models)]
    jl = [ld({'@context': 'https://schema.org', '@type': 'ItemList', 'name': d['h1'], 'itemListElement': items}),
          faq_ld(d['faq'], lang, page_url('diffuzory'))]
    out['diffuzory'] = render('diffuzory.html', 'diffuzory', d['title'], d['desc'], cr, jl, p=d, models=models, packages=packages,
                              see_also=see('aromaty', 'arenda', 'dom'))
    # rental
    r = dict(P.ARENDA[lang]); r['tg_q'] = q(r['tg'])
    cr = crumbs_for((_('Для бизнеса'), url('biznes')), (r['crumb'], url('arenda')))
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': r['h1'], 'serviceType': r['h1'], 'description': r['lead'],
           'provider': {'@id': C.SITE + '/#org'}, 'areaServed': {'@type': 'Country', 'name': 'Узбекистан' if lang == 'ru' else 'Oʻzbekiston'},
           'url': page_url('arenda')}
    out['arenda'] = render('arenda.html', 'arenda', r['title'], r['desc'], cr, [ld(svc), faq_ld(r['faq'], lang, page_url('arenda'))],
                           p=r, see_also=see('diffuzory', 'biznes', 'proekt'))
    # dealers
    if DL.ACTIVE:
        dl = dict(DL.TEXT[lang]); dl['tg_q'] = q(dl['tg'])
        cr = crumbs_for((dl['crumb'], url('dilery')))
        out['dilery'] = render('dilery.html', 'dilery', dl['title'], dl['desc'], cr, [faq_ld(dl['faq'], lang, page_url('dilery'))],
                               p=dl, see_also=see('aromaty', 'dom', 'biznes'))
    # home and car
    h = dict(P.DOM[lang]); h['tg_q'] = q(h['tg']); h['tg_car_q'] = q(h['tg_car']); h['tg_gift_q'] = q(h['tg_gift'])
    cr = crumbs_for((h['crumb'], url('dom')))
    out['dom'] = render('dom.html', 'dom', h['title'], h['desc'], cr,
                        [faq_ld(h['faq'], lang, page_url('dom')), case_ld(cases['dom'])], p=h,
                        home_models=[by_id[i] for i in h['home_models']], car_models=[by_id[i] for i in h['car_models']],
                        home_aromas=[aro[n] for n in h['home_aromas']], car_aromas=[aro[n] for n in h['car_aromas']],
                        see_also=see('diffuzory', 'aromaty', 'biznes'))
    # error page: no canonical and no hreflang, noindex (the address it is shown at is not a real page)
    out['404'] = env.get_template('404.html').render(
        **common, fragment=False, title=_('Страница не найдена | AROMALUX'), noindex=True,
        description=_('Такой страницы на сайте AROMALUX нет. Посмотрите диффузоры, каталог ароматов или напишите нам в Telegram.'),
        current='', nav=nav_for('404'), canonical='', alts=[], switch_href=url('404', other), jsonld=[],
        quiz_json='', tg_q=q(_('Здравствуйте! Хочу подобрать аромат.')), see_also=see('diffuzory', 'aromaty', 'biznes'))
    # industries
    objs = {k: (k, t, dd) for k, t, dd in K.OBJECTS}
    revs = {r_['post']: r_ for r_ in K.REVIEWS}
    inds = {x['id']: x for x in Bk.INDUSTRIES}
    for slug in P.IND_ORDER:
        p = P.IND[lang][slug]
        s = dict(inds[slug])
        s['tg'] = q(_('Здравствуйте! Хочу подобрать аромат. Бизнес: %s. Площадь примерно: ') % s['title'])
        s['page'] = url('ind-' + slug)
        pid = 'ind-' + slug
        cr = crumbs_for((_('Для бизнеса'), url('biznes')), (s['title'], url(pid)))
        svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': p['h1'], 'serviceType': p['h1'], 'description': p['lead'],
               'provider': {'@id': C.SITE + '/#org'},
               'areaServed': {'@type': 'Country', 'name': 'Узбекистан' if lang == 'ru' else 'Oʻzbekiston'}, 'url': page_url(pid)}
        other_inds = [x for x in common['ind_pages'] if x['id'] != slug]
        out[pid] = render('otrasl.html', pid, p['title'], p['desc'], cr, [ld(svc), faq_ld(p['faq'], lang, page_url(pid))],
                          current=url('biznes'), p=p, s=s, b=dict(BOUTIQUE_ROWS=Bk.BOUTIQUE_ROWS),
                          objects=[objs[o] for o in p['objects']], clients=p['clients'],
                          review=revs.get(p['review']) if p['review'] else None, other_inds=other_inds)
    return out


MONTHS = {'ru': ('января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'),
          'uz': ('yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr')}


def date_h(iso, lang):
    d = datetime.date.fromisoformat(iso)
    m = MONTHS[lang][d.month - 1]
    return '%d %s %d' % (d.day, m, d.year) if lang == 'ru' else '%d-yil %d-%s' % (d.year, d.day, m)


_LINK = re.compile(r'\[([^\]]+)\]\(([a-z0-9-]+)(?:#([a-z0-9-]+))?\)')


def inline(text, url):
    """Article text: escape, **bold**, [text](page_id#anchor) -> site link. Unknown page id fails the build."""
    if re.search(r'\]\((?:https?:|www\.)|https?://', text):
        raise ValueError('Внешняя ссылка в статье (правило 7 в src/stati/README.md): %s' % text[:80])
    s = str(escape(text))
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return _LINK.sub(lambda m: '<a href="%s%s">%s</a>' % (url(m.group(2)), '#' + m.group(3) if m.group(3) else '', m.group(1)), s)


def _icon(paths):
    return ('<svg viewBox="0 0 96 96" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % paths)


ART_ICONS = {   # 'cards' block of an article: the three ways to scent a room
    'diffuser': _icon('<rect x="28" y="42" width="40" height="44" rx="9"/><path d="M42 42v-5h12v5M40 72h16"/><circle cx="48" cy="58" r="4"/>'
                      '<path d="M48 30v-3M41 30l-2-4M55 30l2-4M48 19v.1M36 20v.1M60 20v.1M42 12v.1M54 12v.1M29 13v.1M67 13v.1M48 5v.1M35 5v.1M61 5v.1"/>'),
    'reeds': _icon('<path d="M38 50h20v7l7 8v17a5 5 0 0 1-5 5H36a5 5 0 0 1-5-5V65l7-8zM31 71h34M43 50 28 12M47 50 43 9M51 50l8-40M54 50l16-34"/>'),
    'spray': _icon('<path d="M36 40h26v41a5 5 0 0 1-5 5H41a5 5 0 0 1-5-5zM36 40c0-6 4-9 8-10h10c4 1 8 4 8 10M44 30V20h10v10M36 54h26M36 72h26"/>'
                   '<path d="M36 24h-6M34 17l-7-4M34 31l-7 4M20 24h.1M18 10h.1M18 38h.1"/>'),
}


def article_html(body, url):
    h = []
    for kind, val in body:
        if kind == 'h2':
            h.append('<h2>%s</h2>' % inline(val, url))
        elif kind == 'p':
            h.append('<p>%s</p>' % inline(val, url))
        elif kind == 'tip':
            h.append('<p class="art-tip">%s</p>' % inline(val, url))
        elif kind in ('ul', 'ol'):
            h.append('<%s>%s</%s>' % (kind, ''.join('<li>%s</li>' % inline(x, url) for x in val), kind))
        elif kind == 'table':
            head = ''.join('<th>%s</th>' % escape(c) for c in val['cols'])
            rows = ''.join('<tr><th scope="row">%s</th>%s</tr>' % (
                inline(r[0], url), ''.join('<td data-label="%s">%s</td>' % (escape(val['cols'][i + 1]), inline(x, url))
                                           for i, x in enumerate(r[1:]))) for r in val['rows'])
            h.append('<div class="tbl-wrap"><table class="tbl%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (' ' + val['cls'] if val.get('cls') else '', head, rows))
        elif kind == 'steps':
            h.append('<ol class="art-steps">%s</ol>' % ''.join('<li><b>%s</b>%s</li>' % (inline(t, url), inline(d, url)) for t, d in val))
        elif kind == 'cards':
            h.append('<div class="art-trio">%s</div>' % ''.join('<div class="art-way%s">%s<b>%s</b><p>%s</p></div>' % (
                ' on' if i == 0 else '', ART_ICONS[ic], inline(t, url), inline(d, url)) for i, (ic, t, d) in enumerate(val)))
        else:
            raise ValueError('Неизвестный блок статьи: %s' % kind)
    return Markup('\n'.join(h))


def words(a):
    txt = ' '.join([a['lead']] + a['short'] + [x if isinstance(x, str) else ' '.join(
        [y if isinstance(y, str) else ' '.join(y) for y in x] if isinstance(x, list) else [' '.join(r) for r in x['rows']]) for _k, x in a['body']] + [q_ + ' ' + a_ for q_, a_ in a['faq']])
    return len(re.findall(r'\w+', txt))


def render_stati(env, lang, _, url, common, alts, nav_for, other):
    """Articles: hub /stati/ (/uz/stati/) and one page per article. Content: src/stati/*.py, plan: src/stati/README.md."""
    out = {}
    SEE = P.SEE[lang]
    hub = P.STATI_HUB[lang]
    author = stati.AUTHOR[lang]

    def page_url(pid):
        return C.SITE + PAGES[(lang, pid)][0]

    def see(ids):
        return [(SEE[i][0], url(i), SEE[i][1]) for i in ids]

    def render(tpl, pid, title, desc, crumbs, jsonld, **kw):
        return env.get_template(tpl).render(
            **common, fragment=False, title=title, description=desc, current=url('stati'), nav=nav_for(pid),
            canonical=page_url(pid), alts=alts(pid), switch_href=url(pid, other), crumbs=crumbs,
            jsonld=jsonld + [common['crumbs_ld'](crumbs)], quiz_json='', **kw)

    items = []
    for art in ARTICLES:
        a = dict(art[lang])
        pid = 'st-' + art['slug']
        n = words(a)
        a.update(date=art['date'], date_h=date_h(art['date'], lang), html=article_html(a['body'], url), tg_q=q(a['tg']),
                 read_h=(_('%d мин чтения') % max(1, round(n / 170))), author=author['name'],
                 eyebrow=_('Статьи AROMALUX'))
        items.append(dict(url=url(pid), h1=a['h1'], lead=a['lead'], date=art['date'], date_h=a['date_h'], read_h=a['read_h'], pin=art.get('pin')))
        crumbs = common['crumbs_for']((hub['crumb'], url('stati')), (a['crumb'], url(pid)))
        others = [x for x in ARTICLES if x is not art][:2]
        see_also = see(art['see']) + [(x[lang]['h1'], url('st-' + x['slug']), x[lang]['lead'][:110].rsplit(' ', 1)[0] + '…')
                                      for x in others]
        post = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['h1'], 'description': a['desc'],
                'inLanguage': lang, 'datePublished': art['date'], 'dateModified': art['updated'],
                'author': {'@type': 'Organization', 'name': author['name'], 'url': C.SITE},
                'publisher': {'@id': C.SITE + '/#org'}, 'mainEntityOfPage': page_url(pid),
                'image': C.SITE + '/assets/img/' + art.get('image', 'og-aromalux.jpg'),
                'keywords': ', '.join(art.get('keywords', {}).get(lang, [])), 'wordCount': n}
        out[pid] = render('statya.html', pid, a['title'], a['desc'], crumbs, [ld(post), faq_ld(a['faq'], lang, page_url(pid))],
                          a=a, see_also=see_also, og_type='article')
    crumbs = common['crumbs_for']((hub['crumb'], url('stati')))
    blog = {'@context': 'https://schema.org', '@type': 'Blog', 'name': hub['h1'], 'url': page_url('stati'), 'inLanguage': lang,
            'publisher': {'@id': C.SITE + '/#org'},
            'blogPost': [{'@type': 'BlogPosting', 'headline': it['h1'], 'url': C.SITE + PAGES[(lang, 'st-' + art['slug'])][0],
                          'datePublished': art['date']} for it, art in zip(items, ARTICLES)]}
    out['stati'] = render('stati.html', 'stati', hub['title'], hub['desc'], crumbs, [ld(blog)], hub=hub, items=items,
                          see_also=see(['diffuzory', 'aromaty', 'biznes']))
    return out


def build(mode, out):
    prod = mode == 'prod'
    env = Environment(loader=FileSystemLoader(os.path.join(HERE, 'templates')), autoescape=select_autoescape(['html']))
    css = open(os.path.join(HERE, 'static', 'site.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'static', 'site.js'), encoding='utf-8').read()
    fonts_css = open(os.path.join(HERE, 'static', 'fonts', 'fonts.css'), encoding='utf-8').read() if prod else ''
    fonts_css = re.sub(r'/\*.*?\*/', '', fonts_css, flags=re.S)
    css_min = re.sub(r'\s*\n\s*', ' ', re.sub(r'/\*.*?\*/', '', css, flags=re.S)) if prod else css

    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)

    img_src = os.path.join(HERE, 'static', 'img')
    for lang in ('ru', 'uz'):
        pages = render_lang(env, lang, prod, css_min, js, re.sub(r'\s*\n\s*', ' ', fonts_css))
        for page, html in pages.items():
            if lang == 'uz' and UZ_NEW_LATIN:
                html = latin.page(html)
                left = latin.leftovers(html)
                if left:
                    print('UZ %s: old letters left: %s' % (page, ', '.join(left)))
            if prod:
                check_meta(lang, page, html)
            path, fname = PAGES[(lang, page)]
            if prod:
                d = os.path.join(out, path.strip('/'))
                os.makedirs(d, exist_ok=True)
                open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
            else:
                open(os.path.join(out, fname), 'w', encoding='utf-8').write(html)
    shutil.copytree(img_src, os.path.join(out, 'assets', 'img'))
    shutil.copytree(os.path.join(HERE, 'static', 'video'), os.path.join(out, 'assets', 'video'))
    if prod:
        shutil.copytree(os.path.join(HERE, 'static', 'fonts'), os.path.join(out, 'assets', 'fonts'))
        shutil.copy(os.path.join(HERE, 'static', 'site.css'), os.path.join(out, 'assets', 'site.css'))
        shutil.copy(os.path.join(HERE, 'static', 'site.js'), os.path.join(out, 'assets', 'site.js'))
        shutil.copy(os.path.join(img_src, 'favicon-192.png'), os.path.join(out, 'favicon.png'))
        today = datetime.date.today().isoformat()
        open(os.path.join(out, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % C.SITE)
        urls = ''
        for page in PAGE_IDS:
            links = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>\n' % (hl, C.SITE, PAGES[(lg, page)][0])
                            for hl, lg in (('ru', 'ru'), ('uz', 'uz'), ('x-default', 'ru')))
            for lg in ('ru', 'uz'):
                urls += '  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n%s  </url>\n' % (C.SITE, PAGES[(lg, page)][0], LASTMOD.get(page, today), links)
        open(os.path.join(out, 'sitemap.xml'), 'w').write(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
        open(os.path.join(out, 'llms.txt'), 'w', encoding='utf-8').write(llms())
        open(os.path.join(out, C.INDEXNOW_KEY + '.txt'), 'w', encoding='utf-8').write(C.INDEXNOW_KEY)
        open(os.path.join(out, '.htaccess'), 'w').write(
            'DirectoryIndex index.html\nErrorDocument 404 /404/index.html\nAddDefaultCharset utf-8\nAddType image/webp .webp\nAddType font/woff2 .woff2\n'
            '<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType image/webp "access plus 1 month"\n'
            'ExpiresByType font/woff2 "access plus 1 year"\nExpiresByType text/css "access plus 1 week"\n'
            'ExpiresByType application/javascript "access plus 1 week"\n</IfModule>\n'
            # Мусорные адреса от старого сайта (/?shop/products/123, /?ctg/…, /?p=41): отвечаем 410, чтобы поисковики их забыли
            'RewriteEngine On\nRewriteCond %{QUERY_STRING} ^(shop(/|_id)|ctg/|f/|p=[0-9]+$)\nRewriteRule ^$ - [G,L]\n'
            'RewriteCond %{HTTP:X-Forwarded-Proto} =http\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\n'
            'RewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]\nRewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]\n')
        # Uzbek error page for addresses under /uz/ (only ErrorDocument here, so the root rewrite rules still apply)
        open(os.path.join(out, 'uz', '.htaccess'), 'w').write('ErrorDocument 404 /uz/404/index.html\n')
    return out


def check_meta(lang, page, html):
    import html as H
    t = H.unescape(re.search(r'<title>(.*?)</title>', html, re.S).group(1))
    d = H.unescape(re.search(r'<meta name="description" content="([^"]*)"', html).group(1))
    h1 = re.findall(r'<h1[^>]*>', html)
    warn = []
    if len(t) > 60:
        warn.append('title %d' % len(t))
    if len(d) > 160:
        warn.append('description %d' % len(d))
    if len(h1) != 1:
        warn.append('h1 x%d' % len(h1))
    if warn:
        print('META %s %s: %s' % (lang, page, ', '.join(warn)))


def llms():
    lines = ['# AROMALUX', '',
             '> Ароматизация помещений для бизнеса в Узбекистане (Ташкент и Самарканд) с %d года. Диффузоры и масла AROMALUX, '
             'подбор аромата, доставка и установка. Платите один раз: диффузор ваш, без абонентской платы. Диффузоры от %s сум.' % (C.FOUNDED, C.PRICE_FROM),
             '', '## Страницы', '',
             '- [Главная](%s/): диффузоры, цены, ароматы, вопросы, контакты' % C.SITE,
             '- [Для бизнеса](%s/biznes/): ароматы для отелей, кафе, салонов, офисов, клиник, магазинов, бутиков, фитнеса и вузов с исследованиями' % C.SITE,
             '- [Каталог ароматов](%s/aromaty/): 19 ароматов AROMALUX с нотами, по семействам' % C.SITE,
             '- [Аромадиффузоры](%s/diffuzory/): 7 моделей на 30–1000 м² и для авто, сравнение, цены «от», вопросы' % C.SITE,
             '- [Аренда диффузоров](%s/arenda/): покупка или аренда для бизнеса и сетей, расчёт на год вперёд' % C.SITE,
             '- [Для дома и авто](%s/dlya-doma-i-avto/): Smart Slim, Smart 100, Pro 200, Pro Drive, ароматы для дома, подарки' % C.SITE,
             ] + ['- [%s](%s/biznes/%s/): зоны, ароматы, диффузоры и вопросы' % (P.IND['ru'][k]['h1'], C.SITE, k) for k in P.IND_ORDER] + [
             '- [Самарканд](%s/samarkand/): точка AROMALUX в Самарканде, адрес, часы, вопросы' % C.SITE,
             ] + (['- [Дилерам](%s/dileram/): приглашаем к сотрудничеству дилеров из Хорезма и Каракалпакстана, заявка и собеседование' % C.SITE] if DL.ACTIVE else []) + [
             '- Oʻzbekcha: [bosh sahifa](%s/uz/), [biznes uchun](%s/uz/biznes/), [diffuzorlar](%s/uz/diffuzory/), [ijara](%s/uz/arenda/)' % ((C.SITE,) * 4),
             '', '## Диффузоры', '']
    lines += ['- %s: %s. %s' % (m['name'], m['area'], '; '.join(m['facts'])) for m in C.MODELS]
    if ARTICLES:
        lines += ['', '## Статьи', '', '- [Все статьи](%s/stati/)' % C.SITE]
        lines += ['- [%s](%s/stati/%s/): %s' % (a['ru']['h1'], C.SITE, a['slug'], a['ru']['desc']) for a in ARTICLES]
    lines += ['', '## Клиенты', '', ', '.join(k['name'] for k in C.CLIENTS)]
    lines += ['', '## Контакты', '']
    lines += ['- %s: %s, %s. %s' % (p['city'], p['addr'], p['note'], p['hours']) for p in C.POINTS]
    lines += ['- Телефоны: %s, %s' % (C.CONTACT['phone1'], C.CONTACT['phone2']),
              '- Telegram: https://t.me/%s' % C.CONTACT['tg'], '- Instagram: https://instagram.com/%s' % C.CONTACT['ig'],
              '- Email: %s' % C.CONTACT['email'], '', '## Частые вопросы', '']
    lines += ['- %s %s' % (a, b) for a, b in C.FAQ]
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'prod'
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..', 'dist' if mode == 'prod' else 'preview')
    print(build(mode, os.path.abspath(out)))
