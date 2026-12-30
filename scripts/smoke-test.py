"""Open the wallpaper in a headless browser and check it works everywhere.

For phone, tablet and desktop sizes, in every language, with breathing on
and off, it fails if the page throws an error, makes a network request, or
draws the word wider than the screen.
It then tries every font with every
day, and checks the clock settings and share link.

    pip install playwright && playwright install chromium
    python3 scripts/smoke-test.py
"""
import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
PAGE = next(ROOT.glob("Animated-*-Live-Wallpaper.html"))
KEY = "wallpaper_weekdays_v1" if "Weekdays" in PAGE.name else "wallpaper_months_v1"
SIZES = {"phone": (390, 844), "phone sideways": (844, 390), "iPad": (820, 1180), "desktop": (1600, 900)}
LANGS = ["en", "fr", "de", "es", "ja", "fa", "he"]

# Width the word's ink actually covers, read back from the canvas pixels
INK_WIDTH = """() => {
  const c = document.getElementById('canvas'), x = c.getContext('2d');
  const { width: w, height: h } = c, d = x.getImageData(0, 0, w, h).data;
  const bg = [d[0], d[1], d[2]];
  let left = w, right = -1;
  for (let y = 0; y < h; y += 2) for (let i = 0; i < w; i++) {
    const p = (y * w + i) * 4;
    if (Math.abs(d[p] - bg[0]) + Math.abs(d[p + 1] - bg[1]) + Math.abs(d[p + 2] - bg[2]) > 60) {
      if (i < left) left = i; if (i > right) right = i;
    }
  }
  return { left, right, width: w };
}"""


# Every font loads, and every word fits a phone while breathing
FONTS_FIT = """async () => {
  const bad = [];
  animated = true;
  for (const font of FONTS) {
    fontName = font;
    await document.fonts.load(resolveFont(64), 'ABC');
    if (![...document.fonts].some(f => f.family.replace(/["']/g, '') === font && f.status === 'loaded')) bad.push(`${font} did not load`);
    for (const lang of ['en', 'fr', 'de', 'es']) for (const word of Object.values(DAYS_ALL[lang])) {
      currentLang = lang;
      const units = breathingUnits(drawable(word));
      ctx.font = resolveFont(labelFontSize(units));
      if (units.reduce((w, u) => w + ctx.measureText(u).width, 0) > W * 0.92) bad.push(`${word} too wide in ${font}`);
    }
  }
  return bad;
}"""


async def check_settings(browser):
    """Fonts, clock settings and the share link. Returns a list of problems."""
    ctx = await browser.new_context(viewport={"width": 390, "height": 844})
    page = await ctx.new_page()
    await page.goto(PAGE.as_uri())
    problems = await page.evaluate(FONTS_FIT)

    await page.reload()
    await page.click("#settingsBtn")
    await page.click("#fontBtn")
    await page.click('[data-font="Bodoni Moda"]')
    await page.evaluate("hour24Toggle.click()")
    link = await page.evaluate("linkToLook()")
    await page.evaluate("clockToggle.click()")
    await page.reload()
    if await page.evaluate("[fontName, hour24, showClock].join()") != "Bodoni Moda,false,false":
        problems.append("settings not remembered after a reload")
    if await page.is_visible("#datetime"):
        problems.append("clock still showing when switched off")
    await ctx.close()

    ctx = await browser.new_context(reduced_motion="reduce")
    page = await ctx.new_page()
    await page.goto(PAGE.as_uri() + "#" + link.split("#")[1].replace("move=0", "move=1"))
    if await page.evaluate("[fontName, hour24, showClock, animated].join()") != "Bodoni Moda,false,true,false":
        problems.append("shared link did not open the same look")
    if await page.evaluate(f"localStorage.getItem('{KEY}')"):
        problems.append("opening a shared link changed saved settings")
    if not (await page.inner_text("#dt-time")).endswith(("AM", "PM")):
        problems.append("12-hour time has no AM or PM")
    await ctx.close()
    return problems


async def main():
    failures = []
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for size, (w, h) in SIZES.items():
            for lang in LANGS:
                for animated in (False, True):
                    ctx = await browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
                    page = await ctx.new_page()
                    problems = []
                    page.on("pageerror", lambda e: problems.append(f"error: {e}"))
                    page.on("request", lambda r: problems.append(f"request: {r.url}")
                            if not r.url.startswith(("file:", "data:")) else None)
                    await page.goto(PAGE.as_uri())
                    state = {"currentLang": lang, "animated": animated}
                    await page.evaluate(f"localStorage.setItem('{KEY}', JSON.stringify({json.dumps(state)}))")
                    await page.reload()
                    await page.wait_for_timeout(1500)
                    ink = await page.evaluate(INK_WIDTH)
                    if ink["right"] < 0:
                        problems.append("nothing drawn")
                    elif ink["left"] <= 1 or ink["right"] >= ink["width"] - 2:
                        problems.append(f"word touches the edge ({ink['left']}-{ink['right']} of {ink['width']})")
                    label = f"{size:15} {lang} {'breathing' if animated else 'still'}"
                    print(("FAIL " if problems else "ok   ") + label, *problems)
                    failures += [label] if problems else []
                    await ctx.close()
        problems = await check_settings(browser)
        print(("FAIL " if problems else "ok   ") + "fonts, clock settings and share link", *problems)
        failures += problems
        await browser.close()
    if failures:
        sys.exit(f"\n{len(failures)} failed")
    print("\nAll good")


if __name__ == "__main__":
    asyncio.run(main())
