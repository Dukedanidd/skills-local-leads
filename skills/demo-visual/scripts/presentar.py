#!/usr/bin/env python3
"""Convierte capturas de la demo en imágenes listas para mandar por WhatsApp/DM:
una presentación con todas lado a lado sobre un fondo con los colores de la marca, y cada una por separado.

Uso:
  python3 presentar.py --out <carpeta> --slug <negocio> \
     --img captura1.png "Apple Wallet" --img captura2.png "Google Wallet" \
     --etiqueta "MOGU CAFÉ  ·  TARJETA DE LEALTAD" \
     --titulo "Tu tarjeta de sellos, en el celular de tus clientes" \
     --pie "Café gratis al juntar 8 sellos  ·  powered by Vuelti" \
     --fondo "#0e0d0c" --brillo "#7a5536" --acento "#d9b48a"

Salidas: <slug>-presentacion.png (2400x1800) y <slug>-<etiqueta-de-imagen>-fondo.png por cada captura.
--fondo: color base oscuro de la marca · --brillo: color del halo central · --acento: color de la etiqueta superior.
Si la captura trae transparencia, se usa tal cual; si trae un marco alrededor (como el preview de un builder), se detecta y recorta el elemento.
"""
import argparse
import os
import re
import unicodedata

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
ap.add_argument("--slug", required=True)
ap.add_argument("--img", nargs=2, action="append", metavar=("PNG", "ETIQUETA"), required=True)
ap.add_argument("--etiqueta", default="")
ap.add_argument("--titulo", default="")
ap.add_argument("--pie", default="")
ap.add_argument("--fondo", default="#111111")
ap.add_argument("--brillo", default="#555555")
ap.add_argument("--acento", default="#dddddd")
ap.add_argument("--sin-recorte", action="store_true", help="usa las capturas tal cual, sin detectar el elemento")
a = ap.parse_args()

CREAM = "#f6f2ec"
FONTS = ["/System/Library/Fonts/Avenir Next.ttc", "/System/Library/Fonts/Helvetica.ttc",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/segoeui.ttf"]


def font(size, bold=False):
    for f in FONTS:
        if os.path.exists(f):
            try:
                if f.endswith("Avenir Next.ttc"):
                    return ImageFont.truetype(f, size, index=0 if bold else 5)
                return ImageFont.truetype(f, size)
            except OSError:
                continue
    return ImageFont.load_default()


def slugify(s):
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def element(path):
    """Recorta al elemento (lo que difiere claramente del color del marco) y redondea esquinas."""
    src = Image.open(path).convert("RGBA")
    if a.sin_recorte:
        return src
    # captura con transparencia (el adaptador ya quitó el marco): basta recortar a lo visible
    if src.getchannel("A").getextrema()[0] < 250:
        return src.crop(src.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    im = src.convert("RGB")
    W0, H0 = im.size
    ref = im.getpixel((2, H0 // 2))
    diff = lambda p: sum(abs(x - y) for x, y in zip(p, ref))
    px = im.load()
    pts = [(x, y) for y in range(0, H0, 3) for x in range(0, W0, 3) if diff(px[x, y]) > 140]
    if not pts:
        return im.convert("RGBA")
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    c = im.crop((min(xs) + 3, min(ys) + 3, max(xs) - 3, max(ys) - 3)).convert("RGBA")
    row = [diff(c.getpixel((x, 0))[:3]) for x in range(c.width // 3)]
    r = next((x for x, v in enumerate(row) if v > 140), 40) + 8
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, c.width - 1, c.height - 1), radius=max(r, int(c.width * 0.045)), fill=255)
    # en las esquinas manda el pixel real: se rellena desde la punta lo que parece marco (y solo lo conectado al exterior)
    s = int(c.width * 0.1)
    cp, mp = c.load(), m.load()
    for bx, by, cx, cy in ((0, 0, 0, 0), (c.width - s, 0, s - 1, 0), (0, c.height - s, 0, s - 1), (c.width - s, c.height - s, s - 1, s - 1)):
        fl = Image.new("L", (s, s), 0)
        fp = fl.load()
        for yy in range(s):
            for xx in range(s):
                if diff(cp[bx + xx, by + yy][:3]) < 170:
                    fp[xx, yy] = 255
        if fp[cx, cy] == 255:
            ImageDraw.floodfill(fl, (cx, cy), 128)
        for yy in range(s):
            for xx in range(s):
                if fp[xx, yy] == 128:
                    mp[bx + xx, by + yy] = 0
    c.putalpha(m.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1)))
    return c


def backdrop(w, h, strength=95):
    b = Image.new("RGB", (w, h), a.fondo)
    g = Image.new("L", (w, h), 0)
    ImageDraw.Draw(g).ellipse((w * 0.12, h * 0.25, w * 0.88, h * 1.25), fill=strength)
    return Image.composite(Image.new("RGB", (w, h), a.brillo), b, g.filter(ImageFilter.GaussianBlur(min(w, h) / 6)))


def shadow(b, box):
    s = Image.new("L", b.size, 0)
    ImageDraw.Draw(s).rounded_rectangle(box, radius=60, fill=190)
    return Image.composite(Image.new("RGB", b.size, "#000"), b, s.filter(ImageFilter.GaussianBlur(45)))


items = [(element(p), lab) for p, lab in a.img]
H = 1100
items = [(im.resize((int(im.width * H / im.height), H), Image.LANCZOS), lab) for im, lab in items]
gap = 140
W = max(2400, sum(im.width for im, _ in items) + gap * (len(items) + 1))
Ht = 1800
bg = backdrop(W, Ht)
dr = ImageDraw.Draw(bg)


def center(t, y, f, fill):
    if t:
        dr.text(((W - dr.textlength(t, font=f)) / 2, y), t, font=f, fill=fill)


center(a.etiqueta, 120, font(34, True), a.acento)
center(a.titulo, 180, font(70, True), CREAM)
x = (W - (sum(im.width for im, _ in items) + gap * (len(items) - 1))) // 2
y = 400 if a.titulo else 300
pos = []
for im, lab in items:
    bg = shadow(bg, (x + 10, y + 40, x + im.width - 10, y + im.height + 30))
    bg.paste(im, (x, y), im)
    pos.append((x, im, lab))
    x += im.width + gap
dr = ImageDraw.Draw(bg)
for x, im, lab in pos:
    f = font(40, True)
    dr.text((x + (im.width - dr.textlength(lab, font=f)) / 2, y + im.height + 70), lab, font=f, fill=CREAM)
center(a.pie, Ht - 110, font(32), "#b8ada0")
os.makedirs(a.out, exist_ok=True)
out = os.path.join(a.out, f"{a.slug}-presentacion.png")
bg.save(out, optimize=True)
print(out)
for im, lab in items:
    w2, h2 = im.width + 240, im.height + 240
    b = shadow(backdrop(w2, h2, 85), (130, 160, w2 - 130, h2 - 90))
    b.paste(im, (120, 120), im)
    p = os.path.join(a.out, f"{a.slug}-{slugify(lab)}-fondo.png")
    b.save(p, optimize=True)
    print(p)
