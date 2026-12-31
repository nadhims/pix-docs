"""UI Editor pictures for the docs, taken from a dashboard running on this computer (never the live site).

Run the API locally on a copy of the dev database, with the photo storage pointed at a dead address, then:
  DASH_URL=http://localhost:5391 DASH_USER=... DASH_PASSWORD_FILE=<file> DASH_UI=/dashboard/<slug>/pix-design/ui \
    python3 scripts/shots/tutorials/editor_shots.py [shot ...]
The account needs three projects: Sunny Side Booth (New Project's own choices: Light, Photo + Decor), Sunny Side Studio
(the same with Studio ticked) and Sunny Side Cash (Look: Classic, with F13 as the only session trigger).
The booth shots also need DASH_BOOTH and DASH_GROUP (ids of a booth on Sunny Side Booth and of a Multi-Booth group) and a
project named Sunny Side Newspaper.
Makes the plain pictures (static/img/docs/pix-design-*.webp) and the numbered ones the guides use.
"""
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from pr0_shots import DOCS, STEPS, TMP  # noqa: E402
from markers import draw_markers  # noqa: E402

BOOTH, STUDIO, CASH = "Sunny Side Booth", "Sunny Side Studio", "Sunny Side Cash"
COIN = "tutorials-connect-a-coin-or-card-reader--pix-design"
LOOK = "tutorials-customise-kiosk-screens--pix-design"
SAVE = "row:Save"
# picture -> project, page in the list, window height, {output: [(step number, what to mark, badge side)]}, plain picture?
SHOTS = {
    "start": (BOOTH, "Start", 1300, {
        f"{LOOK}-ui-editor-start": [(1, "row:Page Background", "left"), (2, "row:Session Trigger", "left"), (3, "row:Idle Timeout", "left")],
        "guides-branding-your-booth--pix-design-ui-editor-start": [(2, "page:Start", "right"), (3, "row:Type", "left"), (5, SAVE, "below")],
    }, True),
    "start-cash": (CASH, "Start", 1300, {f"{COIN}-ui-editor-start": [(3, "row:F13", "left")]}, False),
    "payment": (BOOTH, "Payment", 1000, {
        f"{COIN}-ui-editor-payment": [(1, "page:Payment", "right"), (2, "rows:QR Pay..Voucher", "left"), (3, "row:Advanced mode", "left"), (4, "row:Enabled in session flow", "left")],
        "tutorials-accept-payments--ui-editor-payment": [(1, "page:Payment", "right"), (2, "rows:QR Pay..Voucher", "left"), (3, "row:Enabled in session flow", "left"), (4, SAVE, "below")],
        f"{LOOK}-ui-editor-payment": [(1, "page:Payment", "right"), (3, "rows:Inactivity..On timeout", "left")],
    }, True),
    "templates": (BOOTH, "Templates", 900, {f"{LOOK}-ui-editor-templates": []}, True),
    "capture": (BOOTH, "Capture", 900, {
        f"{LOOK}-ui-editor-capture": [(1, "page:Capture", "right"), (2, "row:Session Time", "left")],
        "tutorials-use-a-button-box--ui-editor-button-keys": [(3, "page:Capture", "right"), (4, "rows:Button keys..Keep", "left")],
    }, True),
    "review": (BOOTH, "Review", 900, {
        "tutorials-review-and-retake--ui-editor-review-settings": [(1, "page:Review", "right"), (2, "rows:Auto-advance after review..Duration", "left"), (4, SAVE, "below")],
    }, False),
    "adjust": (BOOTH, "Adjust", 900, {
        "tutorials-review-and-retake--adjust-tab": [(1, "page:Adjust", "right"), (2, "row:Enabled in session flow", "left"), (3, SAVE, "below")],
    }, False),
    "sharing": (BOOTH, "Sharing", 900, {f"{LOOK}-ui-editor-sharing": []}, True),
    "share-buttons": (BOOTH, "Sharing", 1300, {
        "tutorials-email-my-photos--ui-editor-share-buttons": [(2, "page:Sharing", "right"), (3, "page:Share buttons (QR, AirDrop, Print)", "right"), (4, "row:Email", "left"), (5, SAVE, "below")],
    }, False),
    "studio-capture": (STUDIO, "Capture", 1100, {
        "tutorials-studio-mode--ui-editor-studio-session": [(1, "page:Capture", "right"), (2, "row:Session length", "left"), (3, "row:Max photos", "left"), (4, "row:Starts with", "left")],
    }, False),
    "assign": (STUDIO, "Assign photos", 1000, {
        "tutorials-studio-mode--assign-photos": [(1, "page:Assign photos", "right"), (2, "page:Template Slots", "right"), (3, SAVE, "below")],
    }, False),
}
NAME, CREATE = "css:#newProjectName", "css:#createProjectBtn"
TILE = "css:label:has(input[name=newProjectMode][value=%s])"
# New Project window: name typed, choices to click, {output: marks}, plain picture?
MODALS = {
    "new-ui-project-modal": ("", [], {f"{LOOK}-new-ui-project-modal": [(3, NAME, "left")]}, True),
    "studio": ("My Studio", ["newProjectMode][value=studio"], {
        "tutorials-studio-mode--new-project": [(1, NAME, "left"), (2, "css:label:has(input[name=newProjectOrientation][value=landscape])", "left"), (3, TILE % "studio", "above"), (4, CREATE, "above")]}, False),
    "newspaper": ("My Newspaper Booth", ["newProjectMode][value=newspaper"], {
        "tutorials-newspaper-session--new-project": [(1, NAME, "left"), (2, TILE % "newspaper", "right"), (3, CREATE, "above")]}, False),
    "decor": ("My Booth", ["newProjectLook][value=classic"], {
        "tutorials-notes-session--new-ui-project-notes": [(1, NAME, "left"), (2, TILE % "scratch", "above"), (3, CREATE, "above")]}, False),
}
LIST = {
    f"{LOOK}-ui-projects": [(1, "css:nav a:has-text('Pix Design'), aside a:has-text('Pix Design')", "right"), (2, "css:button:has-text('New Project')", "below")],
    "tutorials-studio-mode--pix-design-ui-projects": [(3, "css:button:has-text('Assign to booths')", "left")],
}
# A booth's and a group's UI Project tab: page, project saved there, list drawn open?, {output: marks}, plain?
TAB, BSAVE = "css:[data-tab=uiproject]", "css:#tab-uiproject form button"
PICK = "css:#shot-list"  # the select, or the open list drawn over it (a screenshot never has the browser's own list)
OPEN_JS = """(open) => {
  const s = document.querySelector('#tab-uiproject select');
  if (!open) { s.id = 'shot-list'; return; }
  const c = s.cloneNode(true), r = s.getBoundingClientRect();
  c.id = 'shot-list'; c.className = ''; c.size = s.querySelectorAll('option, optgroup').length; c.selectedIndex = s.selectedIndex;
  c.style.cssText = `position:absolute;z-index:99;left:${r.x + scrollX}px;top:${r.bottom + scrollY + 4}px;min-width:${r.width}px;padding:8px;border:1px solid #ddd;border-radius:8px;background:#fff;font:13px Inter,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.14);overflow:hidden`;
  document.body.append(c);
}"""
TABS = {
    "booth-tab": ("booth", BOOTH, True, {
        "tutorials-set-up-a-booth--booth-ui-project-tab": [(1, TAB, "above"), (2, PICK, "left"), (3, BSAVE, "above")],
        f"{LOOK.removesuffix('--pix-design')}--booth-ui-project-tab": [(2, PICK, "left"), (2, BSAVE, "above")],
        "tutorials-studio-mode--booth-ui-project-tab": [(1, PICK, "left"), (2, BSAVE, "above")]}, True),
    "booth-newspaper": ("booth", "Sunny Side Newspaper", False, {
        "tutorials-newspaper-session--booth-ui-project": [(1, TAB, "above"), (2, PICK, "left")]}, False),
    "group-tab": ("group", BOOTH, False, {
        "tutorials-multi-booth-group--group-ui-project": [(2, TAB, "above"), (2, PICK, "left")]}, False),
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
    url, only = os.environ["DASH_URL"], sys.argv[1:]
    assert urlparse(url).hostname in ("localhost", "127.0.0.1"), "DASH_URL must be this computer"
    ui = url + os.environ["DASH_UI"]
    with sync_playwright() as p:
        pg = p.chromium.launch(channel="chrome").new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        pg.goto(f"{url}/Account/Login")
        pg.fill("input[name=Username]", os.environ["DASH_USER"])
        pg.fill("input[name=Password]", Path(os.environ["DASH_PASSWORD_FILE"]).read_text())
        pg.keyboard.press("Enter")
        pg.wait_for_load_state("networkidle")
        pg.goto(ui)
        if pg.get_by_role("button", name="Decline").is_visible():
            pg.get_by_role("button", name="Decline").click()
        ids = {n: re.search(r"[0-9a-f-]{36}", pg.locator(f'a[href*="/pix-design/ui/"]:has-text("{n}")').first.get_attribute("href"))[0]
               for n in (BOOTH, STUDIO, CASH)}

        def box(what):
            kind, label = what.split(":", 1)
            if kind == "rows":
                a, b = (box(f"row:{x}") for x in label.split(".."))
                return [a[0], a[1], max(a[2], b[2]), b[1] + b[3] - a[1]]
            if kind == "css":
                r = next((b for b in (e.bounding_box() for e in pg.locator(label).all()) if b and b["width"]), None)
                r = r and [r["x"], r["y"], r["width"], r["height"]]
            else:
                r = pg.evaluate(BOX_JS, [label, kind == "page"])
            assert r, f"not on screen: {what}"
            r = [round(v * 2) for v in r]
            return [r[0] - 8, r[1] - 6, min(r[2] + 16, 2874 - r[0]), r[3] + 12]

        def keep(name, outs, plain):
            png = str(TMP / f"{name}.png")
            pg.screenshot(path=png)
            if plain:
                Image.open(png).convert("RGB").save(DOCS / f"pix-design-{plain}.webp", quality=88)
            for out, marks in outs.items():
                draw_markers(png, str(STEPS / f"{out}.webp"), [{"n": n, "box": box(w), "side": s} for n, w, s in marks])
            print("made", name, len(outs), flush=True)

        for name, (project, page, height, outs, plain) in SHOTS.items():
            if only and name not in only:
                continue
            pg.set_viewport_size({"width": 1440, "height": height})
            pg.goto(f"{ui}/{ids[project]}")
            pg.wait_for_timeout(3000)
            pg.locator(f'text="{page}"').first.click()
            pg.wait_for_timeout(1500)
            layers = lambda: pg.mouse.click(60, height - 16)  # noqa: E731  (closed, it is the bar at the bottom left)
            if name == "assign":
                layers()
            if name == "share-buttons":
                layers()
                pg.wait_for_timeout(400)
                next(e for e in pg.locator("text=/^Share buttons/").all() if e.is_visible() and e.bounding_box()["x"] < 230).click()
                pg.wait_for_timeout(600)
                next(e for e in pg.get_by_text("Block settings").all() if e.is_visible()).click()
            pg.wait_for_timeout(700)
            keep(name, outs, f"ui-editor-{name}" if plain else None)

        pg.set_viewport_size({"width": 1440, "height": 1250})
        for name, (typed, clicks, outs, plain) in MODALS.items():
            if only and name not in only:
                continue
            pg.goto(ui)
            pg.get_by_role("button", name="New Project").first.click()
            pg.wait_for_timeout(800)
            pg.fill("#newProjectName", typed)
            for c in clicks:
                pg.evaluate("(s) => document.querySelector(`input[name=${s}]`).click()", c)
            pg.wait_for_timeout(1500)
            keep(name, outs, name if plain else None)
        pg.set_viewport_size({"width": 1440, "height": 1000})
        for name, (kind, project, opened, outs, plain) in TABS.items():
            if only and name not in only:
                continue
            page = f"{ui.split('/pix-design')[0]}/booths/" + (os.environ["DASH_BOOTH"] if kind == "booth" else "group/" + os.environ["DASH_GROUP"])
            pg.goto(page)
            show = lambda: (pg.evaluate("() => document.getElementById('modal-pair-prompt')?.remove()"),  # noqa: E731
                            pg.click("[data-tab=uiproject]"), pg.wait_for_timeout(500))
            show()
            value = pg.locator("#tab-uiproject select option", has_text=project).first.get_attribute("value")
            pg.select_option("#tab-uiproject select", value)
            pg.click("#tab-uiproject form button")
            pg.wait_for_load_state("networkidle")
            pg.goto(page)  # again, without the "assigned" note
            show()
            pg.evaluate(OPEN_JS, opened)
            keep(name, outs, None)
            if plain:
                Image.open(TMP / f"{name}.png").convert("RGB").save(DOCS / "booth-ui-project-tab.webp", quality=88)
        if not only or "ui-projects" in only:
            pg.set_viewport_size({"width": 1440, "height": 900})
            pg.goto(ui)
            pg.wait_for_timeout(1500)
            keep("ui-projects", LIST, "ui-projects")


main()
