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
GREEN, TEAL, LIME = "#8BF24A", "#2FE6B8", "#C8FF7A"
TEXT, MUTED, DIM = "#E4F2E8", "#8DA697", "#5B7064"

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
}


def glyph(name, x, y, size, color):
    k = size / 24
    body = GLYPHS[name] if name in GLYPHS else f'<path d="{icon_path(name)}"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{color}">{body}</g>'


def card_defs(uid):
    return f"""
  <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#050907"/><stop offset="1" stop-color="#09130D"/>
  </linearGradient>
  <radialGradient id="gg{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GREEN}" stop-opacity=".22"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gt{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{TEAL}" stop-opacity=".12"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
  <pattern id="dots{uid}" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="{GREEN}" fill-opacity=".07"/></pattern>
  <clipPath id="clip{uid}"><rect width="{W}" height="100%" rx="20"/></clipPath>"""


def card_back(uid, h, glow_g=(90, 0, 340), glow_t=(W - 60, None, 320)):
    gt_y = h if glow_t[1] is None else glow_t[1]
    return f"""
  <g clip-path="url(#clip{uid})">
    <rect width="{W}" height="{h}" fill="url(#bg{uid})"/>
    <ellipse cx="{glow_g[0]}" cy="{glow_g[1]}" rx="{glow_g[2]}" ry="{glow_g[2] * .8:.0f}" fill="url(#gg{uid})"/>
    <ellipse cx="{glow_t[0]}" cy="{gt_y}" rx="{glow_t[2]}" ry="{glow_t[2] * .8:.0f}" fill="url(#gt{uid})"/>
    <rect width="{W}" height="{h}" fill="url(#dots{uid})"/>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="19.5" fill="none" stroke="{GREEN}" stroke-opacity=".14"/>"""


# ---------------------------------------------------------------- header

PHRASES = [
    "програми для Windows",
    "Telegram-ботів",
    "моди й сервери для SA-MP",
    "сайти й парсери",
]

TERMINAL = [
    ("cmd", "whoami"),
    ("out", "painfrenemy"),
    ("cmd", "cat stack.txt"),
    ("out", "rust  c++  pawn  python"),
    ("out", "javascript  sql"),
    ("cmd", "cat status.txt"),
    ("ok", "сиджу в гаражі, пишу код"),
]


def portal(cx, cy, r):
    """A swirling green portal: a glowing core and slowly turning rings."""
    rings = []
    for k, (rr, dash, dur, op, wdt) in enumerate(
        [(r, "60 22 14 30", 26, 0.55, 3), (r * 0.82, "40 18 90 26", 19, 0.45, 2.5), (r * 0.64, "22 14 50 20", 14, 0.5, 2),
         (r * 0.46, "30 12", 10, 0.55, 2)]
    ):
        direction = "normal" if k % 2 == 0 else "reverse"
        rings.append(
            f'<ellipse class="spin" style="animation-duration:{dur}s;animation-direction:{direction}" cx="{cx}" cy="{cy}" '
            f'rx="{rr:.0f}" ry="{rr * .92:.0f}" fill="none" stroke="{GREEN if k % 2 == 0 else LIME}" stroke-opacity="{op}" '
            f'stroke-width="{wdt}" stroke-dasharray="{dash}" stroke-linecap="round"/>'
        )
    return f"""
  <ellipse cx="{cx}" cy="{cy}" rx="{r * 1.45:.0f}" ry="{r * 1.35:.0f}" fill="url(#halo)"/>
  <ellipse class="pulse" cx="{cx}" cy="{cy}" rx="{r:.0f}" ry="{r * .92:.0f}" fill="url(#core)"/>
  {"".join(rings)}"""


