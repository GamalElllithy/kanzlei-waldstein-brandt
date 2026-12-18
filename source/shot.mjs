// Screenshot-Hilfe: startet Chrome headless, rendert Seiten über CDP.
// Aufruf: node shot.mjs <url> <out.jpg> [width] [height] [full|viewport] [evalScript]

import { spawn } from "node:child_process";
import { writeFileSync } from "node:fs";

const CHROME = "/usr/bin/google-chrome";
const PORT = 9333;

const url = process.argv[2];
const out = process.argv[3];
const width = Number(process.argv[4] || 1440);
const height = Number(process.argv[5] || 900);
const mode = process.argv[6] || "full";
const evalScript = process.argv[7] || "";
const mobile = false;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function getJSON(path, method = "GET") {
  const res = await fetch(`http://127.0.0.1:${PORT}${path}`, { method });
  return res.json();
}

const chrome = spawn(CHROME, [
  "--headless=new",
  "--no-sandbox",
  "--disable-gpu",
  "--disable-dev-shm-usage",
  "--hide-scrollbars",
  "--force-device-scale-factor=1",
  "--font-render-hinting=none",
  `--remote-debugging-port=${PORT}`,
  "about:blank",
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
  let version = null;
  for (let i = 0; i < 100; i++) {
    try {
      version = await getJSON("/json/version");
      break;
    } catch {
      await sleep(150);
    }
  }
  if (!version) throw new Error("Chrome antwortet nicht");

  const target = await getJSON("/json/new?about:blank", "PUT");
  ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener("open", resolve, { once: true });
    ws.addEventListener("error", reject, { once: true });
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
  await send("Emulation.setDeviceMetricsOverride", {
    width,
    height,
    deviceScaleFactor: 1,
    mobile,
  });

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
  await sleep(700);

  // Bilder laden (auch lazy), damit der Vollseiten-Screenshot vollständig ist.
  await send("Runtime.evaluate", {
    expression: `(async () => {
      document.querySelectorAll('img[loading="lazy"]').forEach(i => { i.loading = 'eager'; });
      await Promise.all(Array.from(document.images).map(i => i.decode().catch(() => {})));
      window.scrollTo(0, document.body.scrollHeight);
      await new Promise(r => setTimeout(r, 250));
      window.scrollTo(0, 0);
    })()`,
    awaitPromise: true,
  });
  await sleep(400);

  if (evalScript) {
    await send("Runtime.evaluate", { expression: evalScript, awaitPromise: true });
    await sleep(600);
  }

  let clip;
  if (mode === "full") {
    const metrics = await send("Runtime.evaluate", {
      expression: "JSON.stringify({h: document.documentElement.scrollHeight, w: document.documentElement.scrollWidth})",
      returnByValue: true,
    });
    const { h, w } = JSON.parse(metrics.result.value);
    clip = { x: 0, y: 0, width: w, height: h, scale: 1 };
  } else {
    clip = { x: 0, y: 0, width, height, scale: 1 };
  }

  const shot = await send("Page.captureScreenshot", {
    format: "jpeg",
    quality: 84,
    captureBeyondViewport: true,
    clip,
  });

  writeFileSync(out, Buffer.from(shot.data, "base64"));
  console.log(`ok ${out} ${clip.width}x${clip.height}`);
} catch (err) {
  console.error("FEHLER:", err.message);
  process.exitCode = 1;
} finally {
  try { ws && ws.close(); } catch {}
  chrome.kill("SIGKILL");
}
