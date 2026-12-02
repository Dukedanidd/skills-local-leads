#!/usr/bin/env python3
"""Genera panel.html (panel admin local, un solo archivo) a partir de campana.json.

Uso: python3 build_panel.py prospectos/<slug>/campana.json [-o salida.html]
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "panel.html")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("-o", "--out")
    args = ap.parse_args()
    with open(args.path, encoding="utf-8") as f:
        data = json.load(f)
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    # </ inside JSON would close the <script> tag early
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    title = f"Prospectos · {data.get('producto', {}).get('nombre', data.get('id', ''))}"
    html = html.replace("__TITLE__", title).replace("__DATA__", payload)
    out = args.out or os.path.join(os.path.dirname(args.path), "panel.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Panel: {out} ({len(data.get('leads', []))} leads)")


if __name__ == "__main__":
    main()
