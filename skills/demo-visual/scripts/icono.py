#!/usr/bin/env python3
"""Dibuja un ícono simple (PNG 512x512, fondo transparente) para sellos o insignias cuando el producto
no trae uno para el giro.

Uso: python3 icono.py <forma> <color> <salida.png>
Formas: esmalte, tijeras, taza, diente, pesa, pata, hoja, gota, corazon, estrella, matraz
El color va en hex (#c2185b). Si el sello es un círculo claro, usa el color de la marca; si es oscuro, blanco.
"""
import math
import sys

from PIL import Image, ImageDraw

forma, color, out = sys.argv[1:4]
N = 512
im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
c = color
hole = (0, 0, 0, 0)
if forma == "esmalte":
    d.rounded_rectangle((196, 40, 316, 190), radius=22, fill=c)
    d.rectangle((216, 186, 296, 226), fill=c)
    d.rounded_rectangle((120, 222, 392, 478), radius=70, fill=c)
    d.rounded_rectangle((170, 290, 230, 420), radius=28, fill=(255, 255, 255, 200))
elif forma == "tijeras":
    for cy in (150, 362):
        d.ellipse((60, cy - 70, 200, cy + 70), outline=c, width=34)
    d.line((185, 190, 470, 400), fill=c, width=38)
    d.line((185, 322, 470, 112), fill=c, width=38)
elif forma == "taza":
    d.rounded_rectangle((90, 190, 360, 450), radius=60, fill=c)
    d.ellipse((320, 230, 450, 360), outline=c, width=34)
    for x in (160, 230, 300):
        d.line((x, 60, x, 150), fill=c, width=26)
elif forma == "diente":
    d.rounded_rectangle((110, 70, 402, 300), radius=110, fill=c)
    d.polygon([(130, 250), (230, 250), (200, 460), (160, 470)], fill=c)
    d.polygon([(282, 250), (382, 250), (352, 470), (312, 460)], fill=c)
elif forma == "pesa":
    d.rectangle((150, 236, 362, 276), fill=c)
    for x in (70, 362):
        d.rounded_rectangle((x, 130, x + 80, 382), radius=20, fill=c)
elif forma == "pata":
    d.ellipse((156, 250, 356, 450), fill=c)
    for cx, cy in ((120, 200), (200, 120), (312, 120), (392, 200)):
        d.ellipse((cx - 52, cy - 62, cx + 52, cy + 62), fill=c)
elif forma == "hoja":
    d.ellipse((90, 70, 420, 440), fill=c)
    d.line((120, 430, 400, 110), fill=hole, width=22)
elif forma == "gota":
    d.polygon([(256, 50), (120, 290), (392, 290)], fill=c)
    d.ellipse((116, 200, 396, 470), fill=c)
elif forma == "corazon":
    d.ellipse((70, 100, 270, 300), fill=c)
    d.ellipse((242, 100, 442, 300), fill=c)
    d.polygon([(82, 240), (430, 240), (256, 450)], fill=c)
elif forma == "matraz":
    d.rounded_rectangle((176, 40, 336, 80), radius=14, fill=c)          # boca
    d.rectangle((206, 76, 306, 210), fill=c)                            # cuello
    d.polygon([(206, 200), (306, 200), (450, 430), (62, 430)], fill=c)  # cuerpo
    d.rounded_rectangle((62, 400, 450, 470), radius=34, fill=c)
    d.polygon([(150, 330), (362, 330), (400, 392), (112, 392)], fill=(0, 0, 0, 0))  # líquido (hueco)
    for x, y, r in ((210, 280, 14), (280, 250, 10)):                    # burbujas
        d.ellipse((x - r, y - r, x + r, y + r), fill=(0, 0, 0, 0))
elif forma == "estrella":
    pts = []
    for k in range(10):
        r = 220 if k % 2 == 0 else 95
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((256 + r * math.cos(a), 270 + r * math.sin(a)))
    d.polygon(pts, fill=c)
else:
    sys.exit("Forma desconocida: " + forma)
im.save(out)
print(out)
