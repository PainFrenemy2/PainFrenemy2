"""Builds the SVG pictures of the profile README into ../assets.

Run: python tools/make.py
Icons in tools/icons come from Simple Icons (CC0).
"""

import re
from pathlib import Path

from PIL import ImageFont

ROOT = Path(__file__).resolve().parent.parent
ICONS = Path(__file__).resolve().parent / "icons"
OUT = ROOT / "assets"

W = 840
SANS = "'Segoe UI Variable Display','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'Cascadia Code','Cascadia Mono',Consolas,'SF Mono',Menlo,'DejaVu Sans Mono',monospace"
BLUE, YELLOW = "#0057B7", "#FFD500"
TEXT, MUTED, DIM = "#E8EDF5", "#93A0B5", "#647089"

FONTS = {
    400: ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 100),
    600: ImageFont.truetype("C:/Windows/Fonts/seguisb.ttf", 100),
    700: ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 100),
}


def width(text, size, weight=400):
    """Text width in Segoe UI, plus 10 % for wider fonts on other systems."""
    return FONTS[weight].getlength(text) * size / 100 * 1.10


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def icon_path(slug):
    svg = (ICONS / f"{slug}.svg").read_text(encoding="utf-8")
    return re.search(r'<path d="([^"]+)"', svg).group(1)


# Glyphs drawn here (24 x 24), for what Simple Icons does not have.
GLYPHS = {
    "pawn": '<circle cx="12" cy="5.6" r="3.4"/><path d="M9.3 10h5.4l-.8 1.3c.8 2.7 1.9 4.8 3.2 6.4H6.9c1.3-1.6 2.4-3.7 3.2-6.4z"/>'
    '<rect x="5.6" y="18.6" width="12.8" height="3" rx="1.2"/>',
    "windows": '<rect x="2" y="2" width="9.6" height="9.6" rx="1.2"/><rect x="12.4" y="2" width="9.6" height="9.6" rx="1.2"/>'
    '<rect x="2" y="12.4" width="9.6" height="9.6" rx="1.2"/><rect x="12.4" y="12.4" width="9.6" height="9.6" rx="1.2"/>',
    "gamepad": '<path fill-rule="evenodd" d="M7 6h10a5 5 0 0 1 4.9 5.9l-1 5.2a2.9 2.9 0 0 1-5 1.4L13.6 16h-3.2l-2.3 2.5a2.9 2.9 0 0 1-5-1.4l-1-5.2'
    'A5 5 0 0 1 7 6zm-.2 3.2v1.8H5v1.6h1.8v1.8h1.6v-1.8h1.8V11H8.4V9.2zM16 10.1a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2z'
    'm2.3 2.3a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2z"/>',
    "tv": '<path fill-rule="evenodd" d="M3.5 4h17A1.5 1.5 0 0 1 22 5.5v11a1.5 1.5 0 0 1-1.5 1.5h-17A1.5 1.5 0 0 1 2 16.5v-11'
    'A1.5 1.5 0 0 1 3.5 4zM4 6v10h16V6z"/><rect x="7" y="19.4" width="10" height="2" rx="1"/>',
    "server": '<path fill-rule="evenodd" d="M4 3h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zm2 3.2a1.3 1.3 0 1 0 0 2.6'
    ' 1.3 1.3 0 0 0 0-2.6zM4 13h16a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2zm2 3.2a1.3 1.3 0 1 0 0 2.6'
    ' 1.3 1.3 0 0 0 0-2.6z"/>',
}


def glyph(name, x, y, size, color):
    k = size / 24
    if name in GLYPHS:
        body = GLYPHS[name]
    else:
        body = f'<path d="{icon_path(name)}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{color}">{body}</g>'


def card_defs(uid):
    return f"""
  <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0B1120"/><stop offset="1" stop-color="#0F172A"/>
  </linearGradient>
  <radialGradient id="gb{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{BLUE}" stop-opacity=".5"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gy{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{YELLOW}" stop-opacity=".22"/><stop offset="1" stop-color="{YELLOW}" stop-opacity="0"/></radialGradient>
  <pattern id="dots{uid}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="#fff" fill-opacity=".05"/></pattern>
  <clipPath id="clip{uid}"><rect width="{W}" height="100%" rx="20"/></clipPath>"""


