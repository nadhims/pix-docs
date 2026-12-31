"""UI Editor pictures for the docs, taken from a dashboard running on this computer (never the live site).

Run the API locally on a copy of the dev database, with the photo storage pointed at a dead address, then:
  DASH_URL=http://localhost:5391 DASH_USER=... DASH_PASSWORD_FILE=<file> DASH_EDITOR=/dashboard/<slug>/pix-design/ui/<project id> \
    python3 scripts/shots/tutorials/editor_shots.py
Makes the plain pictures (static/img/docs/pix-design-ui-editor-*.webp) and the numbered ones the guides use.
"""
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pr0_shots import DOCS, STEPS, TMP  # noqa: E402
from markers import draw_markers  # noqa: E402

COIN = "tutorials-connect-a-coin-or-card-reader--pix-design-ui-editor"
LOOK = "tutorials-customise-kiosk-screens--pix-design-ui-editor"
# picture -> page in the list, window height, {output: [(step number, what to mark, badge side)]}
SHOTS = {
    "start": ("Start", 1230, {
        f"{COIN}-start": [(3, "row:F13", "left")],
        f"{LOOK}-start": [(1, "row:Page Background", "left"), (2, "row:Session Trigger", "left"), (3, "row:Idle Timeout", "left")],
        "guides-branding-your-booth--pix-design-ui-editor-start": [(2, "page:Start", "right"), (3, "row:Type", "left"), (5, "row:Save", "below")],
    }),
    "payment": ("Payment", 900, {
        f"{COIN}-payment": [(1, "page:Payment", "right"), (2, "rows:QR Pay..Voucher", "left"), (3, "row:Advanced mode", "left"), (4, "row:Enabled in session flow", "left")],
        "tutorials-accept-payments--ui-editor-payment": [(1, "page:Payment", "right"), (2, "rows:QR Pay..Voucher", "left"), (3, "row:Enabled in session flow", "left"), (4, "row:Save", "below")],
        f"{LOOK}-payment": [(1, "page:Payment", "right"), (3, "row:Timer", "left")],
    }),
    "templates": ("Templates", 900, {f"{LOOK}-templates": []}),
    "capture": ("Capture", 900, {
        f"{LOOK}-capture": [(1, "page:Capture", "right"), (2, "row:Session Time", "left")],
        "tutorials-use-a-button-box--ui-editor-button-keys": [(3, "page:Capture", "right"), (4, "rows:Button keys..Keep", "left")],
    }),
    "review": ("Review", 900, {
        "tutorials-review-and-retake--ui-editor-review-settings": [(1, "page:Review", "right"), (2, "rows:Auto-advance after review..Duration", "left"), (3, "rows:Retake button..Photo counter", "left"), (4, "row:Save", "below")],
    }),
    "adjust": ("Adjust", 900, {
        "tutorials-review-and-retake--adjust-tab": [(1, "page:Adjust", "right"), (2, "row:Enabled in session flow", "left"), (3, "row:Save", "below")],
    }),
    "sharing": ("Sharing", 900, {f"{LOOK}-sharing": []}),
}
# The label's own row: the widest ancestor that is still one row high.
BOX_JS = """([label, left]) => {
  const own = (e) => [...e.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent).join('').trim().toLowerCase();
  const hit = [...document.querySelectorAll('body *')].find((e) => {
    const r = e.getBoundingClientRect();
    return own(e) === label.toLowerCase() && r.width && r.height && (left ? r.x < 230 : r.x > 1100);
  });
  if (!hit) return null;
  let box = hit.getBoundingClientRect();
  for (let p = hit.parentElement; p; p = p.parentElement) {
    const r = p.getBoundingClientRect();
    if (r.height > 56 || r.width > 290) break;
    box = r;
  }
  return [box.x, box.y, box.width, box.height];
}"""


def main():
    url = os.environ["DASH_URL"]
    assert urlparse(url).hostname in ("localhost", "127.0.0.1"), "DASH_URL must be this computer"
    with sync_playwright() as p:
        pg = p.chromium.launch(channel="chrome").new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        pg.goto(f"{url}/Account/Login")
        pg.fill("input[name=Username]", os.environ["DASH_USER"])
        pg.fill("input[name=Password]", Path(os.environ["DASH_PASSWORD_FILE"]).read_text())
        pg.keyboard.press("Enter")
        pg.wait_for_load_state("networkidle")

        def box(what):
            kind, label = what.split(":")
            if kind == "rows":
                a, b = (box(f"row:{x}") for x in label.split(".."))
                return [a[0], a[1], a[2], b[1] + b[3] - a[1]]
            r = pg.evaluate(BOX_JS, [label, kind == "page"])
            assert r, f"not on screen: {what}"
            r = [round(v * 2) for v in r]
            return [r[0] - 8, r[1] - 6, min(r[2] + 16, 2874 - r[0]), r[3] + 12]

        for name, (page, height, outs) in SHOTS.items():
            pg.set_viewport_size({"width": 1440, "height": height})
            pg.goto(url + os.environ["DASH_EDITOR"])
            pg.wait_for_timeout(3500)
            if pg.get_by_role("button", name="Decline").is_visible():
                pg.get_by_role("button", name="Decline").click()
            pg.locator(f'text="{page}"').first.click()
            pg.wait_for_timeout(1800)
            if name == "review" and not pg.get_by_text("Retake button", exact=True).is_visible():
                # The guide shows the built-in review: Advanced mode off. Never saved.
                x, y, w, h = pg.evaluate(BOX_JS, ["Advanced mode", False])
                pg.mouse.click(1405, y + h / 2)
                pg.wait_for_timeout(1500)
            png = str(TMP / f"{name}.png")
            pg.screenshot(path=png)
            if name not in ("review", "adjust"):  # no page uses these unmarked
                Image.open(png).convert("RGB").save(DOCS / f"pix-design-ui-editor-{name}.webp", quality=88)
            for out, marks in outs.items():
                draw_markers(png, str(STEPS / f"{out}.webp"), [{"n": n, "box": box(w), "side": s} for n, w, s in marks])
            print("made", name, len(outs))


main()
