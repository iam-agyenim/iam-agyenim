"""Build the animated macOS-style desktop SVG and folder icons for the profile README.

Run:  python3 scripts/build_desktop.py
Writes assets/desktop.svg and assets/folder-*.svg. Standard library only.
Everything is drawn here (no Apple artwork, logos or wallpapers are used).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BLUE, ORANGE = "#2a78d6", "#eb6834"
W, H = 1200, 720

# Desktop icons: (label line 1, label line 2, kind)
DESKTOP_ICONS = [
    [("AI-News", "Platform", "folder"), ("aircraft-belt", "defects", "folder"),
     ("graphloc", "", "folder"), ("wisp-app", "", "folder")],
    [("Disco-House", "", "folder"), ("RGB-STORY", "", "folder"),
     ("about_me.txt", "", "txt"), ("piano.mid", "", "mid")],
]

# Results widget rows: (label, value, fraction for the bar)
RESULTS = [
    ("BBC News accuracy", "99.1%", 0.991),
    ("Live 2026 headlines", "77%", 0.77),
    ("Belt-defect F1 (cross-val)", "0.751", 0.751),
    ("Defects caught in top 5%", "89%", 0.89),
]

# Dock: (glyph, gradient from, gradient to, title for screen readers)
DOCK = [
    (">_", "#2b2f36", "#111318", "Terminal"),
    ("Py", "#3c78aa", "#24527a", "Python"),
    ("PT", "#ee4c2c", "#b9341d", "PyTorch"),
    ("sk", "#f89939", "#d9701c", "scikit-learn"),
    ("sp", "#09a3d5", "#0b6e8f", "spaCy"),
    ("HF", "#ffcc4d", "#f59e0b", "Hugging Face"),
    ("API", "#05998b", "#047a6f", "FastAPI"),
    ("Re", "#20232a", "#61dafb", "React"),
    ("TS", "#3178c6", "#235a97", "TypeScript"),
    ("St", "#ff4b4b", "#c93636", "Streamlit"),
    ("CP", "#7b5cd6", "#4f36a3", "CircuitPython"),
    ("♪", "#fb5c74", "#d9304c", "Piano"),
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def folder_shape(x: float, y: float, w: float = 74) -> str:
    h = w * 0.74
    tab = (f'<path d="M{x} {y + 8} q0 -8 8 -8 h{w * 0.3} l8 8 h{w * 0.7 - 24} q8 0 8 8 v6 h-{w} z" '
           f'fill="url(#folderBack)"/>')
    body = f'<rect x="{x}" y="{y + 12}" width="{w}" height="{h - 12}" rx="7" fill="url(#folderFront)"/>'
    line = f'<rect x="{x + 1}" y="{y + 12}" width="{w - 2}" height="1.5" fill="#ffffff" opacity=".55"/>'
    return tab + body + line


def doc_shape(x: float, y: float, kind: str) -> str:
    w, h = 54, 66
    x += 10
    page = (f'<path d="M{x} {y} h{w - 14} l14 14 v{h - 14} h-{w} z" fill="#fbfbfd" stroke="#d6d6db"/>'
            f'<path d="M{x + w - 14} {y} v14 h14" fill="#e7e7ec" stroke="#d6d6db"/>')
    if kind == "txt":
        lines = "".join(f'<rect x="{x + 9}" y="{y + 24 + i * 8}" width="{w - 20 - (i % 2) * 10}" height="2.5" '
                        f'rx="1" fill="#a7a7b0"/>' for i in range(5))
        return page + lines
    keys = "".join(f'<rect x="{x + 8 + i * 6}" y="{y + 30}" width="5" height="24" fill="#fff" stroke="#888" '
                   f'stroke-width=".6"/>' for i in range(7))
    blacks = "".join(f'<rect x="{x + 12 + i * 6}" y="{y + 30}" width="3" height="14" fill="#222"/>'
                     for i in (0, 1, 3, 4, 5))
    return page + keys + blacks + f'<text x="{x + w / 2}" y="{y + 22}" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{ORANGE}" font-weight="700">MIDI</text>'


def widget(x, y, w, h, inner: str) -> str:
    return (f'<g filter="url(#shadow)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#141821" '
            f'fill-opacity=".78" stroke="#ffffff" stroke-opacity=".08"/></g>{inner}')


def desktop() -> str:
    parts = []
    # ---------- wallpaper: Abu Dhabi dunes at dusk
    parts.append(f"""
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="700" cy="455" r="170" fill="url(#sunGlow)"/>
<circle cx="700" cy="455" r="46" fill="#ffd9a0" opacity=".95"/>
<path d="M0 470 C 160 430 300 440 430 468 S 700 500 860 455 S 1080 420 1200 450 V720 H0 Z" fill="#d9774a"/>
<path d="M0 520 C 180 480 320 500 520 530 S 860 560 1000 515 S 1140 490 1200 505 V720 H0 Z" fill="#b65a36"/>
<path d="M0 590 C 220 545 420 575 620 600 S 960 625 1200 575 V720 H0 Z" fill="#8a3f26"/>
<path d="M0 650 C 260 620 520 650 760 665 S 1060 650 1200 640 V720 H0 Z" fill="#5f2a1a"/>
""")
    # ---------- menu bar
    menu = "".join(
        f'<text x="{x}" y="22" font-family="{SANS}" font-size="14" fill="#fff" '
        f'font-weight="{700 if i == 0 else 400}">{t}</text>'
        for i, (t, x) in enumerate([("Finder", 52), ("File", 116), ("Edit", 156), ("View", 197),
                                    ("Go", 242), ("Window", 272), ("Help", 335)])
    )
    parts.append(f"""
