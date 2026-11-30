"""Hand-built SVGs for the profile README: glowing frosted tiles on a dark, grainy canvas.

Run: python3 build_svgs.py   (writes .github/assets/*.svg)
"""
import random
from pathlib import Path

OUT = Path(__file__).parent / ".github/assets"
OUT.mkdir(parents=True, exist_ok=True)
IMG = Path(__file__).parent / "img-src"
FONT = "'Syne', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', Menlo, Consolas, monospace"
SERIF = "'Instrument Serif', Georgia, serif"
BG = "#07080c"

PALETTES = {
    # side colour, centre colour (exact palette hex), fuzzy rim colour
    "signal": ("#5a73c6", "#2B438D", "#c9d6f5"),
    "petal":  ("#d8c6ff", "#FFBCF9", "#fbf2ff"),
    "ink":    ("#474d66", "#222222", "#9aa3bd"),
    "sky":    ("#f3d6ff", "#C9E4FF", "#ffffff"),
}
INK = {  # (headline colour, body colour) — pairs taken from the reference card
    "signal": ("#FFBCF9", "#FFBCF9"), "petal": ("#222222", "#222222"),
    "ink": ("#C9E4FF", "#C9E4FF"), "sky": ("#2B438D", "#2B438D"),
}


def defs_common(uid):
    return f"""
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch"/>
      <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.13 0"/>
    </filter>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
    <filter id="edge" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>
    <filter id="txt" x="-20%" y="-50%" width="140%" height="200%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="4" result="b"/>
      <feFlood flood-color="#ffffff" flood-opacity="0.35"/><feComposite in2="b" operator="in" result="g"/>
      <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


def tile(uid, x, y, w, h, pal, texture="", core=None, r=44, image=None, align="xMidYMid", art=None, halo=None):
    """Tile with a palette-colour centre, a different side colour and a soft, fuzzy rim."""
    edge, mid, hot = PALETTES[pal]
    cx, cy, rx, ry = (x + w / 2, y + h / 2, w * 0.30, h * 0.36)
    clip = f"c{uid}"
    if art:
        body_fill = art(uid, x, y, w, h)
        core_el = ""
        hot = "#ffffff"
    elif image:
        import base64 as _b
        data = _b.b64encode(Path(image).read_bytes()).decode()
        body_fill = (f'<image href="data:image/jpeg;base64,{data}" x="{x}" y="{y}" width="{w}" height="{h}" '
                     f'preserveAspectRatio="{align} slice"/>')
        core_el = ""
        hot = "#ffffff"
    else:
        body_fill = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{edge}"/>'
        core_el = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{mid}" filter="url(#core{uid})"/>'
    return f"""
  <defs>
    <filter id="mb{uid}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3.5"/></filter>
    <mask id="{clip}" maskUnits="userSpaceOnUse" x="{x-20}" y="{y-20}" width="{w+40}" height="{h+40}"><rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="{r}" fill="#fff" filter="url(#mb{uid})"/></mask>
    <radialGradient id="body{uid}" cx="50%" cy="45%" r="75%">
      <stop offset="0" stop-color="{mid}"/><stop offset="0.75" stop-color="{edge}"/><stop offset="1" stop-color="{edge}"/>
    </radialGradient>
    <linearGradient id="sheen{uid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0.18"/><stop offset="0.35" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.85" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.25"/>
    </linearGradient>
  </defs>
  <rect x="{x+18}" y="{y+16}" width="{w-36}" height="{h-24}" rx="{r}" fill="{halo or mid}" opacity="0.4" filter="url(#blur)" class="halo"/>
  <g mask="url(#{clip})">
    {body_fill}
    <filter id="core{uid}" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{min(w,h)*0.14:.0f}"/></filter>
    {core_el}
    <filter id="rim{uid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{max(8, min(w,h)*0.06):.0f}"/></filter>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{hot}" stroke-width="{max(14, min(w,h)*0.10):.0f}" opacity="0.8" filter="url(#rim{uid})"/>
    {texture}
  </g>"""


def label(uid, x, y, text, size=28, anchor="middle", weight=700, opacity=1, font=FONT, fill="#fff"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{-size*0.02:.2f}" fill="{fill}" fill-opacity="{opacity}">{text}</text>')


def small(x, y, text, size=13, anchor="middle", opacity=0.8, font=FONT, weight=500, ls=0, fill="#fff"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{ls}" fill="{fill}" fill-opacity="{opacity}">{text}</text>')


# ---------- textures ----------
def binary(x, y, w, h, seed=1, color="#b6ff9c", op=0.35):
    rnd = random.Random(seed)
    rows = []
    for i, yy in enumerate(range(int(y) + 14, int(y + h), 15)):
        s = "".join(rnd.choice("01") for _ in range(int(w / 7.2)))
        rows.append(f'<text x="{x+4}" y="{yy}" font-family="{MONO}" font-size="12" fill="{color}" fill-opacity="{op}">{s}</text>')
    return "\n".join(rows)


def grid(x, y, w, h, step=18, op=0.16):
    lines = [f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y+h}" />' for xx in range(int(x), int(x + w), step)]
    lines += [f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" />' for yy in range(int(y), int(y + h), step)]
    return f'<g stroke="#fff" stroke-opacity="{op}" stroke-width="1">{"".join(lines)}</g>'


def scanlines(x, y, w, h, step=4, op=0.08):
    return "".join(f'<rect x="{x}" y="{yy}" width="{w}" height="1.6" fill="#2B438D" fill-opacity="{op}"/>'
                   for yy in range(int(y), int(y + h), step))


def streaks(uid, x, y, h, xs):
    return "".join(
        f'<rect x="{x+dx}" y="{y}" width="{wd}" height="{h}" fill="#FFBCF9" opacity="{op}" filter="url(#edge)" class="streak"/>'
        for dx, wd, op in xs)


def ascii_wave(x, y, w, h, seed=3, op=0.5):
    """ASCII-character amplitude envelope, like a waveform drawn in glyphs."""
    import math
    rnd = random.Random(seed)
    chars = "2*+/=e."
    out, col_w, row_h = [], 11, 14
    cols, rows = int(w / col_w), int(h / row_h)
    for c in range(cols):
        amp = abs(math.sin(c * 0.33) * 0.6 + math.sin(c * 0.11 + 1) * 0.4)
        half = int(amp * rows / 2)
        for r in range(rows // 2 - half, rows // 2 + half + 1):
            out.append(f'<text x="{x + c*col_w}" y="{y + r*row_h + 12}" font-family="{MONO}" font-size="12" '
                       f'fill="#222222" fill-opacity="{op * (0.5 + rnd.random()*0.5):.2f}">{rnd.choice(chars)}</text>')
    return "".join(out)


def wave_bars(cx, cy, n=11, gap=13, maxh=96, color="#e9f4ff"):
    import math
    out = []
    for i in range(n):
        h = maxh * (0.3 + 0.7 * math.sin(math.pi * (i + 0.5) / n) ** 1.5)
        x = cx - (n * gap) / 2 + i * gap
        out.append(f'<rect class="bar b{i%6}" x="{x:.1f}" y="{cy-h/2:.1f}" width="5" height="{h:.1f}" rx="2.5" fill="{color}"/>')
    return "".join(out)


STYLE = """
  <style>
    .halo { animation: breathe 6s ease-in-out infinite; }
    .core { animation: breathe 7s ease-in-out infinite; }
    .streak { animation: flick 3.2s ease-in-out infinite; }
    .bar { transform-box: fill-box; transform-origin: center; animation: wave 1.3s ease-in-out infinite; }
    .b1 { animation-delay: .12s } .b2 { animation-delay: .24s } .b3 { animation-delay: .36s }
    .b4 { animation-delay: .48s } .b5 { animation-delay: .6s }
    @keyframes breathe { 0%,100% { opacity: .55 } 50% { opacity: .95 } }
    @keyframes flick { 0%,100% { opacity: .35 } 50% { opacity: .8 } }
    @keyframes wave { 0%,100% { transform: scaleY(.45) } 50% { transform: scaleY(1) } }
  </style>"""


# ---------- embedded fonts (GitHub shows SVGs via <img>, so web fonts must be inlined) ----------
import base64, io
from fontTools.ttLib import TTFont
from fontTools import subset as _subset
from fontTools.varLib import instancer

FONT_DIR = Path(__file__).resolve().parent.parent / "fonts"
CHARS = "".join(chr(c) for c in range(32, 127)) + "·…–—"
FONT_FILES = [  # (css family, file, weight)
    ("Instrument Serif", "InstrumentSerif-Regular.ttf", None, 400),
    ("Syne", "Syne[wght].ttf", 500, 500),
    ("Syne", "Syne[wght].ttf", 700, 700),
    ("JetBrains Mono", "JetBrainsMono[wght].ttf", 400, 400),
]
_cache = {}


def _face(family, fname, inst, weight):
    key = (fname, inst)
    if key not in _cache:
        f = TTFont(FONT_DIR / fname)
        if inst is not None:
            f = instancer.instantiateVariableFont(f, {"wght": inst})
        opts = _subset.Options(); opts.flavor = "woff"; opts.layout_features = ["kern", "liga"]
        sub = _subset.Subsetter(opts); sub.populate(text=CHARS); sub.subset(f)
        f.flavor = "woff"; buf = io.BytesIO(); f.save(buf)
        _cache[key] = base64.b64encode(buf.getvalue()).decode()
    return (f"@font-face {{ font-family: '{family}'; font-weight: {weight}; "
            f"src: url(data:font/woff;base64,{_cache[key]}) format('woff'); }}")


def font_css(body):
    used = [ff for ff in FONT_FILES if ff[0] in body.replace("&apos;", "'")]
    return "<style>" + "\n".join(_face(*ff) for ff in used) + "</style>"


def svg(w, h, body, uid):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>{defs_common(uid)}</defs>{STYLE}{font_css(body)}
  {body}
</svg>
"""


# ---------- original generated "photo" cells (grainy gradient art, no external images) ----------
def _grain(uid, x, y, w, h, amount=0.35, freq=1.1):
    return (f'<filter id="gr{uid}" x="0" y="0" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="1" seed="4"/>'
            f'<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 {amount*2.2} -{amount*0.9}"/></filter>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#gr{uid})"/>'
            f'<filter id="gd{uid}" x="0" y="0" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="{freq*0.9}" numOctaves="1" seed="9"/>'
            f'<feColorMatrix values="0 0 0 0 0.1  0 0 0 0 0.2  0 0 0 0 0.5  0 0 0 {amount*1.6} -{amount*0.8}"/></filter>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#gd{uid})"/>')


def sea_art(uid, x, y, w, h):
    """Flowing blue-and-white grainy waves."""
    REG = f'filterUnits="userSpaceOnUse" x="{x-60}" y="{y-60}" width="{w+120}" height="{h+120}"'
    f = f'<filter id="sb{uid}" {REG}><feGaussianBlur stdDeviation="{h*0.09:.0f}"/></filter>'
    f += f'<filter id="sw{uid}" {REG}><feGaussianBlur stdDeviation="{h*0.05:.0f}"/></filter>'
    blue = "#1d4fbf"
    paths = [
        (f"M{x-40},{y+h*0.3} C{x+w*0.25},{y+h*0.1} {x+w*0.45},{y+h*0.5} {x+w*0.7},{y+h*0.25} S{x+w*1.05},{y+h*0.1} {x+w+40},{y+h*0.35}", blue, h*0.5, f"sb{uid}"),
        (f"M{x-40},{y+h*0.95} C{x+w*0.2},{y+h*0.6} {x+w*0.5},{y+h*1.15} {x+w*0.75},{y+h*0.8} S{x+w},{y+h*0.7} {x+w+40},{y+h*0.95}", blue, h*0.30, f"sb{uid}"),
        (f"M{x+w*0.05},{y+h*0.8} C{x+w*0.3},{y+h*0.6} {x+w*0.45},{y+h*0.95} {x+w*0.68},{y+h*0.7} S{x+w*0.9},{y+h*0.55} {x+w*1.02},{y+h*0.75}", "#ffffff", h*0.22, f"sw{uid}"),
    ]
    out = f + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#9db7ea"/>'
    for d, c, sw, fl in paths:
        out += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw:.0f}" stroke-linecap="round" filter="url(#{fl})"/>'
    return out + _grain(uid, x, y, w, h)


def flower_art(uid, x, y, w, h):
    """Soft pastel grainy five-petal flower."""
    import math
    cx, cy, R = x + w * 0.5, y + h * 0.52, min(w, h) * 0.24
    out = (f'<linearGradient id="fg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e7c9ee"/>'
           f'<stop offset="0.55" stop-color="#a9d3f4"/><stop offset="1" stop-color="#f2c6dc"/></linearGradient>'
           f'<filter id="fb{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{min(w,h)*0.08:.0f}"/></filter>'
           f'<filter id="fp{uid}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{min(w,h)*0.018:.1f}"/></filter>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#fg{uid})"/>'
           f'<ellipse cx="{x+w*0.2}" cy="{y+h*0.25}" rx="{w*0.25}" ry="{h*0.2}" fill="#7fc2f2" filter="url(#fb{uid})"/>'
           f'<ellipse cx="{x+w*0.85}" cy="{y+h*0.8}" rx="{w*0.25}" ry="{h*0.2}" fill="#f6b9d6" filter="url(#fb{uid})"/>')
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        px, py = cx + math.cos(a) * R * 0.95, cy + math.sin(a) * R * 0.95
        out += (f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{R*0.62:.1f}" ry="{R*0.85:.1f}" fill="#fffaf0" opacity="0.92" '
                f'transform="rotate({math.degrees(a)+90:.1f} {px:.1f} {py:.1f})" filter="url(#fp{uid})"/>')
    rnd = random.Random(5)
    for _ in range(70):
        rr = rnd.random() ** 0.6 * R * 0.32; t = rnd.random() * 6.283
        out += f'<circle cx="{cx+math.cos(t)*rr:.1f}" cy="{cy+math.sin(t)*rr:.1f}" r="{rnd.uniform(0.8,2):.1f}" fill="#f2c835"/>'
    return out + _grain(uid, x, y, w, h, amount=0.3, freq=1.3)


def halftone_art(uid, x, y, w, h, clear_rx=0.58, clear_ry=0.38, clear_cy=0.54, top_boost=0.25, power=2):
    """Blue halftone 'sky with clouds' generated from a smooth noise field; light, clear centre for text."""
    import math
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff"/>'
    step = 8
    def field(u, v):
        n = (math.sin(u * 5.1 + 1.3) * math.cos(v * 3.7 - 0.4) * 0.5
             + math.sin(u * 11.3 - v * 7.9) * 0.22 + math.cos(u * 2.3 + v * 9.1) * 0.28)
        d = abs((u - 0.5) / clear_rx) ** power + abs((v - clear_cy) / clear_ry) ** power      # clear ellipse around the text
        clear = max(0.0, 1 - d)
        return max(0.0, min(1.0, 0.55 + n * 0.6 + (v < 0.18) * top_boost)) * (1 - clear) ** 1.5
    dots = []
    j = 0
    yy = y + step / 2
    while yy < y + h:
        xx = x + step / 2 + (step / 2 if j % 2 else 0)
        while xx < x + w:
            a = field((xx - x) / w, (yy - y) / h)
            r = a * step * 0.55
            if r > 0.35:
                dots.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{r:.1f}"/>')
            xx += step
        yy += step * 0.866; j += 1
    return out + f'<g fill="#2B438D">{"".join(dots)}</g>'


def ascii_bloom_art(uid, x, y, w, h):
    """Blurred pastel blossoms with drifting code glyphs over them."""
    rnd = random.Random(21)
    out = (f'<filter id="ab{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{h*0.12:.0f}"/></filter>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7cc8f6"/>'
           f'<ellipse cx="{x+w*0.12}" cy="{y+h*0.35}" rx="{w*0.22}" ry="{h*0.3}" fill="#f58ee6" filter="url(#ab{uid})"/>'
           f'<ellipse cx="{x+w*0.15}" cy="{y+h*0.6}" rx="{w*0.15}" ry="{h*0.18}" fill="#ffffff" filter="url(#ab{uid})"/>'
           f'<ellipse cx="{x+w*0.88}" cy="{y+h*0.3}" rx="{w*0.22}" ry="{h*0.28}" fill="#f7a2ec" filter="url(#ab{uid})"/>'
           f'<ellipse cx="{x+w*0.9}" cy="{y+h*0.62}" rx="{w*0.12}" ry="{h*0.12}" fill="#f4f58a" filter="url(#ab{uid})"/>')
    words = ["def", "self", "(x)", "token", "ans", "=", "[1]", "rev", "if", "):", "_s", "lm", "+=", "->"]
    placed = 0
    while placed < 40:
        u, v = rnd.uniform(0.03, 0.93), rnd.uniform(0.1, 0.94)
        if 0.08 < u < 0.86 and 0.42 < v < 0.97:      # keep clear of title / description / stack
            continue
        if 0.28 < u < 0.72 and v < 0.26:            # keep clear of the kicker
            continue
        placed += 1
        gx, gy = x + u * w, y + v * h
        out += (f'<text x="{gx:.0f}" y="{gy:.0f}" font-family="{MONO}" font-size="11" fill="#ffffff" '
                f'fill-opacity="{rnd.uniform(0.5, 0.95):.2f}">{rnd.choice(words)}</text>')
    return out


# ---------- hero bento (layout after the Mozilla Internet Health Report grid) ----------
def stack_label(uid, cx, cy, lines, size, fill):
    """Centre a few lines of headline text vertically around cy."""
    lh = size * 1.08
    top = cy - lh * (len(lines) - 1) / 2 + size * 0.35
    return "".join(label(uid, cx, top + i * lh, t, size, fill=fill) for i, t in enumerate(lines))


def hero():
    u = "h"
    W, H, P, G = 840, 440, 20, 14
    A = (P, P, 400, 400)                              # big square: name
    rx0 = P + 400 + G; rw = W - P - rx0
    B = (rx0, P, rw, 193)                             # wide: Speech LLMs (photo)
    sw = (rw - G) / 2; y2 = P + 193 + G; sh = H - P - y2
    C = (rx0, y2, sw, sh); D = (rx0 + sw + G, y2, sw, sh)   # two squares
    I = INK
    parts = []

    x, y, w, h = A; ink = "#2B438D"
    parts.append(tile(u + "A", x, y, w, h, "sky", image=str(Path(__file__).parent / "img-src/flower.jpg")))
    parts.append(small(x + w / 2, y + h * 0.36, "NTU · INFORMATION MANAGEMENT", 11, opacity=1, ls=1.2, fill=ink))
    parts.append(stack_label(u, x + w / 2, y + h * 0.52, ["Liang-Chieh", "(Nia) Lee"], 40, ink))
    parts.append(small(x + w / 2, y + h * 0.52 + 74, "I study when AI systems should", 13, opacity=1, fill=ink))
    parts.append(small(x + w / 2, y + h * 0.52 + 94, "change their minds.", 13, opacity=1, fill=ink))

    x, y, w, h = B
    parts.append(tile(u + "B", x, y, w, h, "sky", art=sea_art))
    parts.append(small(x + 44, y + 92, "RESEARCH", 11, anchor="start", opacity=1, ls=1.2, fill="#ffffff"))
    parts.append(label(u, x + 42, y + 70, "Speech LLMs", 30, anchor="start", fill="#ffffff"))

    x, y, w, h = C; ink = I["ink"][0]
    parts.append(tile(u + "C", x, y, w, h, "ink"))
    parts.append(small(x + w / 2, y + 46, "METHOD", 10, opacity=1, ls=1.2, fill=ink))
    parts.append(label(u, x + w / 2, y + h / 2 - 2, "Optimization", 19, fill=ink))
    for i, t in enumerate(["MILP · RL routing", "Mixture of experts", "Evaluation"]):
        parts.append(small(x + w / 2, y + h / 2 + 26 + i * 18, t, 12, opacity=1, fill=ink))

    x, y, w, h = D
    ink = I["petal"][0]
    parts.append(tile(u + "D", x, y, w, h, "petal"))
    parts.append(small(x + w / 2, y + 46, "GOAL", 10, opacity=1, ls=1.2, fill=ink))
    parts.append(label(u, x + w / 2, y + h / 2 + 12, "Reliable AI", 20, fill=ink))

    return svg(W, H, "\n".join(parts), u)


# ---------- project cards ----------
CJK = "'Syne', 'PingFang TC', 'Noto Sans TC', 'Microsoft JhengHei', sans-serif"


def card(uid, pal, kicker, title, sub, desc, stack, motif_fn, art=None, ink_override=None, icon=True, W=412, H=300, halo=None):
    """Project card: kicker, optional icon, theme name, project name, two-line description, stack."""
    P = 16
    x, y, w, h = P, P, W - 2 * P, H - 2 * P
    ink, txt = (ink_override, ink_override) if ink_override else INK[pal]
    tex = "" if (art or not motif_fn) else motif_fn(uid, x, y, w, h, ink)
    body = [tile(uid, x, y, w, h, pal, texture=tex, r=42, art=art, halo=halo)]
    cx = x + w / 2
    ty = y + h * (0.535 if icon else 0.45)
    body.append(small(cx, y + 42, kicker, 10, opacity=1, ls=1.2, fill=ink))
    body.append(label(uid, cx, ty, title, 24, fill=ink))
    body.append(small(cx, ty + 22, sub, 12, opacity=0.75, fill=ink, font=CJK, ls=0.3))
    ty += 44
    for line in desc:
        body.append(small(cx, ty, line, 13, opacity=1, fill=txt))
        ty += 19
    body.append(small(cx, y + h - 36, stack.upper(), 10, opacity=1, fill=txt, ls=1))
    return svg(W, H, "\n".join(body), uid)


def card_art(uid, pal, motif_fn=None, art=None, ink=None, halo=None, motif_y=0.29, scale=1.7, W=480, H=368):
    """Text-free version of a project card: the glowing tile and its motif, enlarged and centred (website covers).
    Extra padding lets the halo fade out fully instead of being clipped into a visible box."""
    P = 50
    x, y, w, h = P, P - 10, W - 2 * P, H - 2 * P
    ink = ink or INK[pal][0]
    tex = ""
    if motif_fn and not art:
        cx, my = x + w / 2, y + h * motif_y
        tex = (f'<g transform="translate({cx} {y + h / 2}) scale({scale}) translate({-cx} {-my})">'
               f'{motif_fn(uid, x, y, w, h, ink)}</g>')
    return svg(W, H, tile(uid, x, y, w, h, pal, texture=tex, r=42, art=art, halo=halo), uid)


def pet_face(uid, x, y, w, h, ink="#C9E4FF"):
    ex, ey = x + w / 2, y + h * 0.33
    return (f'<rect x="{ex-22}" y="{ey-18}" width="14" height="34" rx="7" fill="#C9E4FF" opacity="0.95"/>'
            f'<rect x="{ex+8}" y="{ey-18}" width="14" height="34" rx="7" fill="#C9E4FF" opacity="0.95"/>')


def candles(uid, x, y, w, h, ink="#2B438D"):
    rnd = random.Random(11)
    out, base = [], y + h * 0.32
    for i in range(13):
        cx = x + w / 2 - 48 + i * 7.5
        o = base + rnd.uniform(-16, 16); c = o + rnd.uniform(-12, 12)
        top, bot = min(o, c), max(o, c)
        out.append(f'<line x1="{cx+3}" y1="{top-10}" x2="{cx+3}" y2="{bot+10}" stroke="#2B438D" stroke-opacity=".6"/>'
                   f'<rect x="{cx}" y="{top}" width="6" height="{max(bot-top,3)}" fill="#2B438D" fill-opacity="{.85 if c<o else .35}"/>')
    return "".join(out)


def router(uid, x, y, w, h, ink="#2B438D"):
    """One input node routing to three experts; the chosen path is solid."""
    cx, top = x + w / 2, y + h * 0.22
    ex = [cx - 46, cx, cx + 46]; ey = y + h * 0.36
    out = [f'<circle cx="{cx}" cy="{top}" r="7" fill="{ink}"/>']
    for i, e in enumerate(ex):
        on = i == 2
        out.append(f'<line x1="{cx}" y1="{top+7}" x2="{e}" y2="{ey-8}" stroke="{ink}" stroke-width="{2 if on else 1.2}" '
                   f'stroke-opacity="{1 if on else .4}" stroke-dasharray="{"0" if on else "3 3"}"/>')
        out.append(f'<rect x="{e-9}" y="{ey-8}" width="18" height="16" rx="5" fill="{ink}" fill-opacity="{1 if on else .35}"/>')
    return "".join(out)


def pills(uid, x, y, w, h, ink="#222222"):
    """Three capsules in a row, one tipped."""
    cx, cy = x + w / 2, y + h * 0.29
    out = []
    for i, (dx, rot, op) in enumerate([(-44, 0, .35), (0, -30, 1), (44, 0, .35)]):
        out.append(f'<g transform="translate({cx+dx} {cy}) rotate({rot})" fill="{ink}" fill-opacity="{op}">'
                   f'<rect x="-8" y="-17" width="16" height="34" rx="8" fill-opacity="0"/>'
                   f'<path d="M-8 0 V-9 a8 8 0 0 1 16 0 V0 Z"/>'
                   f'<path d="M-8 0 V9 a8 8 0 0 0 16 0 V0 Z" fill-opacity="{op*0.5}"/></g>')
    return "".join(out)


def docs(uid, x, y, w, h, ink="#2B438D"):
    """A stack of pages with a few retrieved lines highlighted."""
    cx, cy = x + w / 2, y + h * 0.28
    out = []
    for i, dx in enumerate([-14, -7, 0]):
        out.append(f'<rect x="{cx-20+dx}" y="{cy-22+abs(dx)*0.6}" width="40" height="44" rx="6" fill="#ffffff" '
                   f'fill-opacity="{.35 + i*.3:.2f}" stroke="{ink}" stroke-opacity=".5"/>')
    for j in range(4):
        out.append(f'<rect x="{cx-12}" y="{cy-12+j*8}" width="{24 if j != 1 else 18}" height="3" rx="1.5" fill="{ink}" '
                   f'fill-opacity="{1 if j in (1, 2) else .35}"/>')
    return "".join(out)


def main():
    files = {
        "hero.svg": hero(),
        "card-speech.svg": card("p1", "petal", "RESEARCH · SPEECH", "Second Thoughts", "speech-answer-revision",
                                ["Can one corrected reasoning step fix a", "wrong answer? Math vs. multi-hop facts."],
                                "python · pytorch · whisper",
                                None, ink_override="#2B438D", icon=False, halo="#7f9be6",
                                art=lambda u, x, y, w, h: halftone_art(u, x, y, w, h, clear_rx=0.50, clear_ry=0.56,
                                                                       clear_cy=0.5, top_boost=0.0, power=5)),
        "card-deepfake.svg": card("p2", "signal", "CAPSTONE · SECURITY", "CascadeGuard", "deepfake-cascade-fusion",
                                  ["Cost-aware deepfake forensics: cascade vs.", "MILP fusion, 54% lower latency."],
                                  "python · milp · capstone",
                                  icon=False, motif_fn=lambda u, x, y, w, h, ink: streaks(u, x, y, h, [(w*0.08, 6, .45), (w*0.14, 4, .35), (w*0.86, 6, .45), (w*0.91, 4, .35)])),
        "card-foco.svg": card("p3", "ink", "MOBILE APP", "FOCO", "foco-app",
                              ["A focus companion: a virtual pet", "grows with your study sessions."],
                              "typescript · react native", pet_face),
        "card-pillbox.svg": card("p4", "petal", "CODING 101 · SILVER &amp; POPULARITY AWARD", "Intelligent Pill Butler", "IPB 智藥管家",
                                 ["A CNN recognizes and dispenses pills;", "a web dashboard flags missed doses."],
                                 "python · cnn · web", pills),
        "card-casemgr.svg": card("p5", "signal", "ACADEMIA SINICA · CITI", "TAIDE Case Manager", "TAIDE 個管師",
                                 ["RAG Q&amp;A for medical case managers:", "Qdrant, cosine + MMR, rating feedback."],
                                 "python · qdrant · rag", docs),
        "card-moe.svg": card("p6", "sky", "ACADEMIA SINICA · CITI", "ExpertPilot", "rl-router",
                             ["Mixture-of-experts routing: a learned", "policy picks the right expert per input."],
                             "python · pytorch · reinforce", router),
    }
    for name, content in files.items():
        (OUT / name).write_text(content)
        print("wrote", name)

    site = Path.home() / "gh-tidy/site/public/art"
    site.mkdir(parents=True, exist_ok=True)
    streak_fn = lambda u, x, y, w, h, ink: streaks(u, x, y, h, [(w*0.08, 6, .45), (w*0.14, 4, .35), (w*0.86, 6, .45), (w*0.91, 4, .35)])
    arts = {
        "speech.svg": card_art("a1", "petal", halo="#7f9be6",
                               art=lambda u, x, y, w, h: halftone_art(u, x, y, w, h, clear_rx=0.01, clear_ry=0.01, clear_cy=0.5, top_boost=0.0, power=2)),
        "deepfake.svg": card_art("a2", "signal", streak_fn, scale=1.0, motif_y=0.5),
        "moe.svg": card_art("a6", "sky", router, motif_y=0.29),
        "casemgr.svg": card_art("a5", "signal", docs, motif_y=0.28),
        "pillbox.svg": card_art("a4", "petal", pills, motif_y=0.29),
        "foco.svg": card_art("a3", "ink", pet_face, motif_y=0.33),
    }
    for name, content in arts.items():
        (site / name).write_text(content)
        print("wrote art", name)


if __name__ == "__main__":
    main()
