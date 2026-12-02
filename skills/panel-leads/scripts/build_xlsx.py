#!/usr/bin/env python3
"""Genera leads.xlsx (Leads, Playbook, Resumen) a partir de campana.json.

Uso: python3 build_xlsx.py prospectos/<slug>/campana.json [-o salida.xlsx]
"""
import argparse
import json
import os
import re
from collections import Counter, defaultdict
from urllib.parse import quote

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

STATUSES = ["nuevo", "contactado", "respondio", "reunion", "demo", "propuesta", "ganado", "perdido", "pausa"]
PRIO_FILL = {"A": "D9F2E3", "B": "FFF2CC", "C": "EDEDED", "descartado": "F4CCCC"}
HEAD = PatternFill("solid", fgColor="1F2933")
WRAP = Alignment(wrap_text=True, vertical="top")


def wa_link(phone, text=""):
    digits = re.sub(r"\D", "", phone or "")
    if not digits:
        return ""
    if len(digits) == 10:  # número mexicano sin lada de país
        digits = "52" + digits
    return f"https://wa.me/{digits}" + (f"?text={quote(text)}" if text else "")


def header(ws, cols):
    for i, (title, width) in enumerate(cols, 1):
        c = ws.cell(row=1, column=i, value=title)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = HEAD
        c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "A2"
    ws.row_dimensions[1].height = 30