<rect width="{W}" height="32" fill="#0b1220" fill-opacity=".45"/>
<circle cx="26" cy="16" r="9" fill="none" stroke="#fff" stroke-width="2"/>
<text x="26" y="20.5" text-anchor="middle" font-family="{SANS}" font-size="11" font-weight="800" fill="#fff">R</text>
{menu}
<g fill="#fff">
  <path d="M905 20 a10 10 0 0 1 16 0 l-2 2 a7 7 0 0 0 -12 0 z M909 23 a5 5 0 0 1 8 0 l-4 4 z"/>
  <rect x="936" y="10" width="24" height="12" rx="3" fill="none" stroke="#fff" stroke-width="1.5"/>
  <rect x="938.5" y="12.5" width="15" height="7" rx="1.5"/>
  <rect x="961" y="13.5" width="2" height="5" rx="1"/>
</g>
<text x="1176" y="21" text-anchor="end" font-family="{SANS}" font-size="14" fill="#fff">Abu Dhabi  ·  he/him</text>
""")
    # ---------- widgets
    parts.append(widget(28, 52, 372, 176, f"""
<text x="52" y="84" font-family="{MONO}" font-size="13" fill="#9aa4b2">~/about</text>
<text x="52" y="124" font-family="{SANS}" font-size="31" font-weight="700" fill="#fff" letter-spacing="-.5">Richmond</text>
<text x="52" y="160" font-family="{SANS}" font-size="31" font-weight="700" fill="#fff" letter-spacing="-.5">Agyenim-Boateng</text>
<text x="52" y="190" font-family="{SANS}" font-size="15" fill="#d6dbe3">AI engineering × interactive media</text>
<text x="52" y="212" font-family="{SANS}" font-size="14" fill="#9aa4b2">NYU Abu Dhabi · singer &amp; pianist</text>
"""))
    rows = []
    for i, (label, value, frac) in enumerate(RESULTS):
        y = 296 + i * 38
        color = BLUE if i % 2 == 0 else ORANGE
        rows.append(
            f'<text x="52" y="{y}" font-family="{SANS}" font-size="14" fill="#d6dbe3">{esc(label)}</text>'
            f'<text x="376" y="{y}" text-anchor="end" font-family="{SANS}" font-size="16" font-weight="700" fill="#fff">{value}</text>'
            f'<rect x="52" y="{y + 9}" width="324" height="4" rx="2" fill="#ffffff" fill-opacity=".12"/>'
            f'<rect class="fill" style="animation-delay:{i * 0.25:.2f}s" x="52" y="{y + 9}" width="{324 * frac:.1f}" height="4" rx="2" fill="{color}"/>'
        )
    parts.append(widget(28, 244, 372, 186, f"""
<text x="52" y="272" font-family="{SANS}" font-size="13" font-weight="700" fill="{ORANGE}" letter-spacing=".5">MEASURED RESULTS</text>
{''.join(rows)}
"""))
    eq = "".join(
        f'<rect class="eq" style="animation-delay:{d}s" x="{332 + i * 9}" y="476" width="5" height="26" rx="2" fill="{ORANGE}"/>'
        for i, d in enumerate((0, .3, .15, .45))
    )
    parts.append(widget(28, 446, 372, 112, f"""
