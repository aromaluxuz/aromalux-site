# Prepares site images from project files. Run: python3 -I prepare_images.py
import os
from PIL import Image, ImageFilter, ImageOps
P = '/mnt/project-files'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', 'img')
os.makedirs(OUT, exist_ok=True)

def save(im, name, q=80):
    path = os.path.join(OUT, name)
    if name.endswith('.webp'):
        im.save(path, 'WEBP', quality=q, method=6)
    else:
        im.save(path, optimize=True)
    print(name, im.size, os.path.getsize(path) // 1024, 'KB')

def fit_h(im, h):
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)

# 1. Wordmark AROMALUX + «АРОМА МАРКЕТИНГ», keyed to transparency (for dark backgrounds)
logo = Image.open(f'{P}/catalog/brand/logo-aromalux-original-oboy.jpg').convert('RGB')
wm = logo.crop((285, 330, 1000, 452))
g = wm.convert('L')
alpha = g.point(lambda v: 0 if v < 52 else 255 if v > 118 else int((v - 52) * 255 / 66))
# drop golden ripple highlights (saturated), keep the neutral silver letters
px = wm.load(); al = alpha.load()
for y in range(wm.height):
    for x in range(wm.width):
        r, gg, b = px[x, y]
        if r - b > 38: al[x, y] = 0
wm_rgba = wm.copy(); wm_rgba.putalpha(alpha)
save(wm_rgba.resize((round(wm_rgba.width * 0.84), round(wm_rgba.height * 0.84)), Image.LANCZOS), 'logo-wordmark.png')

# 2. Drop with ripples (hero / footer emblem), soft edges come from CSS mask
drop = logo.crop((300, 60, 1000, 340))
save(drop, 'logo-drop.webp', 82)
# full lockup for og-image
og = Image.new('RGB', (1200, 630), (16, 12, 9))
lk = logo.resize((1200, round(543 * 1200 / 1280)), Image.LANCZOS)
og.paste(lk, (0, (630 - lk.height) // 2))
save(og, 'og-aromalux.jpg')
# favicon: the drop only
fav = logo.crop((560, 70, 740, 250)).resize((192, 192), Image.LANCZOS)
save(fav, 'favicon-192.png')

# 3. Hero photo: Pro 200 in a niche with a gold edge (no client names in frame)
h = Image.open(f'{P}/online/foto-dlya-kartochek/16-klient-diffuzor-v-nishe.jpg').convert('RGB')
h = h.crop((0, 150, 720, 1050))
save(fit_h(h, 900), 'hero-nisha.webp', 80)

# 4. Models
models = {
    'smart-100': f'{P}/kp/nuu-src/build/img/smart-100.png',
    'pro-200': f'{P}/kp/nuu-src/build/img/pro-200.png',
    'pro-300': f'{P}/kp/nuu-src/build/img/pro-300.png',
    'smart-500': f'{P}/kp/nuu-src/build/img/smart-500.jpg',
    'pro-hotel': f'{P}/kp/nuu-src/build/img/pro-hotel.jpg',
    'pro-drive': f'{P}/online/foto-dlya-kartochek/09-pro-drive-avto.jpg',
}
for name, src in models.items():
    im = Image.open(src)
    if im.mode == 'RGBA':
        bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    # trim white margins, then pad to a 4:5 stage
    inv = ImageOps.invert(im.convert('L')).point(lambda v: 255 if v > 12 else 0)
    box = inv.getbbox()
    if box: im = im.crop(box)
    W, H = 400, 500
    scale = min((W * 0.78) / im.width, (H * 0.80) / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    stage = Image.new('RGB', (W, H), (255, 255, 255))
    stage.paste(im, ((W - im.width) // 2, H - im.height - 34))
    save(stage, f'model-{name}.webp', 84)

# 5. Installations (3:4)
gal = {
    'obj-tehnika': ('11-ustanovka-magazin-1.jpg', 0.42),
    'obj-zal': ('10-ustanovka-zal.jpg', 0.0),
    'obj-restoran': ('15-klient-restoran-zal.jpg', 0.55),
    'obj-detskij': ('17-klient-detskij-magazin-zal.jpg', 0.32),
}
for name, (f, top) in gal.items():
    im = Image.open(f'{P}/online/foto-dlya-kartochek/{f}').convert('RGB')
    w = im.width; h3 = round(w * 4 / 3)
    y = round((im.height - h3) * top)
    im = im.crop((0, y, w, y + h3))
    if im.width > 600: im = im.resize((600, 800), Image.LANCZOS)
    if name == 'obj-detskij':  # store sign blurred until the client agrees to be named
        box = (int(im.width * 0.24), int(im.height * 0.17), int(im.width * 0.44), int(im.height * 0.33))
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(9)), box[:2])
    save(im, f'{name}.webp', 78)
