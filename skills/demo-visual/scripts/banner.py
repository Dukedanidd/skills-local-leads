#!/usr/bin/env python3
"""Recorta una franja horizontal de una foto para usarla como banner.

Uso: python3 banner.py <foto> <salida.jpg> [--y 0.4] [--x0 0] [--x1 1] [--ratio 2.6]
  --y      dónde empieza la franja, como fracción de la altura (0 = arriba)
  --x0/x1  recorte horizontal como fracción del ancho (para quedarte con una parte de un collage)
  --ratio  ancho/alto de la franja (2.6 se ve bien detrás de una fila de sellos)
Revisa el resultado y ajusta --y hasta que el motivo (producto, local, manos…) quede centrado.
"""
import argparse

from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--y", type=float, default=0.35)
ap.add_argument("--x0", type=float, default=0.0)
ap.add_argument("--x1", type=float, default=1.0)
ap.add_argument("--ratio", type=float, default=2.6)
a = ap.parse_args()
im = Image.open(a.src).convert("RGB")
w, h = im.size
x0, x1 = int(w * a.x0), int(w * a.x1)
bh = int((x1 - x0) / a.ratio)
y0 = max(0, min(int(h * a.y), h - bh))
im.crop((x0, y0, x1, y0 + bh)).save(a.out, quality=92)
print(f"{a.out}: {x1 - x0}x{bh}" + ("  (ojo: menos de 600 px de ancho, se verá suave)" if x1 - x0 < 600 else ""))