<rect x="46" y="464" width="76" height="76" rx="12" fill="url(#album)"/>
<text x="84" y="514" text-anchor="middle" font-family="{SANS}" font-size="36" fill="#fff">♪</text>
<text x="138" y="480" font-family="{MONO}" font-size="12" fill="#9aa4b2">NOW PLAYING</text>
<text x="138" y="502" font-family="{SANS}" font-size="17" font-weight="700" fill="#fff">graphloc</text>
<text x="138" y="522" font-family="{SANS}" font-size="13" fill="#d6dbe3">bug localization study · in progress</text>
<rect x="138" y="534" width="238" height="4" rx="2" fill="#ffffff" fill-opacity=".15"/>
<rect class="prog" x="138" y="534" width="100" height="4" rx="2" fill="#fff"/>
{eq}
"""))
    # ---------- sticky note
    parts.append(f"""
<g transform="rotate(-4 520 330)" filter="url(#shadow)">
  <rect x="440" y="250" width="190" height="160" fill="#fde68a"/>
  <rect x="440" y="250" width="190" height="20" fill="#fcd34d"/>
  <text x="456" y="298" font-family="{SANS}" font-size="15" font-weight="700" fill="#5b4a12">to do</text>
  <text x="456" y="324" font-family="{SANS}" font-size="14" fill="#5b4a12">✓ ship RSS drift test</text>
  <text x="456" y="348" font-family="{SANS}" font-size="14" fill="#5b4a12">◻ graphloc baselines</text>
  <text x="456" y="372" font-family="{SANS}" font-size="14" fill="#5b4a12">◻ practice piano</text>
</g>
""")
    # ---------- notification banner
    parts.append(f"""
<g class="notif" filter="url(#shadow)">
  <rect x="664" y="46" width="300" height="70" rx="16" fill="#1d2230" fill-opacity=".9" stroke="#ffffff" stroke-opacity=".1"/>
  <rect x="678" y="61" width="40" height="40" rx="9" fill="url(#album)"/>
  <text x="698" y="88" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="#fff">g</text>
  <text x="730" y="76" font-family="{SANS}" font-size="14" font-weight="700" fill="#fff">graphloc</text>
  <text x="950" y="76" text-anchor="end" font-family="{SANS}" font-size="12" fill="#9aa4b2">now</text>
  <text x="730" y="96" font-family="{SANS}" font-size="13" fill="#d6dbe3">Baselines in progress on SWE-bench</text>