def card_back(uid, h, glow_b=(90, 0, 340), glow_y=(W - 60, None, 320)):
    gy_y = h if glow_y[1] is None else glow_y[1]
    return f"""
  <g clip-path="url(#clip{uid})">
    <rect width="{W}" height="{h}" fill="url(#bg{uid})"/>
    <ellipse cx="{glow_b[0]}" cy="{glow_b[1]}" rx="{glow_b[2]}" ry="{glow_b[2] * .8:.0f}" fill="url(#gb{uid})" transform="translate(0 0)"/>
    <ellipse cx="{glow_y[0]}" cy="{gy_y}" rx="{glow_y[2]}" ry="{glow_y[2] * .8:.0f}" fill="url(#gy{uid})"/>
    <rect width="{W}" height="{h}" fill="url(#dots{uid})"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="19.5" fill="none" stroke="#fff" stroke-opacity=".08"/>"""


def flag(x, y, w=24, h=16):
    return (
        f'<g><clipPath id="fl{x:.0f}{y:.0f}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/></clipPath>'
        f'<g clip-path="url(#fl{x:.0f}{y:.0f})"><rect x="{x}" y="{y}" width="{w}" height="{h / 2}" fill="{BLUE}"/>'
        f'<rect x="{x}" y="{y + h / 2}" width="{w}" height="{h / 2}" fill="{YELLOW}"/></g></g>'
    )


# ---------------------------------------------------------------- header

PHRASES = [
    "програми для Windows",
    "Telegram-ботів",
    "моди й сервери для SA-MP",
    "острови у Fortnite",
    "застосунки для смарт-ТВ",
    "сайти й парсери",
]

TERMINAL = [
    ("cmd", "whoami"),
    ("out", "painfrenemy · Україна"),
    ("cmd", "cat stack.txt"),
    ("out", "rust  c++  pawn  python"),
    ("out", "javascript  verse"),
    ("cmd", "cat status.txt"),
    ("ok", "пишу код, п’ю чай"),
]


