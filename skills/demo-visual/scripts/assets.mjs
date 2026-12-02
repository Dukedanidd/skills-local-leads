// Junta los recursos de marca de un negocio desde su web o su perfil público de Instagram:
// logo/foto de perfil, imágenes grandes, og:image, favicon y colores dominantes de la página.
// Guarda las imágenes numeradas + meta.json en la carpeta indicada (usa una carpeta temporal o la de la campaña, fuera de git).
// Uso: node assets.mjs <url> <carpeta>
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { open } from "./cdp.mjs";

const [URL_, OUT] = process.argv.slice(2);
if (!URL_ || !OUT) { console.error("Uso: node assets.mjs <url> <carpeta>"); process.exit(1) }
mkdirSync(OUT, { recursive: true });
const b = await open({ width: 1280, height: 1600 });
await b.goto(URL_, 6500);
const info = await b.run(() => {
  const IG = /(^|\.)instagram\.com$/.test(location.hostname);
  const abs = (u) => { try { return new URL(u, location.href).href } catch { return "" } };
  const out = [];
  const add = (src, kind, alt = "", w = 0, h = 0) => { src = abs(src); if (src && !src.startsWith("data:") && !out.some((o) => o.src === src)) out.push({ src, kind, alt: alt.slice(0, 100), w, h }) };
  const og = document.querySelector('meta[property="og:image"]'); if (og) add(og.content, "og:image");
  if (!IG) document.querySelectorAll('link[rel*="icon"]').forEach((l) => add(l.href, "icono"));
  document.querySelectorAll("img").forEach((i) => {
    if (IG && /highlight/i.test(i.alt)) return;
    const big = i.naturalWidth >= 140;
    const logo = /logo|perfil|profile/i.test(i.alt + " " + i.className + " " + (i.closest("header,nav") ? "header" : ""));
    if (big || logo) add(i.currentSrc || i.src, logo ? "logo" : "imagen", i.alt || "", i.naturalWidth, i.naturalHeight);
  });
  document.querySelectorAll("body *").forEach((e) => {
    const bg = getComputedStyle(e).backgroundImage; const m = bg && bg.match(/url\("?([^")]+)"?\)/);
    if (m && e.getBoundingClientRect().width > 300) add(m[1], "fondo");
  });
  // colores: fondos y botones más usados
  const cnt = {};
  if (IG) return { title: document.title, text: (document.querySelector("header")?.innerText || "").slice(0, 1500), colors: [], imgs: out.slice(0, 30), nota: "Instagram: los colores de la página son de la interfaz; sácalos del logo (hoja.py imprime su paleta)." };
  document.querySelectorAll("header, nav, button, a, section, footer, h1, h2").forEach((e) => {
    const cs = getComputedStyle(e);
    for (const c of [cs.backgroundColor, cs.color]) if (c && !/rgba\(0, 0, 0, 0\)|transparent/.test(c)) cnt[c] = (cnt[c] || 0) + 1;
  });
  const colors = Object.entries(cnt).sort((a, b) => b[1] - a[1]).slice(0, 10).map(([c, n]) => {
    const [r, g, bb] = c.match(/\d+/g).map(Number); return { hex: "#" + [r, g, bb].map((x) => x.toString(16).padStart(2, "0")).join(""), usos: n };
  });
  const text = (document.querySelector("header")?.innerText || "") + "\n" + document.body.innerText;
  return { title: document.title, text: text.slice(0, 2500), colors, imgs: out.slice(0, 30) };
});
const meta = { url: URL_, title: info.title, colores: info.colors, nota: info.nota, texto: info.text, imagenes: [] };
for (const [n, im] of info.imgs.entries()) {
  try {
    const res = await fetch(im.src); if (!res.ok) continue;
    const type = res.headers.get("content-type") || "";
    const ext = type.includes("png") ? "png" : type.includes("svg") ? "svg" : type.includes("webp") ? "webp" : type.includes("icon") ? "ico" : "jpg";
    const f = `${String(n).padStart(2, "0")}-${im.kind.replace(":", "")}.${ext}`;
    writeFileSync(join(OUT, f), Buffer.from(await res.arrayBuffer()));
    meta.imagenes.push({ archivo: f, ...im });
  } catch { /* imagen que no se pudo bajar: se omite */ }
}
writeFileSync(join(OUT, "meta.json"), JSON.stringify(meta, null, 1));
console.log(`${meta.imagenes.length} imágenes en ${OUT} · ${info.colors.length ? "colores: " + info.colors.slice(0, 5).map((c) => c.hex).join(" ") : info.nota}`);
b.close(); process.exit(0);