</g>
""")
    # ---------- desktop icons (right side, top to bottom, like macOS)
    cols_x = [1100, 990]
    for c, col in enumerate(DESKTOP_ICONS):
        for r, (l1, l2, kind) in enumerate(col):
            x, y = cols_x[c] - 37, 140 + r * 112
            icon = folder_shape(x, y) if kind == "folder" else doc_shape(x, y - 4, kind)
            labels = (f'<text x="{x + 37}" y="{y + 76}" text-anchor="middle" font-family="{SANS}" font-size="13" '
                      f'font-weight="600" fill="#fff" filter="url(#textShadow)">{esc(l1)}</text>')
            if l2:
                labels += (f'<text x="{x + 37}" y="{y + 92}" text-anchor="middle" font-family="{SANS}" font-size="13" '
                           f'font-weight="600" fill="#fff" filter="url(#textShadow)">{esc(l2)}</text>')
            parts.append(f'<g>{icon}{labels}</g>')
    # ---------- dock
    n = len(DOCK)
    size, gap = 54, 12
    dock_w = n * size + (n - 1) * gap + 28
    dx = (W - dock_w) / 2
    parts.append(f'<rect x="{dx:.1f}" y="626" width="{dock_w}" height="78" rx="22" fill="#ffffff" fill-opacity=".22" '
                 f'stroke="#ffffff" stroke-opacity=".35"/>')
    loop = n * 1.1
    css_dock = []
    for i, (glyph, c1, c2, title) in enumerate(DOCK):
        x = dx + 14 + i * (size + gap)
        start = i / n * 100
        css_dock.append(
            f"@keyframes b{i}{{0%,{start:.1f}%{{transform:translateY(0)}}{start + 2.5:.1f}%{{transform:translateY(-16px)}}"
            f"{start + 5:.1f}%{{transform:translateY(0)}}{start + 6.5:.1f}%{{transform:translateY(-6px)}}"
            f"{start + 8:.1f}%,100%{{transform:translateY(0)}}}}"
            f".b{i}{{animation:b{i} {loop:.1f}s ease-in-out infinite}}"
        )
        fs = 20 if len(glyph) <= 2 else 15
        parts.append(
            f'<g class="b{i}"><title>{esc(title)}</title>'
            f'<defs><linearGradient id="d{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect x="{x:.1f}" y="638" width="{size}" height="{size}" rx="13" fill="url(#d{i})"/>'
            f'<rect x="{x:.1f}" y="638" width="{size}" height="{size / 2}" rx="13" fill="#fff" opacity=".12"/>'
            f'<text x="{x + size / 2:.1f}" y="{638 + size / 2 + fs * .36:.1f}" text-anchor="middle" font-family="{MONO if glyph == ">_" else SANS}" '
            f'font-size="{fs}" font-weight="800" fill="#fff">{esc(glyph)}</text></g>'
        )
        if i in (0, 1, 7, 11):
            parts.append(f'<circle cx="{x + size / 2:.1f}" cy="699" r="2.2" fill="#fff" opacity=".85"/>')

    css = (
        "".join(css_dock)
        + "@keyframes notif{0%,6%{transform:translateX(300px);opacity:0}12%,60%{transform:translateX(0);opacity:1}"
          "68%,100%{transform:translateX(300px);opacity:0}}.notif{animation:notif 10s ease-in-out infinite}"
        + "@keyframes eq{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}"
          ".eq{transform-box:fill-box;transform-origin:bottom;animation:eq .9s ease-in-out infinite}"
        + "@keyframes prog{0%{width:0}100%{width:238px}}.prog{animation:prog 30s linear infinite}"
        + "@keyframes fill{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}"
          ".fill{transform-box:fill-box;transform-origin:left;animation:fill 1.6s cubic-bezier(.2,.8,.2,1) both}"
        + "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
    )
    defs = f"""
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#16213e"/><stop offset=".38" stop-color="#3b3f78"/>
    <stop offset=".58" stop-color="#b8607a"/><stop offset=".7" stop-color="#f2a065"/>
  </linearGradient>
  <radialGradient id="sunGlow"><stop offset="0" stop-color="#ffd59a" stop-opacity=".85"/><stop offset="1" stop-color="#ffd59a" stop-opacity="0"/></radialGradient>
  <linearGradient id="folderBack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5aaef0"/><stop offset="1" stop-color="#3f93dc"/></linearGradient>
  <linearGradient id="folderFront" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0ff"/><stop offset="1" stop-color="#5fb4f5"/></linearGradient>
  <linearGradient id="album" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity=".35"/></filter>
  <filter id="textShadow" x="-20%" y="-40%" width="140%" height="180%"><feDropShadow dx="0" dy="1" stdDeviation="1.2" flood-color="#000" flood-opacity=".7"/></filter>
  <clipPath id="screen"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>"""
    label = ("A macOS-style desktop for Richmond Agyenim-Boateng, AI engineering and interactive media at NYU Abu Dhabi. "
             "Widgets show measured results: 99.1% accuracy on BBC News, 77% on live 2026 headlines, F1 0.751 for "
             "aircraft belt defects, 89% of defects caught in the top 5%. Desktop folders hold projects; the dock lists tools.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="{esc(label)}"><style>{css}</style>{defs}<g clip-path="url(#screen)">{"".join(parts)}</g></svg>\n')


def folder_icon(label: str) -> str:
    """Small standalone folder icon (used as clickable links in the README)."""
    defs = """<defs>
  <linearGradient id="folderBack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5aaef0"/><stop offset="1" stop-color="#3f93dc"/></linearGradient>
  <linearGradient id="folderFront" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0ff"/><stop offset="1" stop-color="#5fb4f5"/></linearGradient>
</defs>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 76" width="96" height="76" role="img" '
            f'aria-label="{esc(label)} folder">{defs}{folder_shape(11, 8)}</svg>\n')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "desktop.svg").write_text(desktop())
    (OUT / "folder.svg").write_text(folder_icon("project"))
    print("wrote", OUT / "desktop.svg", "and", OUT / "folder.svg")
