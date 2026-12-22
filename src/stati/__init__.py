"""Статьи сайта (раздел /stati/ и /uz/maqolalar/).

Каждая статья лежит в своём файле src/stati/<slug_с_подчёркиваниями>.py и содержит словарь ARTICLE.
Файлы, имя которых начинается с подчёркивания, не публикуются (черновики).
Настройки, правила и план тем: src/stati/README.md.
"""
import importlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REQUIRED = ('slug', 'date', 'ru', 'uz')
LANG_KEYS = ('title', 'desc', 'h1', 'lead', 'short', 'body', 'faq')


def load():
    """All published articles, newest first (pinned on top)."""
    out = []
    for fn in sorted(os.listdir(HERE)):
        if not fn.endswith('.py') or fn.startswith('_'):
            continue
        mod = importlib.import_module('stati.' + fn[:-3])
        a = mod.ARTICLE
        for k in REQUIRED:
            if k not in a:
                raise ValueError('%s: нет поля %s' % (fn, k))
        for lg in ('ru', 'uz'):
            for k in LANG_KEYS:
                if k not in a[lg]:
                    raise ValueError('%s: нет поля %s.%s' % (fn, lg, k))
        a.setdefault('updated', a['date'])
        a.setdefault('see', ['diffuzory', 'aromaty', 'biznes'])
        out.append(a)
    slugs = [a['slug'] for a in out]
    if len(slugs) != len(set(slugs)):
        raise ValueError('Повторяется slug статьи')
    return sorted(out, key=lambda a: (bool(a.get('pin')), a['date']), reverse=True)   # pinned article first


# Подпись под статьями. Когда владелец решит подписывать статьи своим именем и должностью, поменять здесь.
AUTHOR = {
    'ru': {'name': 'Команда AROMALUX'},
    'uz': {'name': 'AROMALUX jamoasi'},
}
