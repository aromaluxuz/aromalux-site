"""Make the diffuser and oil gallery images: static/img/gal/<model>-<n>.webp (720 px, cards) and <model>-<n>-l.webp (up to 1280 px, zoom).

Sources: static/gallery-src/<name>.jpg (owner's photos, D:\\фото диффузоры\\фото дифф) and, for 'main', static/img/model-<id>.webp.
Every image becomes a square: product photos are padded with their own background colour, the room photo is cropped.
Run after changing MODELS[...]['gallery'] in content_ru.py:  python3 tools/make_gallery.py
"""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import content_ru as C

SRC = os.path.join(HERE, 'static', 'gallery-src')
OUT = os.path.join(HERE, 'static', 'img', 'gal')

# Pro Hotel photos exist only inside the flyers: cut the product and the room shot out of them (x0, y0, x1, y1).
CROPS = {
    'pro-hotel-black': ('pro-hotel-flyer-black.jpg', (62, 212, 352, 690), 'pad'),
    'pro-hotel-room': ('pro-hotel-flyer-grey.jpg', (440, 12, 960, 372), 'cover'),
}


def bg_colour(im):
    w, h = im.size
    px = [im.getpixel(p) for p in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2), (w // 2, h - 3))]
    return tuple(sorted(c[i] for c in px)[len(px) // 2] for i in range(3))


def square(im, mode):
    w, h = im.size
    if mode == 'cover':
        s = min(w, h)
        return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
    s = max(w, h)
    pad = round(s * 0.04)
    out = Image.new('RGB', (s + 2 * pad, s + 2 * pad), bg_colour(im))
    out.paste(im, ((s - w) // 2 + pad, (s - h) // 2 + pad))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))
    n_files = 0
    for m in C.MODELS + [C.OIL]:
        for i, (key, _cap) in enumerate(m.get('gallery', []), 1):
            mode = 'pad'
            if key == 'main':
                im = Image.open(os.path.join(HERE, 'static', 'img', 'model-%s.webp' % m['id']))
            elif key in CROPS:
                fn, box, mode = CROPS[key]
                im = Image.open(os.path.join(SRC, fn)).crop(box)
            else:
                im = Image.open(os.path.join(SRC, key + '.jpg'))
            sq = square(im.convert('RGB'), mode)
            for suffix, size in (('', 720), ('-l', 1280)):
                x = sq if sq.size[0] <= size else sq.resize((size, size), Image.LANCZOS)
                x.save(os.path.join(OUT, '%s-%d%s.webp' % (m['id'], i, suffix)), 'WEBP', quality=80, method=6)
                n_files += 1
    print('gallery files:', n_files)


if __name__ == '__main__':
    main()