def link(cell, url, label=None):
    if url:
        cell.value = label or url
        cell.hyperlink = url
        cell.font = Font(color="1155CC", underline="single")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("-o", "--out")
    args = ap.parse_args()
    with open(args.path, encoding="utf-8") as f:
        data = json.load(f)
    out = args.out or os.path.join(os.path.dirname(args.path), "leads.xlsx")
    segs = {s["id"]: s for s in data.get("segmentos", [])}
    leads = data.get("leads", [])

    wb = Workbook()

    # --- Leads ---
    ws = wb.active
    ws.title = "Leads"
    cols = [
        ("Prioridad", 9), ("Score", 7), ("Segmento", 14), ("Nombre", 28), ("★", 5), ("Reseñas", 8),
        ("Zona / dirección", 30), ("Teléfono", 15), ("WhatsApp", 12), ("Instagram / web", 26), ("Maps", 9),
        ("Por qué sí", 40), ("Por qué no", 30), ("Icebreaker", 45), ("Mensaje inicial", 60),
        ("Objeción probable", 40), ("Oferta sugerida", 24), ("Estado", 12), ("Fecha contacto", 13),
        ("Próximo paso", 26), ("Fecha próx.", 12), ("Notas", 40), ("Demo enviada", 13),
    ]
    header(ws, cols)
    for r, l in enumerate(leads, 2):
        seg = segs.get(l.get("segmento"), {}).get("nombre", l.get("segmento", ""))
        vals = [l.get("prioridad"), l.get("score"), seg, l.get("nombre"), l.get("calificacion"), l.get("resenas"),
                l.get("direccion") or l.get("zona"), l.get("telefono")]
        for c, v in enumerate(vals, 1):
            ws.cell(row=r, column=c, value=v)
        link(ws.cell(row=r, column=9), wa_link(l.get("whatsapp") or l.get("telefono"), l.get("mensaje_inicial", "")), "Abrir")
        social = l.get("instagram") or l.get("web") or l.get("facebook") or l.get("perfil_url")
        link(ws.cell(row=r, column=10), social)
        link(ws.cell(row=r, column=11), l.get("fuente_url"), "Ver")
        rest = [l.get("por_que_si"), l.get("por_que_no"), l.get("icebreaker"), l.get("mensaje_inicial"),
                l.get("objecion_probable"), l.get("oferta_sugerida"), l.get("status", "nuevo"), l.get("fecha_contacto", ""),
                l.get("proximo_paso"), l.get("proxima_fecha"), l.get("notas"), l.get("demo_enviada")]
        for c, v in enumerate(rest, 12):
            ws.cell(row=r, column=c, value=v)
        fill = PatternFill("solid", fgColor=PRIO_FILL.get(l.get("prioridad"), "FFFFFF"))
        ws.cell(row=r, column=1).fill = fill
        for c in range(1, len(cols) + 1):
            ws.cell(row=r, column=c).alignment = WRAP
    if leads:
        dv = DataValidation(type="list", formula1='"' + ",".join(STATUSES) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"R2:R{len(leads) + 1}")
        ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(leads) + 1}"

    # --- Playbook ---
    pb = wb.create_sheet("Playbook")
    pb.column_dimensions["A"].width = 24
    pb.column_dimensions["B"].width = 110
    row = 1
    for s in data.get("segmentos", []):
        c = pb.cell(row=row, column=1, value=s.get("nombre"))
        c.font = Font(bold=True, size=14, color="FFFFFF")
        c.fill = HEAD
        pb.cell(row=row, column=2).fill = HEAD
        row += 1
        fields = [("Por qué sí", "por_que"), ("Dolor", "dolor"), ("Valor", "valor"), ("Qué lo diferencia", "diferencia"),
                  ("Oferta sugerida", "oferta_sugerida"), ("Mejor canal", "mejor_canal"), ("Cuenta rápida", "cuenta_rapida")]
        for label, key in fields:
            if s.get(key):
                pb.cell(row=row, column=1, value=label).font = Font(bold=True)
                pb.cell(row=row, column=2, value=s[key]).alignment = WRAP
                row += 1
        for key, text in (s.get("guiones") or {}).items():
            pb.cell(row=row, column=1, value=f"Guion: {key}").font = Font(bold=True)
            pb.cell(row=row, column=2, value=text).alignment = WRAP
            row += 1
        for o in s.get("objeciones", []):
            pb.cell(row=row, column=1, value="Objeción").font = Font(bold=True)
            pb.cell(row=row, column=2, value=f"«{o.get('objecion')}»\n→ {o.get('respuesta')}").alignment = WRAP
            row += 1
        for st in s.get("seguimiento", []):
            pb.cell(row=row, column=1, value=f"Día {st.get('dia')} · {st.get('canal')}").font = Font(bold=True)
            pb.cell(row=row, column=2, value=st.get("mensaje")).alignment = WRAP
            row += 1
        row += 1

    # --- Resumen ---
    rs = wb.create_sheet("Resumen")
    prod = data.get("producto", {})
    rs["A1"] = f"Campaña: {data.get('id', '')}"
    rs["A1"].font = Font(bold=True, size=14)
    rs["A2"] = f"{prod.get('nombre', '')} — {prod.get('propuesta', '')} ({prod.get('precio', '')})"
    rs["A3"] = f"Zona: {data.get('zona', '')} · Creada: {data.get('creada', '')}"
    by = defaultdict(Counter)
    for l in leads:
        by[l.get("segmento")][l.get("prioridad")] += 1
    r = 5
    for i, h in enumerate(["Segmento", "A", "B", "C", "Descartados", "Total"], 1):
        c = rs.cell(row=r, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = HEAD
    for seg_id, cnt in by.items():
        r += 1
        vals = [segs.get(seg_id, {}).get("nombre", seg_id), cnt["A"], cnt["B"], cnt["C"], cnt["descartado"], sum(cnt.values())]
        for i, v in enumerate(vals, 1):
            rs.cell(row=r, column=i, value=v)
    busq = data.get("resumen_busqueda") or {}
    if busq:
        r += 2
        rs.cell(row=r, column=1, value="Búsqueda").font = Font(bold=True, size=12)
        if busq.get("revisados"):
            r += 1
            rs.cell(row=r, column=1, value=busq["revisados"])
        for m in busq.get("motivos_descarte", []):
            r += 1
            rs.cell(row=r, column=1, value=f"Descartados: {m}")
    r += 2
    rs.cell(row=r, column=1, value="Top 10 para contactar primero").font = Font(bold=True, size=12)
    for l in [x for x in leads if x.get("prioridad") == "A"][:10]:
        r += 1
        rs.cell(row=r, column=1, value=l.get("nombre"))
        rs.cell(row=r, column=2, value=segs.get(l.get("segmento"), {}).get("nombre", ""))
        rs.cell(row=r, column=3, value=l.get("score"))
        rs.cell(row=r, column=4, value=l.get("por_que_si")).alignment = WRAP
    rs.column_dimensions["A"].width = 32
    rs.column_dimensions["D"].width = 80

    wb.save(out)
    print(f"Excel: {out} ({len(leads)} leads, {len(segs)} segmentos)")


if __name__ == "__main__":
    main()
