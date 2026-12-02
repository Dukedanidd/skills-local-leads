// Cliente mínimo de Chrome DevTools Protocol sobre un Chrome/Chromium headless, sin dependencias.
// Node 22+ (usa fetch y WebSocket globales).
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readdirSync, statSync } from "node:fs";
import { homedir, tmpdir } from "node:os";
import { join } from "node:path";

export const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function walk(dir, name, depth = 6) {
  if (depth < 0 || !existsSync(dir)) return null;
  for (const f of readdirSync(dir)) {
    const p = join(dir, f);
    if (f === name && statSync(p).isFile()) return p;
    if (statSync(p).isDirectory() && !f.endsWith(".app")) { const r = walk(p, name, depth - 1); if (r) return r }
  }
  return null;
}

/** Busca un navegador: $CHROME, el Chrome headless de Remotion o Playwright en el proyecto, o Chrome/Chromium instalado. */
export function findChrome(cwd = process.cwd()) {
  if (process.env.CHROME && existsSync(process.env.CHROME)) return process.env.CHROME;
  const candidates = [
    walk(join(cwd, "node_modules/.remotion"), "chrome-headless-shell"),
    walk(join(cwd, "chrome-headless-shell"), "chrome-headless-shell"),
    walk(join(homedir(), ".cache/puppeteer"), "chrome-headless-shell"),
    walk(join(homedir(), "Library/Caches/ms-playwright"), "chrome-headless-shell"),
    walk(join(homedir(), ".cache/ms-playwright"), "chrome-headless-shell"),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
  ];
  const hit = candidates.find((p) => p && existsSync(p));
  if (!hit) throw new Error("No encontré Chrome. Instala Google Chrome, define CHROME=/ruta/al/binario, o baja uno headless con: npx @puppeteer/browsers install chrome-headless-shell@stable");
  return hit;
}

export async function open({ bin = findChrome(), port = 9339, width = 1200, height = 1000, scale = 1 } = {}) {
  const chrome = spawn(bin, ["--headless", `--remote-debugging-port=${port}`, "--no-first-run", "--hide-scrollbars", "--lang=es-MX",
    `--user-data-dir=${mkdtempSync(join(tmpdir(), "cdp-"))}`, "about:blank"], { stdio: "ignore" });
  process.on("exit", () => chrome.kill());
  let target;
  for (let i = 0; i < 60 && !target; i++) {
    try { target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json() } catch { await sleep(200) }
  }
  if (!target) throw new Error("Chrome no respondió en el puerto " + port);
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((r) => (ws.onopen = r));
  let seq = 0; const pending = new Map();
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id) } };
  const send = (method, params = {}) => new Promise((res, rej) => {
    const id = ++seq; pending.set(id, (d) => (d.error ? rej(new Error(method + ": " + d.error.message)) : res(d.result)));
    ws.send(JSON.stringify({ id, method, params }));
  });
  /** Ejecuta fn(arg) en la página (fn se serializa: no puede usar variables de fuera). */
  const run = async (fn, arg) => {
    const r = await send("Runtime.evaluate", { expression: `(${fn})(${JSON.stringify(arg ?? null)})`, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || JSON.stringify(r.exceptionDetails).slice(0, 600));
    return r.result.value;
  };
  await send("Page.enable");
  await send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: scale, mobile: false });
  const goto = async (url, wait = 5000) => { await send("Page.navigate", { url }); await sleep(wait) };
  /** Captura un rectángulo de la página (coordenadas de documento) como PNG Buffer. */
  const shot = async (clip) => Buffer.from((await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { ...clip, scale: 1 } })).data, "base64");
  return { send, run, goto, shot, close: () => { ws.close(); chrome.kill() } };
}
