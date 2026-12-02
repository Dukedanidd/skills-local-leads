#!/usr/bin/env python3
"""Hoja de contacto numerada de las imágenes de una carpeta (para elegir logo y banner de un vistazo).

Uso: python3 hoja.py <carpeta>   → <carpeta>/_hoja.jpg
"""
import os
import sys

from PIL import Image, ImageDraw

d = sys.argv[1]
fs = sorted(f for f in os.listdir(d) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and not f.startswith("_"))
T, cols = 240, 5
rows = max(1, (len(fs) + cols - 1) // cols)
sheet = Image.new("RGB", (cols * T, rows * T), "#222")
dr = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    try:
        im = Image.open(os.path.join(d, f)).convert("RGB")
    except Exception:
        continue
    w, h = im.size
    im.thumbnail((T - 4, T - 4))
    x, y = (i % cols) * T + 2, (i // cols) * T + 2
    sheet.paste(im, (x, y))
    dr.rectangle((x, y, x + 118, y + 18), fill="#000")
    dr.text((x + 4, y + 3), f"{f[:2]}  {w}x{h}", fill="#ff0")
out = os.path.join(d, "_hoja.jpg")


def palette(path, n=5):
    """Colores dominantes (sin casi-blancos ni transparentes), para sacar la marca del logo."""
    im = Image.open(path).convert("RGBA")
    im.thumbnail((120, 120))
    px = [p[:3] for p in im.getdata() if p[3] > 200 and not all(c > 235 for c in p[:3])]
    if not px:
        return []
    q = Image.new("RGB", (len(px), 1)); q.putdata(px)
    q = q.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal, counts = q.getpalette(), sorted(q.getcolors(), reverse=True)
    return ["#%02x%02x%02x" % tuple(pal[i * 3:i * 3 + 3]) for _, i in counts]


for f in fs:
    if "logo" in f or "og" in f:
        try:
            print(f"paleta {f}: {' '.join(palette(os.path.join(d, f)))}")
        except Exception:
            pass
sheet.save(out, quality=85)
print(out)
