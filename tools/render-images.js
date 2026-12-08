#!/usr/bin/env node
/* Renders the raster images from the same sources the site uses:
     favicon.svg              → favicon-48.png, icon-192.png, icon-512.png, favicon.ico
     assets/icon-touch.svg    → apple-touch-icon.png
     assets/icon-maskable.svg → icon-maskable-512.png
     build.py --og-json       → og-<lang>.png (1200×630 share images)

   Run `python3 build.py` first, then `node tools/render-images.js`.
   Needs Playwright with Chromium (`npm i -D playwright && npx playwright install chromium`). */
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const root = path.resolve(__dirname, "..");
const file = (p) => path.join(root, p);
const url = (p) => "file://" + file(p);

const CARDS = [["#D8232A", "176", -9, 6], ["#F2B100", "62", -3, -16], ["#14874A", "87", 3, -16], ["#135FB6", "140", 9, 6]];
const NUM = { "#D8232A": "#D8232A", "#F2B100": "#E0A100", "#14874A": "#14874A", "#135FB6": "#135FB6" };

function ogHtml(lang, s) {
  // the headline has 470px before it meets the cards; size it by its longest word
  const longest = Math.max(...s.h1.split(" ").map((w) => w.length));
  const h1Size = Math.min(88, Math.floor(470 / (longest * 0.62)));
  const cards = CARDS.map(([c, n, rot, dy], i) => `
    <div class="card" style="background:${c};transform:translateY(${dy}px) rotate(${rot}deg);z-index:${i}">
      <div class="oval"><b style="color:${NUM[c]}">${n}</b></div></div>`).join("");
  return `<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>
    @font-face{font-family:Rubik;font-style:normal;font-weight:400 900;src:url(${url("assets/fonts/rubik-latin-ext.woff2")}) format("woff2");unicode-range:U+0100-02BA,U+1E00-1E9F}
    @font-face{font-family:Rubik;font-style:normal;font-weight:400 900;src:url(${url("assets/fonts/rubik-latin.woff2")}) format("woff2");unicode-range:U+0000-00FF,U+0131,U+2000-206F}
    @font-face{font-family:Rubik;font-style:italic;font-weight:400 900;src:url(${url("assets/fonts/rubik-latin-ext-italic.woff2")}) format("woff2");unicode-range:U+0100-02BA,U+1E00-1E9F}
    @font-face{font-family:Rubik;font-style:italic;font-weight:400 900;src:url(${url("assets/fonts/rubik-latin-italic.woff2")}) format("woff2");unicode-range:U+0000-00FF,U+0131,U+2000-206F}
    *{box-sizing:border-box} body{margin:0;width:1200px;height:630px;background:#17141F;color:#F6F4FB;font-family:Rubik,sans-serif;overflow:hidden;position:relative}
    body::before{content:"";position:absolute;right:-210px;top:-190px;width:900px;height:560px;border-radius:50%;border:70px solid rgba(255,255,255,.04);transform:rotate(-22deg)}
    .left{position:absolute;left:72px;top:0;bottom:0;width:480px;display:flex;flex-direction:column;justify-content:center;gap:26px}
    .logo{width:104px;height:104px}
    h1{margin:0;font-size:${h1Size}px;font-weight:900;font-style:italic;line-height:.98;letter-spacing:-.02em}
    p{margin:0;font-size:33px;line-height:1.3;color:#B1ABC4;font-weight:500}
    .site{position:absolute;left:72px;bottom:46px;font-size:22px;font-weight:600;color:#7F7895;letter-spacing:.02em}
    .fan{position:absolute;right:44px;top:176px;display:flex}
    .card{width:176px;height:250px;border-radius:24px;border:8px solid #fff;margin-left:-30px;display:grid;place-items:center;
      box-shadow:0 30px 50px -20px rgba(0,0,0,.85);background-image:radial-gradient(130% 90% at 0 0,rgba(255,255,255,.22),rgba(255,255,255,0) 55%) !important}
    .oval{width:140px;height:88px;border-radius:50%;background:#fff;transform:rotate(-14deg);display:grid;place-items:center;box-shadow:3px 4px 0 rgba(0,0,0,.16)}
    .oval b{transform:rotate(14deg);font-size:54px;font-weight:900;font-style:italic;line-height:1;letter-spacing:-.02em;
      -webkit-text-stroke:2px #17141F;paint-order:stroke fill;text-shadow:4px 4px 0 #17141F}
  </style><body>
    <div class="left"><img class="logo" src="${url("favicon.svg")}" alt=""><h1>${s.h1}</h1><p>${s.tagline}</p></div>
    <div class="fan">${cards}</div>
    <div class="site">mucahitgurbuz.github.io/uno-puan-masasi</div>
  </body></html>`;
}

/* A .ico that wraps one PNG — every current browser reads it. */
function ico(png, size) {
  const head = Buffer.alloc(22);
  head.writeUInt16LE(0, 0); head.writeUInt16LE(1, 2); head.writeUInt16LE(1, 4);
  head.writeUInt8(size, 6); head.writeUInt8(size, 7); head.writeUInt8(0, 8); head.writeUInt8(0, 9);
  head.writeUInt16LE(1, 10); head.writeUInt16LE(32, 12);
  head.writeUInt32LE(png.length, 14); head.writeUInt32LE(22, 18);
  return Buffer.concat([head, png]);
}

(async () => {
  const strings = JSON.parse(execFileSync("python3", ["build.py", "--og-json"], { cwd: root, encoding: "utf8" }));
  const browser = await chromium.launch();

  async function svgPng(svg, size, out) {
    const page = await browser.newPage({ viewport: { width: size, height: size } });
    await page.goto(url(svg), { waitUntil: "networkidle" });   // an SVG with only a viewBox fills the viewport
    const buf = await page.screenshot({ omitBackground: true });
    await page.close();
    if (out) { fs.writeFileSync(file(out), buf); console.log("  " + out); }
    return buf;
  }

  await svgPng("favicon.svg", 48, "favicon-48.png");
  await svgPng("favicon.svg", 192, "icon-192.png");
  await svgPng("favicon.svg", 512, "icon-512.png");
  await svgPng("assets/icon-touch.svg", 180, "apple-touch-icon.png");
  await svgPng("assets/icon-maskable.svg", 512, "icon-maskable-512.png");
  fs.writeFileSync(file("favicon.ico"), ico(await svgPng("favicon.svg", 32), 32));
  console.log("  favicon.ico");

  for (const [lang, s] of Object.entries(strings)) {
    const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
    const tmp = file(`.og-${lang}.html`);
    fs.writeFileSync(tmp, ogHtml(lang, s));
    await page.goto("file://" + tmp, { waitUntil: "networkidle" });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: file(`og-${lang}.png`) });
    await page.close();
    fs.unlinkSync(tmp);
    console.log(`  og-${lang}.png`);
  }
  await browser.close();
})();
