#!/usr/bin/env python3
"""Suma los puntos de cada lead, asigna prioridad y ordena campana.json en su lugar.

Uso: python3 score.py prospectos/<slug>/campana.json [--a 70] [--b 50]
"""
import argparse
import json
from collections import Counter, defaultdict

DEFAULT_WEIGHTS = {"encaje": 30, "tamano": 20, "actividad": 20, "contacto": 15, "senales": 15}
ORDER = {"A": 0, "B": 1, "C": 2, "descartado": 3}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--a", type=int, default=70)
    ap.add_argument("--b", type=int, default=50)
    args = ap.parse_args()

    with open(args.path, encoding="utf-8") as f:
        data = json.load(f)

    weights = {c["clave"]: c["peso"] for c in data.get("icp", {}).get("criterios", [])} or DEFAULT_WEIGHTS
    for lead in data.get("leads", []):
        pts = lead.get("puntos") or {}
        total = sum(min(max(float(pts.get(k, 0)), 0), w) for k, w in weights.items())
        lead["score"] = round(total)
        if lead.get("prioridad") == "descartado" or lead.get("cadena") or float(pts.get("encaje", 1)) == 0:
            lead["prioridad"] = "descartado"
        else:
            lead["prioridad"] = "A" if total >= args.a else "B" if total >= args.b else "C"

    data["leads"].sort(key=lambda l: (ORDER.get(l.get("prioridad"), 9), -l.get("score", 0)))

    with open(args.path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    by_seg = defaultdict(Counter)
    for l in data["leads"]:
        by_seg[l.get("segmento", "?")][l["prioridad"]] += 1
    names = {s["id"]: s["nombre"] for s in data.get("segmentos", [])}
    print(f"{'Segmento':<22} {'A':>3} {'B':>3} {'C':>3} {'desc':>5}")
    for seg, c in by_seg.items():
        print(f"{names.get(seg, seg):<22} {c['A']:>3} {c['B']:>3} {c['C']:>3} {c['descartado']:>5}")
    total = Counter(l["prioridad"] for l in data["leads"])
    print(f"{'TOTAL':<22} {total['A']:>3} {total['B']:>3} {total['C']:>3} {total['descartado']:>5}")


if __name__ == "__main__":
    main()