def header():
    h = 300
    cycle = 3 * len(PHRASES)
    share = 100 / len(PHRASES)
    phrases = []
    for i, p in enumerate(PHRASES):
        assert width("Пишу " + p, 22, 600) < 440, p
        phrases.append(
            f'<text class="ph" style="animation-delay:{i * 3}s" x="{44 + width("Пишу ", 22, 600):.1f}" y="226">{esc(p)}</text>'
        )
    term_x, term_y, term_w, term_h = 488, 36, 312, 236
    lines = []
    y = term_y + 64
    for k, (kind, text) in enumerate(TERMINAL):
        delay = 0.4 + k * 0.45
        if kind == "cmd":
            body = f'<tspan fill="{YELLOW}">❯</tspan> <tspan fill="{TEXT}">{esc(text)}</tspan>'
        elif kind == "ok":
            body = f'<tspan fill="#7EE2A8">{esc(text)}</tspan>'
        else:
            body = f'<tspan fill="#8FB8FF">{esc(text)}</tspan>'
        lines.append(f'<text class="tl" style="animation-delay:{delay:.2f}s" x="{term_x + 20}" y="{y}">{body}</text>')
        y += 22
    cursor_delay = 0.4 + len(TERMINAL) * 0.45
    cursor = (
        f'<g class="cur" style="animation-delay:{cursor_delay:.2f}s,{cursor_delay:.2f}s">'
        f'<text class="m" x="{term_x + 20}" y="{y}" fill="{YELLOW}">❯</text>'
        f'<rect x="{term_x + 38}" y="{y - 13}" width="8" height="16" rx="1.5" fill="{YELLOW}"/></g>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="PainFrenemy, розробник з України">
<title>PainFrenemy, розробник з України</title>
<style>
  .t {{ font-family: {SANS}; }}
  .m {{ font-family: {MONO}; font-size: 13.5px; }}
  .ph {{ font-family: {SANS}; font-size: 22px; font-weight: 600; fill: {YELLOW}; opacity: 0;
        animation: ph {cycle}s infinite; animation-fill-mode: backwards; }}
  @keyframes ph {{
    0% {{ opacity: 0; transform: translateY(10px); }}
    {share * .12:.2f}% {{ opacity: 1; transform: translateY(0); }}
    {share * .86:.2f}% {{ opacity: 1; transform: translateY(0); }}
    {share:.2f}% {{ opacity: 0; transform: translateY(-10px); }}
    100% {{ opacity: 0; }}
  }}
  .tl {{ opacity: 0; animation: tl .35s ease-out forwards; }}
  @keyframes tl {{ from {{ opacity: 0; transform: translateX(-6px); }} to {{ opacity: 1; transform: none; }} }}
  .cur {{ opacity: 0; animation: tl .1s forwards, blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .ph, .tl, .cur {{ animation: none; opacity: 1; }}
    .ph ~ .ph {{ opacity: 0; }}
  }}
</style>
<defs>{card_defs("h")}</defs>
{card_back("h", h, glow_b=(120, 10, 380), glow_y=(W - 40, h + 20, 360))}
<g class="t">
  <rect x="44" y="44" width="{50 + width("Україна", 14, 600) / 1.1 + 16:.0f}" height="30" rx="15" fill="#fff" fill-opacity=".06" stroke="#fff" stroke-opacity=".12"/>
  {flag(56, 51)}
  <text x="88" y="64" font-size="14" font-weight="600" fill="{TEXT}">Україна</text>
  <text x="42" y="140" font-size="58" font-weight="700" fill="#fff" letter-spacing="-1.5">PainFrenemy</text>
  <text x="44" y="176" font-size="18" fill="{MUTED}">Розробник · команда <tspan fill="{TEXT}" font-weight="600">Null/Code</tspan></text>
  <text x="44" y="226" font-size="22" font-weight="600" fill="{TEXT}">Пишу</text>
  {"".join(phrases)}
  <rect x="44" y="250" width="56" height="4" rx="2" fill="{BLUE}"/><rect x="100" y="250" width="56" height="4" rx="2" fill="{YELLOW}"/>
</g>
<g>
  <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="14" fill="#060A14" fill-opacity=".78" stroke="#fff" stroke-opacity=".1"/>
  <path d="M{term_x + 14} {term_y + 36}h{term_w - 28}" stroke="#fff" stroke-opacity=".07"/>
  <circle cx="{term_x + 22}" cy="{term_y + 19}" r="5.5" fill="#FF5F57"/>
  <circle cx="{term_x + 40}" cy="{term_y + 19}" r="5.5" fill="#FEBC2E"/>
  <circle cx="{term_x + 58}" cy="{term_y + 19}" r="5.5" fill="#28C840"/>
  <text class="m" x="{term_x + term_w / 2 + 20}" y="{term_y + 23}" fill="{DIM}" text-anchor="middle" font-size="12">~/painfrenemy</text>
  <g class="m">{"".join(lines)}</g>
  {cursor}
</g>
</svg>
"""


# ---------------------------------------------------------------- chip cards

LANGUAGES = [
    ("rust", "#F0855A", "Rust", "швидкі програми"),
    ("cplusplus", "#6FA8F0", "C++", "моди, плагіни"),
    ("c", "#A8B9CC", "C", "низький рівень"),
    ("pawn", "#E0B887", "Pawn", "сервери SA-MP"),
    ("python", "#FFD43B", "Python", "боти, парсери"),
    ("javascript", "#F7DF1E", "JavaScript", "сайти, ТВ"),
    ("unrealengine", "#C7A6FF", "Verse", "Fortnite UEFN"),
    ("html5", "#F0703F", "HTML / CSS", "інтерфейси"),
]

PLATFORMS = [
    ("windows", "#4CB0F5", "Windows", "програми"),
    ("telegram", "#2AABEE", "Telegram", "боти"),
    ("gamepad", "#FF9548", "SA-MP", "і open.mp"),
    ("epicgames", "#F2F4F8", "Fortnite", "острови в UEFN"),
    ("tv", "#36D6C3", "Smart TV", "VIDAA, Hisense"),
    ("react", "#61DAFB", "Веб", "React, Vite"),
    ("server", "#9AE66E", "Сервери", "Linux, Postgres"),
    ("github", "#F2F4F8", "GitHub", "релізи, Pages, CI"),
]


def chips(uid, title, note, items):
    pad, gap, cols = 24, 12, 4
    cw = (W - 2 * pad - (cols - 1) * gap) / cols
    ch = 68
    top = 80
    rows = (len(items) + cols - 1) // cols
    h = top + rows * ch + (rows - 1) * gap + pad
    out = []
    for i, (icon, color, label, caption) in enumerate(items):
        x = pad + (i % cols) * (cw + gap)
        y = top + (i // cols) * (ch + gap)
        assert width(label, 15, 600) < cw - 76, label
        assert width(caption, 12.5) < cw - 76, caption
        out.append(
            f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="14" fill="#fff" fill-opacity=".035" stroke="#fff" stroke-opacity=".07"/>'
            f'<rect x="{x + 13:.1f}" y="{y + 13}" width="42" height="42" rx="11" fill="{color}" fill-opacity=".14"/>'
            + glyph(icon, x + 23, y + 23, 22, color)
            + f'<text x="{x + 68:.1f}" y="{y + 31}" font-size="15" font-weight="600" fill="{TEXT}">{esc(label)}</text>'
            f'<text x="{x + 68:.1f}" y="{y + 51}" font-size="12.5" fill="{MUTED}">{esc(caption)}</text>'
        )
    names = ", ".join(i[2] for i in items)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{esc(title)}: {esc(names)}">
<title>{esc(title)}: {esc(names)}</title>
<defs>{card_defs(uid)}</defs>
{card_back(uid, h, glow_b=(0, 0, 300), glow_y=(W, h, 280))}
<g font-family="{SANS}">
  <text x="{pad}" y="46" font-size="20" font-weight="700" fill="#fff">{esc(title)}</text>
  <text x="{W - pad}" y="46" font-size="13" fill="{DIM}" text-anchor="end">{esc(note)}</text>
  {"".join(out)}
</g>
</svg>
"""


# ---------------------------------------------------------------- footer


def footer():
    h = 96
    text = "Пишемо код в Україні"
    tw = width(text, 15, 600) / 1.1
    x0 = W / 2 - (tw + 34) / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{text}">
<title>{text}</title>
<style>
  .w {{ animation: w 6s ease-in-out infinite alternate; }}
  .w2 {{ animation-duration: 7.5s; animation-direction: alternate-reverse; }}
  @keyframes w {{ from {{ transform: translateX(-40px); }} to {{ transform: translateX(0); }} }}
  @media (prefers-reduced-motion: reduce) {{ .w {{ animation: none; }} }}
</style>
<defs>
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="m"><rect width="{W}" height="{h}" fill="url(#fade)"/></mask>
</defs>
<g mask="url(#m)" fill="none" stroke-width="3" stroke-linecap="round">
  <path class="w" stroke="{BLUE}" d="{wave(28)}"/>
  <path class="w w2" stroke="{YELLOW}" d="{wave(38)}"/>
</g>
<g font-family="{SANS}">
  <rect x="{x0 - 16:.1f}" y="56" width="{tw + 34 + 32:.1f}" height="32" rx="16" fill="#0B1120" stroke="#fff" stroke-opacity=".1"/>
  {flag(x0, 64)}
  <text x="{x0 + 34:.1f}" y="77" font-size="15" font-weight="600" fill="{TEXT}">{text}</text>
</g>
</svg>
"""


def wave(y):
    pts = [f"M-60 {y}"]
    x = -60
    up = True
    while x < W + 60:
        pts.append(f"q40 {-10 if up else 10} 80 0")
        x += 80
        up = not up
    return " ".join(pts)


def main():
    OUT.mkdir(exist_ok=True)
    files = {
        "header.svg": header(),
        "languages.svg": chips("l", "Мови", "чим пишемо", LANGUAGES),
        "platforms.svg": chips("p", "Платформи", "під що пишемо", PLATFORMS),
        "footer.svg": footer(),
    }
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8", newline="\n")
        print(name, len(svg))


if __name__ == "__main__":
    main()
