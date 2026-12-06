"""Build the animated terminal SVG and link buttons for the profile README.

Run:  python3 scripts/build_terminal.py
Writes assets/terminal.svg, assets/button-website.svg and assets/button-email.svg.
Standard library only. Edit SESSION below and re-run.

Every text run gets an explicit textLength, so the typing animation lines up the same
whichever monospace font the viewer's system uses.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
MONO = "'SF Mono', SFMono-Regular, ui-monospace, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# GitHub dark palette
BG, BAR, EDGE = "#0d1117", "#161b22", "#30363d"
FG, MUTED, DIM = "#e6edf3", "#8b949e", "#6e7681"
GREEN, BLUE, ORANGE, PURPLE = "#7ee787", "#79c0ff", "#ffa657", "#d2a8ff"

FS, CW, LH = 15, 9.0, 25          # font size, char width, line height
X0, Y0 = 52, 98                   # first text baseline
W, H = 1000, 600
TYPE_SPEED = 0.05                 # seconds per typed character
PROMPT = [("richmond", GREEN), ("@", DIM), ("abu-dhabi", PURPLE), (" ~ ", BLUE), ("% ", DIM)]

# Each entry: ("cmd", text) is typed after the prompt; ("out", [(text, colour, bold), ...]) appears;
# ("gap",) is an empty line.
SESSION = [
    ("cmd", "whoami"),
    ("out", [("Richmond Agyenim-Boateng", FG, True)]),
    ("gap",),
    ("cmd", "cat about.md"),
    ("out", [("study    ", BLUE, False), ("Interactive Media + CS @ NYU Abu Dhabi", FG, False)]),
    ("out", [("focus    ", BLUE, False), ("NLP \u00b7 ML evaluation \u00b7 AI agents \u00b7 interactive media & physical computing", FG, False)]),
    ("out", [("approach ", BLUE, False), ("build the whole system, then measure if it really works", FG, False)]),
    ("out", [("offline  ", BLUE, False), ("singer & pianist", FG, False)]),
    ("gap",),
    ("cmd", "ls ~/projects"),
    ("out", [("ai-news-platform/    ", BLUE, True), ("aircraft-belt-defects/    ", BLUE, True),
             ("graphloc/    ", BLUE, True), ("wisp/    ", BLUE, True),
             ("disco-house/", BLUE, True)]),
    ("gap",),
    ("cmd", "./results --latest"),
    ("out", [("✓ ", GREEN, True), ("ai-news-platform       ", FG, True),
             ("98–99% on BBC News · 73–77% on 2026 headlines", MUTED, False)]),
    ("out", [("✓ ", GREEN, True), ("aircraft-belt-defects  ", FG, True),
             ("F1 0.751 · top 5% of checks catch 89% of defects", MUTED, False)]),
    ("out", [("● ", ORANGE, True), ("graphloc               ", FG, True),
             ("bug localization on SWE-bench Lite · in progress", MUTED, False)]),
    ("gap",),
    ("prompt",),
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def run(x: float, y: float, text: str, color: str, bold: bool = False) -> str:
    """One text run, forced to exactly len(text) * CW wide. Leading/trailing spaces become offsets."""
    stripped = text.rstrip()
    lead = len(stripped) - len(stripped.lstrip())
    core = stripped.lstrip()
    if not core:
        return ""
    return (f'<text x="{x + lead * CW:.1f}" y="{y}" textLength="{len(core) * CW:.1f}" lengthAdjust="spacingAndGlyphs" '
            f'fill="{color}" font-weight="{700 if bold else 400}">{esc(core)}</text>')


def runs(x: float, y: float, segments) -> tuple[str, float]:
    out = []
    for text, color, *rest in segments:
        out.append(run(x, y, text, color, rest[0] if rest else False))
        x += len(text) * CW
    return "".join(out), x


def terminal() -> str:
    css, body = [], []
    t, y, n = 0.6, Y0, 0
    for item in SESSION:
        kind = item[0]
        if kind == "gap":
            y += LH * 0.55
            continue
        cls = f"l{n}"
        if kind in ("cmd", "prompt"):
            prompt_svg, px = runs(X0, y, PROMPT)
            if kind == "prompt":
                css.append(f".{cls}{{animation:show .01s linear {t:.2f}s both}}")
                body.append(f'<g class="{cls}">{prompt_svg}'
                            f'<rect class="blink" x="{px + 1:.1f}" y="{y - FS + 2}" width="{CW:.1f}" height="{FS + 3}" fill="{FG}"/></g>')
                break
            cmd = item[1]
            width = len(cmd) * CW
            dur = len(cmd) * TYPE_SPEED
            css.append(
                f".{cls}{{animation:show .01s linear {t:.2f}s both}}"
                f".{cls}c{{animation:type{n} {dur:.2f}s steps({len(cmd)}, end) {t + 0.35:.2f}s both}}"
                f"@keyframes type{n}{{from{{transform:translateX(0)}}to{{transform:translateX({width:.1f}px)}}}}"
                f".{cls}h{{animation:hide .01s linear {t + 0.35 + dur + 0.25:.2f}s both}}"
            )
            body.append(
                f'<g class="{cls}">{prompt_svg}{run(px, y, cmd, FG)}'
                f'<g class="{cls}h"><g class="{cls}c">'
                f'<rect x="{px:.1f}" y="{y - FS - 2}" width="{width + CW + 4:.1f}" height="{LH}" fill="{BG}"/>'
                f'<rect x="{px + 1:.1f}" y="{y - FS + 2}" width="{CW:.1f}" height="{FS + 3}" fill="{FG}"/>'
                f'</g></g></g>'
            )
            t += 0.35 + dur + 0.3
        else:  # out
            svg, _ = runs(X0, y, item[1])
            css.append(f".{cls}{{animation:show .01s linear {t:.2f}s both}}")
            body.append(f'<g class="{cls}">{svg}</g>')
            t += 0.07
        y += LH
        n += 1

    style = (
        "@keyframes show{from{opacity:0}to{opacity:1}}@keyframes hide{from{opacity:1}to{opacity:0}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}.blink{animation:blink 1.1s step-end infinite}"
        + "".join(css)
        + "@media (prefers-reduced-motion: reduce){g,rect{animation:none!important}"
          "[class*='h']{opacity:0}}"
    )
    lights = "".join(f'<circle cx="{44 + i * 22}" cy="42" r="6.5" fill="{c}"/>'
                     for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    aria = ("Terminal session. whoami: Richmond Agyenim-Boateng. About: Interactive Media and Computer Science "
            "at NYU Abu Dhabi; focus on NLP, ML evaluation, AI agents, interactive media and physical computing; singer and pianist. "
            "Projects: ai-news-platform (98–99% on BBC News, 73–77% on live 2026 headlines), aircraft-belt-defects "
            "(F1 0.751, top 5% of checks catch 89% of defects), graphloc (in progress), wisp, disco-house.")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(aria)}">
<style>{style}</style>
<defs>
  <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000" flood-opacity=".28"/></filter>
  <clipPath id="win"><rect x="18" y="18" width="{W - 36}" height="{H - 36}" rx="12"/></clipPath>
</defs>
<g filter="url(#shadow)"><rect x="18" y="18" width="{W - 36}" height="{H - 36}" rx="12" fill="{BG}" stroke="{EDGE}"/></g>
<g clip-path="url(#win)">
  <rect x="18" y="18" width="{W - 36}" height="48" fill="{BAR}"/>
  <rect x="18" y="65" width="{W - 36}" height="1" fill="{EDGE}"/>
  {lights}
  <text x="{W / 2}" y="47" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{MUTED}">richmond — zsh — 120×30</text>
  <g font-family="{MONO}" font-size="{FS}">{"".join(body)}</g>
</g>
</svg>
"""


def button(label: str, icon: str, accent: str) -> str:
    w, h = 190, 46
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="{BG}" stroke="{EDGE}"/>
<text x="22" y="29" font-family="{MONO}" font-size="15" font-weight="700" fill="{accent}">{esc(icon)}</text>
<text x="46" y="29" font-family="{MONO}" font-size="15" font-weight="600" fill="{FG}">{esc(label)}</text>
</svg>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "terminal.svg").write_text(terminal())
    (OUT / "button-website.svg").write_text(button("website", "→", GREEN))
    (OUT / "button-email.svg").write_text(button("email", "@", ORANGE))
    print("wrote terminal.svg and buttons to", OUT)
