"""Renders the store listing images from the raw captures in store/raw.

    python store/make.py

Writes store/icon-512.png, store/feature-graphic-1024x500.png, store/social-1200x630.png and
store/screenshots/phone-N-*.png (1080x1920). Each image is an HTML page drawn by headless Edge
(no window), with its own throwaway profile so it never touches a running browser.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STORE = Path(__file__).resolve().parent
RAW = STORE / "raw"
EDGE_PLACES = [
    Path("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"),
    Path("C:/Program Files/Microsoft/Edge/Application/msedge.exe"),
    Path("C:/Program Files/Google/Chrome/Application/chrome.exe"),
]

SLATE = "#263238"
GREEN = "#3DDC84"

# The launcher icon's glyph (app/src/main/res/drawable/ic_launcher_foreground.xml), 108-unit grid.
GLYPH = """
<path d="M32.8,46.8 A30,30 0 0 1 75.2,46.8" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>
<path d="M41.3,55.3 A18,18 0 0 1 66.7,55.3" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>
<circle cx="54" cy="68" r="5" fill="{c}"/>
""".format(c=GREEN)


def glyph(size: int, view: str = "24 24 60 60") -> str:
    return '<svg width="%d" height="%d" viewBox="%s">%s</svg>' % (size, size, view, GLYPH)


BASE = """<!doctype html><meta charset="utf-8"><style>
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: %(w)dpx; height: %(h)dpx; overflow: hidden; }
body { font-family: "Segoe UI", Roboto, Arial, sans-serif; color: #fff;
  background: radial-gradient(1200px 900px at 85%% -10%%, rgba(61,220,132,.20), transparent 60%%),
              radial-gradient(1000px 900px at -10%% 110%%, rgba(61,220,132,.10), transparent 60%%),
              linear-gradient(160deg, #1b2428, #263238 55%%, #1d272c); }
h1 { font-weight: 700; letter-spacing: -1px; line-height: 1.08; }
p { color: #b5c3ca; line-height: 1.3; }
b { color: %(green)s; font-weight: 700; }
.badge { background: #1a2327; border-radius: 28%%; display: flex; align-items: center; justify-content: center;
  box-shadow: 0 20px 60px rgba(0,0,0,.45), inset 0 0 0 2px rgba(255,255,255,.06); }
%(css)s
</style>%(body)s"""

PHONE_CSS = """
.top { padding: 110px 80px 0; height: 500px; }
h1 { font-size: 84px; }
p { font-size: 40px; margin-top: 26px; }
.phone { position: absolute; left: 150px; top: 540px; width: 780px; border-radius: 64px; padding: 16px;
  background: #0b1013; box-shadow: 0 40px 120px rgba(0,0,0,.6), inset 0 0 0 2px rgba(255,255,255,.08); }
.phone img { display: block; width: 100%; border-radius: 50px; }
"""


def device_slide(title: str, sub: str, shot: str) -> str:
    return '<div class="top"><h1>%s</h1><p>%s</p></div><div class="phone"><img src="%s"></div>' % (
        title, sub, (RAW / shot).as_uri())


PATH_CSS = """
.top { padding: 110px 80px 0; }
h1 { font-size: 84px; }
p { font-size: 40px; margin-top: 26px; }
.col { position: absolute; left: 80px; right: 80px; top: 600px; }
.label { font-size: 30px; letter-spacing: 4px; text-transform: uppercase; color: #7f9099; margin-bottom: 26px; }
.chip { font-size: 48px; padding: 42px 44px; border-radius: 30px; background: rgba(255,255,255,.06);
  color: #93a4ac; margin-bottom: 24px; display: flex; justify-content: space-between; }
.chip span { color: #5d6d75; }
.chip.last { color: #fff; }
.one { margin-top: 30px; display: flex; align-items: center; gap: 44px; padding: 56px 44px;
  border-radius: 40px; background: rgba(61,220,132,.12); box-shadow: inset 0 0 0 3px rgba(61,220,132,.55); }
.one .badge { width: 190px; height: 190px; flex: none; }
.one div.t { font-size: 54px; font-weight: 700; line-height: 1.15; }
.one div.t small { display: block; font-size: 36px; font-weight: 400; color: #b5c3ca; margin-top: 10px; }
"""

PATH_BODY = """
<div class="top"><h1>The long way,<br>replaced</h1>
<p>A home-screen shortcut to a screen Android keeps deep inside Settings.</p></div>
<div class="col">
  <div class="label">Before</div>
  <div class="chip">Settings <span>&rsaquo;</span></div>
  <div class="chip">System <span>&rsaquo;</span></div>
  <div class="chip">Developer options <span>&rsaquo;</span></div>
  <div class="chip last">Wireless debugging</div>
  <div class="label" style="margin-top:84px">Now</div>
  <div class="one"><div class="badge">%s</div>
    <div class="t">Tap the icon<small>and read your pairing code and port</small></div></div>
</div>""" % glyph(150)

FACTS_CSS = """
.top { padding: 110px 80px 0; }
h1 { font-size: 84px; }
p { font-size: 40px; margin-top: 26px; }
.badge.big { position: absolute; left: 80px; top: 540px; width: 340px; height: 340px; }
.facts { position: absolute; left: 80px; right: 80px; top: 990px; }
.fact { padding: 62px 0; border-top: 2px solid rgba(255,255,255,.10); }
.fact h2 { font-size: 56px; font-weight: 700; }
.fact div { font-size: 38px; color: #b5c3ca; margin-top: 12px; line-height: 1.3; }
"""

FACTS_BODY = """
<div class="top"><h1>Does one thing.<br>Asks for nothing.</h1>
<p>Built for developers who pair over Wi-Fi every day.</p></div>
<div class="badge big">%s</div>
<div class="facts">
  <div class="fact"><h2><b>No permissions</b></h2><div>It only opens a Settings screen for you.</div></div>
  <div class="fact"><h2><b>No ads, no accounts</b></h2><div>No network access at all.</div></div>
  <div class="fact"><h2><b>No screen of its own</b></h2><div>Unless Developer options is off, when it shows you how to turn it on.</div></div>
</div>""" % glyph(272)

WIDE_CSS = """
body { display: flex; align-items: center; padding: 0 %(pad)dpx; gap: %(gap)dpx; }
.badge { width: %(badge)dpx; height: %(badge)dpx; flex: none; }
h1 { font-size: %(h1)dpx; }
p { font-size: %(p)dpx; margin-top: 18px; }
"""


def wide(badge: int, h1: int, p: int, pad: int, gap: int):
    css = WIDE_CSS % dict(badge=badge, h1=h1, p=p, pad=pad, gap=gap)
    body = ('<div class="badge">%s</div><div><h1>Wireless Debug<br>Shortcut</h1>'
            '<p>One tap to <b>Wireless debugging</b></p></div>') % glyph(int(badge * 0.8))
    return css, body


ICON_PAGE = ("<!doctype html><style>*{margin:0}html,body{width:512px;height:512px;overflow:hidden;background:%s}"
             "</style>%s") % (SLATE, glyph(512, "12 12 84 84"))


def pages():
    """(output path, width, height, html) for every image."""
    def page(w, h, css, body):
        return BASE % dict(w=w, h=h, green=GREEN, css=css, body=body)

    shots = STORE / "screenshots"
    yield shots / "phone-1-one-tap.png", 1080, 1920, page(1080, 1920, PHONE_CSS, device_slide(
        "One tap to<br>Wireless debugging", "Your IP address, port and pairing code, without the trip through Settings.",
        "wireless-on.png"))
    yield shots / "phone-2-the-long-way.png", 1080, 1920, page(1080, 1920, PATH_CSS, PATH_BODY)
    yield shots / "phone-3-guide.png", 1080, 1920, page(1080, 1920, PHONE_CSS, device_slide(
        "Developer options off?<br>It shows you how", "Turn it on once and the shortcut carries on by itself.",
        "guide-dark.png"))
    yield shots / "phone-4-light-theme.png", 1080, 1920, page(1080, 1920, PHONE_CSS, device_slide(
        "Light or dark,<br>like your phone", "The guide follows the system theme.", "guide-light.png"))
    yield shots / "phone-5-nothing-else.png", 1080, 1920, page(1080, 1920, FACTS_CSS, FACTS_BODY)
    yield STORE / "feature-graphic-1024x500.png", 1024, 500, page(1024, 500, *wide(240, 68, 34, 90, 64))
    yield STORE / "social-1200x630.png", 1200, 630, page(1200, 630, *wide(300, 82, 40, 100, 76))
    yield STORE / "icon-512.png", 512, 512, ICON_PAGE


def main() -> int:
    edge = next((place for place in EDGE_PLACES if place.is_file()), None)
    if edge is None:
        print("make: no Edge or Chrome found", file=sys.stderr)
        return 1
    work = Path(tempfile.mkdtemp(prefix="wds-store-"))
    try:
        for out, width, height, html in pages():
            out.parent.mkdir(parents=True, exist_ok=True)
            source = work / (out.stem + ".html")
            source.write_text(html, encoding="utf-8")
            subprocess.run([str(edge), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=1", "--user-data-dir=" + str(work / "profile"),
                            "--window-size=%d,%d" % (width, height), "--screenshot=" + str(out),
                            source.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("make: wrote", out.relative_to(STORE.parent))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
