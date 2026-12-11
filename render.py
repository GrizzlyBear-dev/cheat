#!/usr/bin/env python3
"""cheat.md → PNG-Hintergrund (schlicht grau, zwei Spalten).

Aufruf: render.py <cheat.md> <ausgabe.png> [breite höhe]
Baut eine HTML-Seite und lässt Chrome/Chromium headless einen Screenshot machen.
Nur Standardbibliothek.
"""
import html, os, pathlib, re, shutil, subprocess, sys, tempfile

W, H = 1920, 1200

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{background:#161616;font-family:'DejaVu Sans Mono',monospace;color:#bdbdbd}
h1{position:absolute;left:5.7vw;top:6.6vh;font-size:15px;letter-spacing:.35em;color:#555;font-weight:normal}
#list{position:absolute;left:5.7vw;right:5.7vw;top:10.8vh;bottom:7.5vh;
      column-count:2;column-gap:6.25vw;column-fill:auto;list-style:none;font-size:var(--fs,15px)}
li{display:grid;grid-template-columns:3.4em minmax(0,44%%) 1fr;line-height:1.9;break-inside:avoid}
li.note{grid-template-columns:3.4em 1fr}
.id{color:#555}.cmd{color:#e6e6e6;overflow-wrap:anywhere;padding-right:1em}.txt{color:#7a7a7a}
li.note .txt{color:#d0d0d0}
.empty{position:absolute;left:5.7vw;top:10.8vh;color:#444;font-size:15px}
"""

FIT = """<script>
const l=document.getElementById('list');let fs=Math.max(11,Math.round(innerWidth/128));l.style.setProperty('--fs',fs+'px');
while(l && l.scrollWidth>l.clientWidth+2 && fs>8){fs-=.5;l.style.setProperty('--fs',fs+'px');}
</script>"""


def entries(path):
    for raw in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d{3})\s+(.*)$", raw.strip())
        if not m:
            continue
        cid, rest = m.groups()
        if " # " in rest:
            cmd, note = rest.rsplit(" # ", 1)
            yield cid, cmd.strip(), note.strip()
        else:
            yield cid, None, rest.strip()


def page(path, w, h):
    rows = []
    for cid, cmd, note in entries(path):
        e = html.escape
        if cmd is None:
            rows.append(f'<li class="note"><span class="id">{cid}</span><span class="txt">{e(note)}</span></li>')
        else:
            rows.append(f'<li><span class="id">{cid}</span><span class="cmd">{e(cmd)}</span>'
                        f'<span class="txt">{e(note)}</span></li>')
    body = '<h1>CHEAT</h1>'
    body += f'<ul id="list">{"".join(rows)}</ul>{FIT}' if rows else \
            '<div class="empty">cheat add \'befehl # erklärung\'</div>'
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS % {"w": w, "h": h}}</style>'
            f'</head><body>{body}</body></html>')


def browser():
    for b in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(b):
            return b
    sys.exit("render.py: kein Chrome/Chromium gefunden")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], os.path.abspath(sys.argv[2])
    w, h = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) >= 5 else (W, H)
    profile = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "cheat", "chrome")
    os.makedirs(profile, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        f = os.path.join(tmp, "cheat.html")
        pathlib.Path(f).write_text(page(src, w, h), encoding="utf-8")
        subprocess.run([browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--user-data-dir={profile}", f"--window-size={w},{h}",
                        f"--screenshot={out}", f"file://{f}"],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    if not os.path.getsize(out):
        sys.exit("render.py: leeres Bild")


if __name__ == "__main__":
    main()
