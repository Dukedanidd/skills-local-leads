// Adaptador Vuelti: arma la tarjeta de lealtad de un negocio en el builder público (/demo) y captura
// la vista de Apple Wallet y de Google Wallet a 3x. NO envía la solicitud (se queda antes de "Tus datos").
//
// Uso: node adaptadores/vuelti.mjs <config.json>
// config.json:
// {
//   "slug": "mogu-cafe",                     // prefijo de los archivos
//   "out": "prospectos/vuelti/demos",        // carpeta de salida
//   "url": "https://vueltii.vercel.app/demo",// opcional
//   "name": "MOGU Café",                     // nombre en la tarjeta (corto: con más de ~16 letras se encima con "Vence")
//   "giro": "Cafetería",                     // botón del paso 1: Cafetería | Barbería | Panadería | Restaurante | Nevería | Otro
//   "giroCustom": "Salón de uñas",           // solo si giro = "Otro"
//   "bg": "#121212", "accent": "#ffffff",    // fondo y sellos (hex)
//   "logo": "ruta/logo.png",                 // opcional
//   "keepLogoBg": false,                     // true = "Usar con fondo" (si quitarle el fondo lo arruina)
//   "banner": "ruta/banner.jpg",             // opcional, franja horizontal (scripts/banner.py)
//   "icon": "Café",                          // ícono incluido: Café | Panadería | Barbería | Nieves | Restaurante | Otro
//   "stampImage": "ruta/icono.png",          // o un ícono propio (scripts/icono.py); gana sobre "icon"
//   "stampStyle": "Dentro de un círculo",    // o "Solo el ícono"
//   "reward": "Café gratis",                 // máx. 24 caracteres
//   "total": 8                               // 6 | 8 | 10 (6 cabe en una fila y deja ver el banner)
// }
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { extname, join } from "node:path";
import { open, sleep } from "../scripts/cdp.mjs";

const c = JSON.parse(readFileSync(process.argv[2], "utf8"));
mkdirSync(c.out, { recursive: true });
const MIME = { ".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp", ".svg": "svg+xml" };
const dataUrl = (p) => p && `data:image/${MIME[extname(p).toLowerCase()] || "png"};base64,${readFileSync(p).toString("base64")}`;

const b = await open({ width: 1100, height: 1000, scale: 3 });
await b.goto(c.url || "https://vueltii.vercel.app/demo", 5000);
const done = await b.run(async (c) => {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const btn = (txt) => { const e = [...document.querySelectorAll("button")].find((e) => e.textContent.trim() === txt); if (!e) throw new Error("No encontré el botón «" + txt + "»: ¿cambió el builder?"); return e };
  const setVal = (el, v) => { Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value").set.call(el, v); el.dispatchEvent(new Event("input", { bubbles: true })); el.dispatchEvent(new Event("change", { bubbles: true })) };
  const put = async (i, url, name) => {
    if (!url) return;
    const blob = await (await fetch(url)).blob();
    const inp = document.querySelectorAll("input[type=file]")[i];
    const dt = new DataTransfer(); dt.items.add(new File([blob], name, { type: blob.type }));
    inp.files = dt.files; inp.dispatchEvent(new Event("change", { bubbles: true })); await sleep(3000);
  };
  for (let i = 0; i < 40 && !document.getElementById("demo-name"); i++) await sleep(250);
  // 1. Tu negocio
  setVal(document.getElementById("demo-name"), c.name); await sleep(200);
  btn(c.giro).click(); await sleep(300);
  if (c.giroCustom) { setVal(document.querySelector('input[aria-label="Tu giro"]'), c.giroCustom); await sleep(200) }
  btn("Siguiente").click(); await sleep(1000);
  // 2. Diseño
  const colors = [...document.querySelectorAll("input[type=color]")];
  if (c.bg) { setVal(colors[0], c.bg); await sleep(200) }
  if (c.accent) { setVal(colors[1], c.accent); await sleep(200) }
  await put(0, c.logo, "logo"); await put(1, c.banner, "banner");
  if (c.keepLogoBg) { const u = [...document.querySelectorAll("button")].find((e) => /Usar con fondo/.test(e.textContent)); if (u) { u.click(); await sleep(1500) } }
  const uploads = [...document.querySelectorAll("label")].map((l) => l.textContent.trim()).filter((t) => /Subir/.test(t));
  btn("Siguiente").click(); await sleep(1000);
  // 3. Sellos
  if (c.stampImage) await put(0, c.stampImage, "icono"); else if (c.icon) btn(c.icon).click();
  if (c.stampStyle) btn(c.stampStyle).click();
  if (c.reward) setVal(document.querySelector('input[id$="-reward"]'), c.reward);
  await sleep(200); if (c.total) btn(String(c.total)).click(); await sleep(1500);
  return uploads;
}, { ...c, logo: dataUrl(c.logo), banner: dataUrl(c.banner), stampImage: dataUrl(c.stampImage) });
console.log(c.slug, "· cargado:", done.join(" | ") || "sin imágenes");

// Captura solo la tarjeta con fondo transparente: sin el marco del preview ni su sombra (sirve con tarjetas de cualquier color).
await b.send("Emulation.setDefaultBackgroundColorOverride", { color: { r: 0, g: 0, b: 0, a: 0 } });
for (const [tab, file] of [["Apple Wallet", "apple-wallet"], ["Google Wallet", "google-wallet"]]) {
  await b.run(async (t) => { [...document.querySelectorAll("button")].find((e) => e.textContent.trim() === t).click() }, tab);
  await sleep(2500); // la vista anima al cambiar
  const r = await b.run(() => {
    const s = document.querySelector(".__remotion-player svg"); s.scrollIntoView({ block: "center" });
    for (let e = s.parentElement; e; e = e.parentElement) { e.style.background = "transparent"; e.style.boxShadow = "none" }
    const rects = [...s.querySelectorAll("rect")].map((e) => ({ e, q: e.getBoundingClientRect() }));
    // la tarjeta: el rect con relleno propio y esquinas redondeadas más grande; las capas más grandes sin relleno son su sombra
    const card = rects.filter((o) => o.e.getAttribute("fill") && o.e.getAttribute("rx")).sort((a, b) => b.q.width * b.q.height - a.q.width * a.q.height)[0];
    if (!card) throw new Error("No encontré la tarjeta dentro del preview: ¿cambió el builder?");
    rects.filter((o) => o.q.width > card.q.width + 2 && !o.e.getAttribute("fill")).forEach((o) => (o.e.style.display = "none"));
    const q = card.q; return { x: q.x + scrollX, y: q.y + scrollY, width: q.width, height: q.height };
  });
  await sleep(800);
  const p = join(c.out, `${c.slug}-${file}.png`);
  writeFileSync(p, await b.shot(r));
  console.log(p);
}
b.close(); process.exit(0);