def header():
    h = 300
    cycle = 3 * len(PHRASES)
    share = 100 / len(PHRASES)
    phrases = []
    px = 44 + width("Пишу ", 22, 600)
    for i, p in enumerate(PHRASES):
        assert width("Пишу " + p, 22, 600) < 430, p
        phrases.append(f'<text class="ph" style="animation-delay:{i * 3}s" x="{px:.1f}" y="226">{esc(p)}</text>')
    pcx, pcy = 650, 150
    term_x, term_y, term_w, term_h = 506, 52, 288, 200
    lines = []
    y = term_y + 58
    for k, (kind, text) in enumerate(TERMINAL):
        delay = 0.4 + k * 0.45
        if kind == "cmd":
            body = f'<tspan fill="{GREEN}">❯</tspan> <tspan fill="{TEXT}">{esc(text)}</tspan>'
        elif kind == "ok":
            body = f'<tspan fill="{LIME}">{esc(text)}</tspan>'
        else:
            body = f'<tspan fill="{TEAL}">{esc(text)}</tspan>'
        lines.append(f'<text class="tl" style="animation-delay:{delay:.2f}s" x="{term_x + 18}" y="{y}">{body}</text>')
        y += 19
    cursor_delay = 0.4 + len(TERMINAL) * 0.45
    cursor = (
        f'<g class="cur" style="animation-delay:{cursor_delay:.2f}s,{cursor_delay:.2f}s">'
        f'<text class="m" x="{term_x + 18}" y="{y}" fill="{GREEN}">❯</text>'
        f'<rect x="{term_x + 35}" y="{y - 12}" width="8" height="15" rx="1.5" fill="{GREEN}"/></g>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="PainFrenemy, розробник">
<title>PainFrenemy, розробник</title>
<style>
  .m {{ font-family: {MONO}; font-size: 12.5px; }}
  .ph {{ font-family: {SANS}; font-size: 22px; font-weight: 600; fill: {GREEN}; opacity: 0;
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
  .spin {{ transform-origin: {pcx}px {pcy}px; animation: spin linear infinite; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  .pulse {{ transform-origin: {pcx}px {pcy}px; animation: pulse 4s ease-in-out infinite alternate; }}
  @keyframes pulse {{ from {{ opacity: .75; transform: scale(.97); }} to {{ opacity: 1; transform: scale(1.03); }} }}
  .dot {{ animation: blink 2s steps(1) infinite; }}
  @media (prefers-reduced-motion: reduce) {{
    .ph, .tl, .cur, .spin, .pulse, .dot {{ animation: none; opacity: 1; }}
    .ph ~ .ph {{ opacity: 0; }}
  }}
</style>
<defs>{card_defs("h")}
  <radialGradient id="core" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{LIME}" stop-opacity=".55"/><stop offset=".45" stop-color="{GREEN}" stop-opacity=".28"/>
    <stop offset=".85" stop-color="#1E7A2E" stop-opacity=".18"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GREEN}" stop-opacity=".18"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
{card_back("h", h, glow_g=(60, 10, 300), glow_t=(220, h + 40, 300))}
<g clip-path="url(#cliph)">{portal(pcx, pcy, 128)}</g>
<g font-family="{SANS}">
  <rect x="44" y="44" width="{width("online", 13, 600) + 40:.0f}" height="28" rx="14" fill="{GREEN}" fill-opacity=".08" stroke="{GREEN}" stroke-opacity=".3"/>
  <circle class="dot" cx="60" cy="58" r="4.5" fill="{GREEN}"/>
  <text x="72" y="62.5" font-size="13" font-weight="600" fill="{GREEN}">online</text>
  <g transform="translate({44 + width("online", 13, 600) + 50:.0f} 52)"><rect width="18" height="6" rx="1" fill="#0057B7"/><rect y="6" width="18" height="6" rx="1" fill="#FFD500"/></g>
  <text x="42" y="140" font-size="58" font-weight="700" fill="{GREEN}" letter-spacing="-1.5" filter="url(#glow)" opacity=".45">PainFrenemy</text>
  <text x="42" y="140" font-size="58" font-weight="700" fill="#F4FFF6" letter-spacing="-1.5">PainFrenemy</text>
  <text x="44" y="176" font-size="18" fill="{MUTED}">Розробник · команда <tspan fill="{TEXT}" font-weight="600">Null/Code</tspan></text>
  <text x="44" y="226" font-size="22" font-weight="600" fill="{TEXT}">Пишу</text>
  {"".join(phrases)}
  <defs><linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset="1" stop-color="{TEAL}" stop-opacity=".2"/></linearGradient></defs>
  <rect x="44" y="250" width="140" height="3" rx="1.5" fill="url(#bar)"/>
</g>
<g>
  <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="14" fill="#030604" fill-opacity=".86" stroke="{GREEN}" stroke-opacity=".28"/>
  <path d="M{term_x + 14} {term_y + 34}h{term_w - 28}" stroke="{GREEN}" stroke-opacity=".12"/>
  <circle cx="{term_x + 22}" cy="{term_y + 18}" r="5" fill="#FF5F57" fill-opacity=".85"/>
  <circle cx="{term_x + 39}" cy="{term_y + 18}" r="5" fill="#FEBC2E" fill-opacity=".85"/>
  <circle cx="{term_x + 56}" cy="{term_y + 18}" r="5" fill="#28C840" fill-opacity=".85"/>
  <text class="m" x="{term_x + term_w / 2 + 20}" y="{term_y + 22}" fill="{DIM}" text-anchor="middle" font-size="11.5">~/garage</text>
  <g class="m">{"".join(lines)}</g>
  {cursor}
</g>
</svg>
"""


# ---------------------------------------------------------------- chip cards

LANGUAGES = [
    ("rust", "Rust", "швидкі програми"),
    ("cplusplus", "C++", "моди, плагіни"),
    ("c", "C", "низький рівень"),
    ("pawn", "Pawn", "сервери SA-MP"),
    ("python", "Python", "боти, парсери"),
    ("javascript", "JavaScript", "сайти, сервіси"),
    ("html5", "HTML / CSS", "інтерфейси"),
    ("postgresql", "SQL", "бази даних"),
]

PLATFORMS = [
    ("windows", "Windows", "програми"),
    ("telegram", "Telegram", "боти"),
    ("gamepad", "SA-MP", "і open.mp"),
    ("react", "Веб", "React, Vite"),
    ("linux", "Linux", "сервери, VPS"),
    ("github", "GitHub", "релізи, Pages, CI"),
]


def chips(uid, title, note, items, cols=4):
    pad, gap = 24, 12
    cw = (W - 2 * pad - (cols - 1) * gap) / cols
    ch = 68
    top = 80
    rows = (len(items) + cols - 1) // cols
    h = top + rows * ch + (rows - 1) * gap + pad
    out = []
    for i, (icon, label, caption) in enumerate(items):
        x = pad + (i % cols) * (cw + gap)
        y = top + (i // cols) * (ch + gap)
        assert width(label, 15, 600) < cw - 76, label
        assert width(caption, 12.5) < cw - 76, caption
        out.append(
            f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="14" fill="{GREEN}" fill-opacity=".03" stroke="{GREEN}" stroke-opacity=".12"/>'
            f'<rect x="{x + 13:.1f}" y="{y + 13}" width="42" height="42" rx="11" fill="{GREEN}" fill-opacity=".1" stroke="{GREEN}" stroke-opacity=".22"/>'
            + glyph(icon, x + 23, y + 23, 22, GREEN)
            + f'<text x="{x + 68:.1f}" y="{y + 31}" font-size="15" font-weight="600" fill="{TEXT}">{esc(label)}</text>'
            f'<text x="{x + 68:.1f}" y="{y + 51}" font-size="12.5" fill="{MUTED}">{esc(caption)}</text>'
        )
    names = ", ".join(i[1] for i in items)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h:.0f}" viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{esc(title)}: {esc(names)}">
<title>{esc(title)}: {esc(names)}</title>
<defs>{card_defs(uid)}</defs>
{card_back(uid, h, glow_g=(0, 0, 300), glow_t=(W, h, 280))}
<g font-family="{SANS}">
  <text x="{pad}" y="46" font-size="20" font-weight="700" fill="#F4FFF6">{esc(title)}</text>
  <text x="{W - pad}" y="46" font-family="{MONO}" font-size="12" fill="{DIM}" text-anchor="end">{esc(note)}</text>
  {"".join(out)}
</g>
</svg>
"""


# ---------------------------------------------------------------- footer


def wave(y, amp):
    pts = [f"M-60 {y}"]
    x, up = -60, True
    while x < W + 60:
        pts.append(f"q40 {-amp if up else amp} 80 0")
        x += 80
        up = not up
    return " ".join(pts)


def footer():
    h = 96
    text = "до зустрічі в іншому вимірі"
    pw = len(text) * 13 * 0.62 + 40  # monospace: about 0.6 em a character
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{text}">
<title>{text}</title>
<style>
  .w {{ animation: w 6s ease-in-out infinite alternate; }}
  .w2 {{ animation-duration: 8s; animation-direction: alternate-reverse; }}
  @keyframes w {{ from {{ transform: translateX(-40px); }} to {{ transform: translateX(0); }} }}
  @media (prefers-reduced-motion: reduce) {{ .w {{ animation: none; }} }}
</style>
<defs>
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".25" stop-color="#fff"/><stop offset=".75" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="m"><rect width="{W}" height="{h}" fill="url(#fade)"/></mask>
</defs>
<g mask="url(#m)" fill="none" stroke-linecap="round">
  <path class="w" stroke="{GREEN}" stroke-width="2.5" stroke-opacity=".85" d="{wave(30, 9)}"/>
  <path class="w w2" stroke="{TEAL}" stroke-width="1.5" stroke-opacity=".55" d="{wave(36, 6)}"/>
</g>
<rect x="{W / 2 - pw / 2:.1f}" y="58" width="{pw:.1f}" height="30" rx="15" fill="#050907" stroke="{GREEN}" stroke-opacity=".3"/>
<text x="{W / 2}" y="77.5" font-family="{MONO}" font-size="13" fill="{GREEN}" text-anchor="middle">{text}</text>
</svg>
"""


def main():
    OUT.mkdir(exist_ok=True)
    files = {
        "header-dark.svg": header(),
        "languages-dark.svg": chips("l", "Мови", "// чим пишемо", LANGUAGES),
        "platforms-dark.svg": chips("p", "Платформи", "// під що пишемо", PLATFORMS, cols=3),
        "footer-dark.svg": footer(),
    }
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8", newline="\n")
        print(name, len(svg))


if __name__ == "__main__":
    main()
