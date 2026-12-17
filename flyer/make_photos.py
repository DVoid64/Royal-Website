"""Erzeugt die Wisch-Bilder: verschmutzte Scheibe mit einer sauber gezogenen Bahn."""
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
import random
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def bezier(p, n=500):
    (sx, sy), (cx, cy), (ex, ey) = p
    for i in range(n):
        t = i / (n - 1)
        yield ((1-t)**2*sx + 2*(1-t)*t*cx + t*t*ex, (1-t)**2*sy + 2*(1-t)*t*cy + t*t*ey)

def make(src, out, path, W=1240, H=1465, rad=.19, film=.36, seed=3):
    random.seed(seed)
    im = Image.open(ROOT / src).convert('RGB'); r = W / H; w, h = im.size
    if w / h > r:
        nw = int(h * r); im = im.crop(((w - nw)//2, 0, (w - nw)//2 + nw, h))
    clean = im.resize((W, H), Image.LANCZOS)
    clean = ImageEnhance.Contrast(clean).enhance(1.1); clean = ImageEnhance.Color(clean).enhance(1.15)
    clean = ImageEnhance.Sharpness(clean).enhance(1.4)
    d = ImageEnhance.Color(clean).enhance(.22); d = ImageEnhance.Contrast(d).enhance(.58)
    d = d.filter(ImageFilter.GaussianBlur(3.2))
    d = Image.blend(d, Image.new('RGB', (W, H), (122, 106, 80)), film)
    sm = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(sm)
    for _ in range(460):
        x, y = random.randint(-60, W), random.randint(-60, H); rr = random.randint(5, 55)
        dr.ellipse((x, y, x + rr*random.uniform(.5, 2), y + rr), fill=random.randint(30, 105))
    for _ in range(80):
        x, y = random.randint(0, W), random.randint(0, H); rr = random.randint(60, 320)
        a = random.randint(0, 360)
        dr.arc((x-rr, y-rr, x+rr, y+rr), a, a + random.randint(60, 140), fill=random.randint(40, 90), width=random.randint(4, 14))
    sm = sm.filter(ImageFilter.GaussianBlur(5))
    d = Image.composite(Image.new('RGB', (W, H), (178, 162, 130)), d, sm)

    pts = [(x*W, y*H) for x, y in path]; R = rad * H
    m = Image.new('L', (W, H), 0); md = ImageDraw.Draw(m)
    curve = list(bezier(pts))
    for x, y in curve:
        md.ellipse((x-R, y-R, x+R, y+R), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.3))
    o = Image.composite(clean, d, m)
    edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.1))
    o = Image.composite(Image.new('RGB', (W, H), (236, 238, 244)), o, edge.point(lambda v: min(150, int(v * 1.1))))
    o.save(ROOT / out, quality=93)

make('assets/img/photos/privathaushalte.webp', 'flyer/img/wisch-privat.jpg', [(-0.15, 0.74), (0.45, 0.36), (0.80, 0.46)])
make('assets/img/photos/fensterreinigung.webp', 'flyer/img/wisch-gewerbe.jpg', [(-0.15, 0.76), (0.40, 0.34), (0.84, 0.47)], rad=.21, film=.42, seed=5)

# Nur verschmutzt, ohne saubere Bahn: das "Kundenfoto" im Chat auf der Vorderseite
make('assets/img/photos/fensterreinigung.webp', 'flyer/img/foto-fenster-dreckig.jpg', [(-9, -9), (-9, -9), (-9, -9)], W=1200, H=900, film=.45, seed=11)
make('assets/img/photos/branche-bueros.webp', 'flyer/img/foto-gastraum-dreckig.jpg', [(-9, -9), (-9, -9), (-9, -9)], W=1200, H=900, film=.42, seed=12)
