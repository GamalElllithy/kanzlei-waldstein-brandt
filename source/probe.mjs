// Kleine CDP-Sonde: rendert eine Seite und gibt das Ergebnis eines Ausdrucks aus.
// Aufruf: node probe.mjs <url> <width> <height> <expression> [evalBefore]

import { spawn } from "node:child_process";

const CHROME = "/usr/bin/google-chrome";
const PORT = 9334;

const url = process.argv[2];
const width = Number(process.argv[3] || 1440);
const height = Number(process.argv[4] || 900);
const expression = process.argv[5];
const before = process.argv[6] || "";
const mobile = false;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const chrome = spawn(CHROME, [
  "--headless=new", "--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
  "--hide-scrollbars", "--force-device-scale-factor=1", `--remote-debugging-port=${PORT}`, "about:blank",
], { stdio: "ignore" });

let ws;
let id = 0;
const pending = new Map();

function send(method, params = {}) {
  return new Promise((resolve, reject) => {
    const msgId = ++id;
    pending.set(msgId, { resolve, reject });
    ws.send(JSON.stringify({ id: msgId, method, params }));
  });
}

try {
  let ok = null;
  for (let i = 0; i < 100; i++) {
    try { ok = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; }
    catch { await sleep(150); }
  }
  if (!ok) throw new Error("Chrome antwortet nicht");

  const target = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: "PUT" })).json();
  ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((res, rej) => {
    ws.addEventListener("open", res, { once: true });
    ws.addEventListener("error", rej, { once: true });
  });

  ws.addEventListener("message", (event) => {
    const msg = JSON.parse(event.data);
    if (msg.id && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result);
    }
  });

  await send("Page.enable");
  await send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile });

  const loaded = new Promise((resolve) => {
    const handler = (event) => {
      const msg = JSON.parse(event.data);
      if (msg.method === "Page.loadEventFired") {
        ws.removeEventListener("message", handler);
        resolve();
      }
    };
    ws.addEventListener("message", handler);
  });

  await send("Page.navigate", { url });
  await loaded;
  await send("Runtime.evaluate", { expression: "document.fonts.ready", awaitPromise: true });
  await sleep(800);

  if (before) {
    await send("Runtime.evaluate", { expression: before, awaitPromise: true });
    await sleep(500);
  }

  const res = await send("Runtime.evaluate", {
    expression: `(() => { try { return JSON.stringify(${expression}); } catch (e) { return "ERR " + e.message; } })()`,
    returnByValue: true,
    awaitPromise: false,
  });
  console.log(res.result.value);
} catch (err) {
  console.error("FEHLER:", err.message);
  process.exitCode = 1;
} finally {
  try { ws && ws.close(); } catch {}
  chrome.kill("SIGKILL");
}
