import asyncio, json, sys
from playwright.async_api import async_playwright

URL = "file:///workspace/work/ref-440/index.html"

SIZES = [(360, 640), (390, 844)]

JS = """
() => {
  const sel = {
    head: '.site-head',
    eyebrow: '.hero .eyebrow',
    h1: '.hero h1',
    book: '.hero .book',
    stage: '.hero .book-stage',
    caption: '.hero .book-caption',
    guide: '.hero .cta-guide',
    cta: '.hero .cta-row',
    btn: '.hero .btn',
    sub: '.hero .hero-sub',
    desc: '.hero .hero-desc',
    note: '.hero .cta-note',
  };
  const out = {};
  for (const [k, s] of Object.entries(sel)) {
    const el = document.querySelector(s);
    if (!el) { out[k] = null; continue; }
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    out[k] = {top: +r.top.toFixed(1), bottom: +r.bottom.toFixed(1), h: +r.height.toFixed(1), fs: cs.fontSize};
  }
  out.btns = [...document.querySelectorAll('.hero .btn')].map(b => {
    const r = b.getBoundingClientRect();
    return {t: b.innerText.replace(/\\n/g,' | '), top:+r.top.toFixed(1), bottom:+r.bottom.toFixed(1), h:+r.height.toFixed(1), w:+r.width.toFixed(1)};
  });
  // check for overflow of text inside buttons / page horizontal scroll
  out.docH = document.documentElement.scrollHeight;
  out.winW = window.innerWidth;
  out.scrollW = document.documentElement.scrollWidth;
  // smallest font sizes in body
  const small = [];
  document.querySelectorAll('body *').forEach(el => {
    if (!el.textContent.trim()) return;
    if (el.children.length) return;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 13.5) small.push([fs, el.className || el.tagName, el.textContent.trim().slice(0,28)]);
  });
  out.smallFonts = small.sort((a,b)=>a[0]-b[0]).slice(0, 40);
  return out;
}
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h in SIZES:
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            await pg.goto(URL, wait_until="load")
            try:
                await pg.wait_for_function("document.fonts.status === 'loaded'", timeout=15000)
            except Exception as e:
                print("font wait timeout", e)
            await pg.wait_for_timeout(600)
            data = await pg.evaluate(JS)
            print(f"=== {w}x{h} ===")
            print(json.dumps(data, ensure_ascii=False, indent=1))
            await pg.screenshot(path=f"/workspace/browser/measure_{w}x{h}.png")
            await pg.close()
        await b.close()

asyncio.run(main())
