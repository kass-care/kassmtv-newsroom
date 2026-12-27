"""KASS-mtv cartoon kit: the fixed cast and props for the daily cartoon.

A scene file (see cartoons/README.md) imports this kit and defines:
  TITLE  = "Msimu wa ahadi"          # short title shown at the top
  PANELS = [("2022", svg), ...]      # 1 or 2 panels: (corner label or "", svg)

Every panel is drawn in its own box: 1000 wide, PANEL_H[n] tall
(n = number of panels). x=0 is the left edge, y=0 the top; the ground
line is about GROUND(n). Characters are placed by their FEET (or, for
Mheshimiwa, the point where the podium top meets his body).

The cast (all fictional; never draw or name real people):
  mheshimiwa()  any politician, no party colours
  wanjiku()     a mother with a baby on her back and a sufuria
  child()       a hungry child
  kijana()      a young person (job seeker, voter, boda boda rider)
  ughaibuni()   a Kenyan abroad, with suitcase and phone
"""

INK = "#1d1d1f"
SKIN_A = "#8a5536"
SKIN_B = "#6a3f26"
SKIN_C = "#a0673f"
PANEL_W = 1000
PANEL_H = {1: 1140, 2: 560}


def GROUND(n=2):
    return PANEL_H[n] - 130


def _limb(d, colour, w=22):
    return (f'<path d="{d}" fill="none" stroke-width="{w + 8}" stroke="{INK}"/>'
            f'<path d="{d}" fill="none" stroke-width="{w}" stroke="{colour}"/>')


def _esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- the cast

def mheshimiwa(x, y, s=1.0, belly=1.0, mood="grin", arm="mic", suit="#4a5361"):
    """Politician. (x, y) = podium top. mood: grin | sly | worried | shout.
    arm: mic | wave | point | none."""
    b = belly
    faces = {
        "grin": '<path d="M-30,-234 L-8,-230 M30,-234 L8,-230" fill="none"/><path d="M-30,-185 Q0,-150 30,-185 Q0,-172 -30,-185 Z" fill="#fff"/>',
        "sly": '<path d="M-30,-238 L-8,-228 M30,-238 L8,-228" fill="none"/><path d="M-26,-186 Q4,-170 28,-192" fill="none"/>',
        "worried": '<path d="M-28,-228 L-8,-236 M28,-228 L8,-236" fill="none"/><path d="M-18,-180 Q0,-192 18,-180" fill="none"/><path d="M44,-236 q6,12 0,16 q-6,-4 0,-16 Z" fill="#6ec6ff" stroke="none"/>',
        "shout": '<path d="M-30,-236 L-8,-228 M30,-236 L8,-228" fill="none"/><ellipse cx="0" cy="-180" rx="18" ry="14" fill="#5d1a1a"/>',
    }
    arms = {
        "mic": _limb(f"M{80*b},-110 C120,-150 140,-190 128,-232", suit)
        + f'<circle cx="128" cy="-240" r="15" fill="{SKIN_A}"/><rect x="112" y="-292" width="14" height="40" rx="5" fill="#222" transform="rotate(-25 120 -270)"/><circle cx="104" cy="-296" r="13" fill="#555"/>',
        "wave": _limb(f"M{80*b},-110 C130,-150 150,-200 150,-250", suit)
        + f'<circle cx="150" cy="-262" r="17" fill="{SKIN_A}"/>',
        "point": _limb(f"M{80*b},-110 C140,-130 180,-150 210,-160", suit)
        + f'<circle cx="214" cy="-162" r="15" fill="{SKIN_A}"/>',
        "none": _limb(f"M{85*b},-100 C{120*b},-60 {115*b},-20 {95*b},10", suit),
    }
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<path d="M{-95*b},40 C{-110*b},-60 {-80*b},-140 0,-140 C{80*b},-140 {110*b},-60 {95*b},40 Z" fill="{suit}"/>
<path d="M-28,-138 L0,-60 L28,-138 Z" fill="#fff"/><path d="M0,-128 L-11,-110 L0,-50 L11,-110 Z" fill="#c62828"/>
<path d="M-30,-138 L-6,-62 L-44,-100 Z" fill="#3a414d"/><path d="M30,-138 L6,-62 L44,-100 Z" fill="#3a414d"/>
{_limb(f"M{-85*b},-100 C{-120*b},-60 {-115*b},-20 {-95*b},10", suit)}
{arms.get(arm, arms["none"])}
<rect x="-16" y="-160" width="32" height="26" fill="{SKIN_A}"/>
<circle cx="-52" cy="-205" r="13" fill="{SKIN_A}"/><circle cx="52" cy="-205" r="13" fill="{SKIN_A}"/>
<ellipse cx="0" cy="-210" rx="52" ry="58" fill="{SKIN_A}"/>
<path d="M-50,-228 C-48,-275 48,-275 50,-228 C40,-252 -40,-252 -50,-228 Z" fill="#2b2b2b"/>
<circle cx="-18" cy="-218" r="5" fill="{INK}" stroke="none"/><circle cx="18" cy="-218" r="5" fill="{INK}" stroke="none"/>
<path d="M-6,-208 Q0,-196 8,-206" fill="none"/>
{faces.get(mood, faces["grin"])}
</g>'''


def mheshimiwa_standing(x, y, s=1.0, belly=1.0, mood="grin", arm="wave"):
    """Politician with legs, no podium. (x, y) = feet."""
    legs = (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4">'
            '<rect x="-48" y="-70" width="36" height="70" fill="#3a414d"/><rect x="12" y="-70" width="36" height="70" fill="#3a414d"/>'
            '<path d="M-58,0 h50 M8,0 h50" stroke-width="10"/></g>')
    return legs + mheshimiwa(x, y - 100 * s, s, belly, mood, arm)


def wanjiku(x, y, s=1.0, mood="happy", pot="empty", baby=True):
    """Mother. (x, y) = feet. mood: happy | sad | angry. pot: empty | full | none."""
    mouths = {"happy": '<path d="M-14,-262 Q0,-248 14,-262" fill="none"/>',
              "sad": '<path d="M-13,-252 Q0,-262 13,-252" fill="none"/><path d="M-24,-292 L-8,-286 M24,-292 L8,-286" fill="none"/><path d="M-20,-268 q-4,10 0,14 q4,-4 0,-14 Z" fill="#6ec6ff" stroke="none"/>',
              "angry": '<path d="M-12,-254 h24" fill="none"/><path d="M-24,-294 L-8,-284 M24,-294 L8,-284" fill="none"/>'}
    tilt = -8 if mood == "happy" else 18
    food = '<ellipse cx="0" cy="-146" rx="40" ry="14" fill="#fff3c4"/><circle cx="-14" cy="-152" r="8" fill="#fff8e1"/><circle cx="12" cy="-154" r="9" fill="#fff8e1"/>' if pot == "full" else ""
    pot_svg = "" if pot == "none" else f'''<g transform="rotate({tilt} 0 -122)">{food}
<path d="M-50,-140 L50,-140 L42,-96 C30,-86 -30,-86 -42,-96 Z" fill="#b0bec5"/>
<ellipse cx="0" cy="-140" rx="50" ry="12" fill="{'#37474f' if pot == 'empty' else '#fff3c4'}"/>
<path d="M-50,-134 h-14 M50,-134 h14" stroke-width="6"/></g>'''
    baby_svg = f'''<circle cx="48" cy="-236" r="22" fill="{SKIN_B}"/><circle cx="54" cy="-240" r="3" fill="{INK}" stroke="none"/>
<path d="M30,-252 C40,-272 66,-268 68,-246" fill="#3b2a20"/>''' if baby else ""
    sling = '<path d="M-46,-196 C0,-150 40,-170 62,-214 L70,-196 C44,-146 -4,-130 -50,-176 Z" fill="#1565c0"/>' if baby else ""
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<rect x="-26" y="-40" width="16" height="40" fill="{SKIN_B}"/><rect x="10" y="-40" width="16" height="40" fill="{SKIN_B}"/>
<path d="M-34,0 h28 M6,0 h28" stroke-width="8"/>
{baby_svg}
<path d="M-48,-210 C-60,-120 -70,-60 -72,-36 L72,-36 C70,-60 60,-120 48,-210 C30,-222 -30,-222 -48,-210 Z" fill="#e8772e"/>
<g stroke="none" fill="#ffd54f"><circle cx="-30" cy="-160" r="9"/><circle cx="10" cy="-170" r="9"/><circle cx="34" cy="-130" r="9"/>
<circle cx="-40" cy="-90" r="9"/><circle cx="0" cy="-110" r="9"/><circle cx="40" cy="-70" r="9"/><circle cx="-10" cy="-60" r="9"/></g>
<g stroke="none" fill="#2e7d32"><circle cx="-12" cy="-138" r="4"/><circle cx="22" cy="-96" r="4"/><circle cx="-26" cy="-118" r="4"/></g>
{sling}
{_limb("M-44,-196 C-70,-160 -60,-130 -30,-120", SKIN_B, 15)}
{_limb("M44,-196 C70,-160 60,-130 30,-120", SKIN_B, 15)}
{pot_svg}
<rect x="-11" y="-232" width="22" height="18" fill="{SKIN_B}"/>
<ellipse cx="0" cy="-272" rx="36" ry="42" fill="{SKIN_B}"/>
<path d="M-40,-280 C-44,-334 44,-334 40,-280 C30,-300 -30,-300 -40,-280 Z" fill="#2e7d32"/>
<path d="M30,-310 C56,-320 62,-298 46,-290 C58,-306 44,-312 30,-304 Z" fill="#2e7d32"/>
<circle cx="-13" cy="-276" r="4" fill="{INK}" stroke="none"/><circle cx="13" cy="-276" r="4" fill="{INK}" stroke="none"/>
{mouths.get(mood, mouths["happy"])}
</g>'''


def child(x, y, s=1.0, mood="sad"):
    """Child. (x, y) = feet. mood: sad | happy."""
    mouth = '<path d="M-8,-136 Q0,-142 8,-136" fill="none"/>' if mood == "sad" else '<path d="M-9,-140 Q0,-130 9,-140" fill="none"/>'
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<rect x="-16" y="-36" width="11" height="36" fill="{SKIN_B}"/><rect x="5" y="-36" width="11" height="36" fill="{SKIN_B}"/>
<path d="M-28,-120 L28,-120 L32,-34 L-32,-34 Z" fill="#8d6e63"/>
<path d="M-10,-80 l6,6 M10,-60 l-5,7" fill="none" stroke-width="3"/>
{_limb("M26,-112 C52,-120 62,-140 66,-156", SKIN_B, 10)}
<circle cx="0" cy="-150" r="30" fill="{SKIN_B}"/>
<circle cx="-9" cy="-152" r="3.5" fill="{INK}" stroke="none"/><circle cx="9" cy="-152" r="3.5" fill="{INK}" stroke="none"/>
{mouth}
</g>'''


def kijana(x, y, s=1.0, mood="hopeful", prop="certificate", shirt="#26a69a"):
    """Young person. (x, y) = feet. mood: hopeful | sad | angry | happy.
    prop: certificate | phone | ballot | money | helmet | none."""
    faces = {"hopeful": '<path d="M-12,-282 Q0,-272 12,-282" fill="none"/>',
             "happy": '<path d="M-16,-284 Q0,-264 16,-284 Z" fill="#fff"/>',
             "sad": '<path d="M-12,-274 Q0,-284 12,-274" fill="none"/><path d="M-22,-312 L-8,-306 M22,-312 L8,-306" fill="none"/>',
             "angry": '<path d="M-12,-276 h24" fill="none"/><path d="M-24,-316 L-8,-306 M24,-316 L8,-306" fill="none"/>'}
    props = {
        "certificate": '<g transform="translate(70,-170) rotate(-10)"><rect x="-34" y="-24" width="68" height="48" fill="#fffde7"/><path d="M-22,-8 h44 M-22,4 h30" stroke-width="3"/><circle cx="20" cy="14" r="7" fill="#c62828" stroke="none"/></g>',
        "phone": '<rect x="56" y="-206" width="26" height="44" rx="5" fill="#263238"/><rect x="60" y="-200" width="18" height="30" fill="#4fc3f7" stroke="none"/>',
        "ballot": '<g transform="translate(72,-176) rotate(-8)"><rect x="-26" y="-34" width="52" height="68" fill="#fff"/><path d="M-14,-10 l8,8 l16,-18" stroke="#2e7d32" stroke-width="5" fill="none"/></g>',
        "money": '<g transform="translate(72,-176) rotate(-8)"><rect x="-34" y="-18" width="68" height="36" rx="3" fill="#81c784"/><text x="0" y="8" text-anchor="middle" font-family="Archivo" font-size="16" fill="#1b5e20" stroke="none">200</text></g>',
        "helmet": '<path d="M40,-170 a32,30 0 0 1 64,0 Z" fill="#fbc02d"/>',
        "none": "",
    }
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<rect x="-30" y="-120" width="26" height="120" fill="#1e3a5f"/><rect x="4" y="-120" width="26" height="120" fill="#1e3a5f"/>
<path d="M-40,0 h38 M2,0 h38" stroke-width="10" stroke="#f5f5f5"/><path d="M-40,0 h38 M2,0 h38" stroke-width="4"/>
<path d="M-46,-232 C-50,-180 -44,-140 -40,-112 L40,-112 C44,-140 50,-180 46,-232 C26,-244 -26,-244 -46,-232 Z" fill="{shirt}"/>
{_limb("M-44,-224 C-70,-190 -66,-150 -56,-126", SKIN_C, 15)}
{_limb("M44,-224 C70,-200 76,-180 66,-170", SKIN_C, 15)}
{props.get(prop, "")}
<rect x="-11" y="-254" width="22" height="22" fill="{SKIN_C}"/>
<ellipse cx="0" cy="-292" rx="34" ry="40" fill="{SKIN_C}"/>
<path d="M-34,-300 C-36,-340 36,-340 34,-300 C24,-318 -24,-318 -34,-300 Z" fill="#212121"/>
<circle cx="-12" cy="-296" r="4" fill="{INK}" stroke="none"/><circle cx="12" cy="-296" r="4" fill="{INK}" stroke="none"/>
{faces.get(mood, faces["hopeful"])}
</g>'''


def ughaibuni(x, y, s=1.0, mood="happy"):
    """Kenyan abroad: coat, suitcase, phone. (x, y) = feet. mood: happy | worried."""
    face = '<path d="M-12,-282 Q0,-270 12,-282" fill="none"/>' if mood == "happy" else '<path d="M-12,-274 Q0,-282 12,-274" fill="none"/><path d="M-22,-310 L-8,-304 M22,-310 L8,-304" fill="none"/>'
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<rect x="-70" y="-90" width="56" height="80" rx="8" fill="#6d4c41"/><path d="M-52,-90 v-14 h20 v14" fill="none"/>
<rect x="-26" y="-110" width="22" height="110" fill="#37474f"/><rect x="4" y="-110" width="22" height="110" fill="#37474f"/>
<path d="M-34,0 h30 M4,0 h30" stroke-width="10"/>
<path d="M-48,-236 C-54,-170 -50,-120 -46,-96 L46,-96 C50,-120 54,-170 48,-236 C26,-248 -26,-248 -48,-236 Z" fill="#455a64"/>
<path d="M0,-240 L0,-100" fill="none"/>
{_limb("M-46,-226 C-62,-190 -56,-130 -42,-100", "#455a64", 15)}
{_limb("M46,-226 C70,-200 74,-190 62,-176", "#455a64", 15)}
<rect x="54" y="-206" width="24" height="40" rx="5" fill="#263238"/><rect x="58" y="-200" width="16" height="26" fill="#66bb6a" stroke="none"/>
<path d="M-38,-60 h-14" fill="none"/>
<rect x="-11" y="-256" width="22" height="20" fill="{SKIN_A}"/>
<ellipse cx="0" cy="-292" rx="34" ry="40" fill="{SKIN_A}"/>
<path d="M-34,-300 C-36,-338 36,-338 34,-300 C24,-316 -24,-316 -34,-300 Z" fill="#212121"/>
<circle cx="-12" cy="-296" r="4" fill="{INK}" stroke="none"/><circle cx="12" cy="-296" r="4" fill="{INK}" stroke="none"/>
{face}
</g>'''


# ---------------------------------------------------------------- props

def sky(n=2, mood="day"):
    """Background. mood: day | dusk | night | dry."""
    col = {"day": "#bfe3f5", "dusk": "#f3c9a1", "night": "#2c3e66", "dry": "#d9cfc0"}.get(mood, "#bfe3f5")
    out = f'<rect x="0" y="0" width="{PANEL_W}" height="{PANEL_H[n]}" fill="{col}"/>'
    if mood == "day":
        out += '<circle cx="920" cy="70" r="40" fill="#ffd54f"/>'
    if mood == "night":
        out += '<circle cx="900" cy="80" r="34" fill="#fff8e1"/>'
    return out


def ground(n=2, mood="green"):
    """Ground strip. mood: green | dry | road | city."""
    col = {"green": "#a5d6a7", "dry": "#c8b68e", "road": "#9e9e9e", "city": "#b0bec5"}.get(mood, "#a5d6a7")
    g = GROUND(n)
    return f'<rect x="0" y="{g}" width="{PANEL_W}" height="{PANEL_H[n] - g}" fill="{col}"/>'


def crowd(y, n=9, x0=20, x1=980, col="#90a4ae", seed=4):
    import random
    r_ = random.Random(seed)
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + r_.randint(-15, 15)
        r = r_.randint(22, 28)
        out.append(f'<g fill="{col}"><circle cx="{x}" cy="{y-70}" r="{r}"/><path d="M{x-40},{y} C{x-40},{y-50} {x+40},{y-50} {x+40},{y} Z"/></g>')
    return "".join(out)


def podium(x, y, top="VOTE", bottom="MHESHIMIWA"):
    return f'''<g transform="translate({x},{y})" stroke="{INK}" stroke-width="4" stroke-linejoin="round">
<path d="M-130,0 L130,0 L110,200 L-110,200 Z" fill="#6d4c41"/>
<rect x="-140" y="-14" width="280" height="22" rx="6" fill="#8d6e63"/>
<rect x="-100" y="40" width="200" height="70" rx="8" fill="#fff8e1"/>
<text x="0" y="70" text-anchor="middle" font-family="Archivo" font-size="22" fill="{INK}" stroke="none">{_esc(top)}</text>
<text x="0" y="98" text-anchor="middle" font-family="Archivo" font-size="22" fill="#c62828" stroke="none">{_esc(bottom)}</text>
</g>'''


def sign(x, y, lines, tilt=0, old=False, note=""):
    """Signpost. (x, y) = foot of the post. lines: 1-2 short lines; note: small third line."""
    h = 90 + (24 if note else 0)
    fill = "#d7c37a" if old else "#fff59d"
    t = "".join(f'<text x="{x}" y="{y-205+i*29}">{_esc(l)}</text>' for i, l in enumerate(lines[:2]))
    if note:
        t += f'<text x="{x}" y="{y-145}" font-family="InterB" font-size="18" fill="#4e342e">{_esc(note)}</text>'
    return f'''<g stroke="{INK}" stroke-width="4"><rect x="{x-6}" y="{y-150}" width="12" height="150" fill="#795548"/>
<rect x="{x-118}" y="{y-240}" width="236" height="{h}" rx="6" fill="{fill}" transform="rotate({tilt} {x} {y-150})"/></g>
<g transform="rotate({tilt} {x} {y-150})" font-family="Archivo" font-size="21" text-anchor="middle" fill="{INK}">{t}</g>'''


def leaflet(x, y, rot=0, text="AHADI"):
    return f'''<g transform="translate({x},{y}) rotate({rot})"><rect x="-48" y="-18" width="96" height="36" rx="3" fill="#fffde7" stroke="{INK}" stroke-width="3"/>
<text x="0" y="7" text-anchor="middle" font-family="Archivo" font-size="16" fill="#c62828">{_esc(text)}</text></g>'''


def weeds(xs, y):
    return "".join(f'<path d="M{wx},{y+4} q-6,-30 -14,-44 M{wx},{y+4} q4,-34 12,-48 M{wx},{y+4} q0,-26 2,-36" stroke="#558b2f" stroke-width="4" fill="none"/>' for wx in xs)


def pothole(x, y, w=60):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w/5}" fill="#8d7b5e"/>'


def money_bag(x, y, s=1.0, label="KSh"):
    return f'''<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4">
<path d="M-50,0 C-70,-60 -40,-100 -16,-110 L16,-110 C40,-100 70,-60 50,0 Z" fill="#c8a165"/>
<path d="M-20,-110 L-30,-132 L30,-132 L20,-110" fill="#a1887f"/>
<text x="0" y="-40" text-anchor="middle" font-family="Archivo" font-size="26" fill="#3e2723" stroke="none">{_esc(label)}</text></g>'''


def box(x, y, w, h, colour="#eceff1", label=""):
    """Generic box: building, ballot box, shop. (x, y) = bottom-left."""
    t = f'<text x="{x+w/2}" y="{y-h/2+9}" text-anchor="middle" font-family="Archivo" font-size="24" fill="{INK}">{_esc(label)}</text>' if label else ""
    return f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{colour}" stroke="{INK}" stroke-width="4"/>{t}'


def bubble(x, y, w, h, tx, ty, lines, size=24, think=False, side="bottom"):
    """Speech bubble (or thought bubble with think=True). (tx, ty) = speaker's mouth.
    side: bottom | left | right — where the tail leaves the bubble."""
    fill = "#fff"
    if think:
        mx, my = x + w / 2, y + h
        tail = f'<circle cx="{tx}" cy="{ty}" r="7" fill="{fill}"/><circle cx="{(tx*2+mx)/3}" cy="{(ty*2+my)/3}" r="12" fill="{fill}"/>'
        cover = ""
    elif side == "left":
        tail = f'<path d="M{x+4},{y+h*0.5} L{tx},{ty} L{x+4},{y+h*0.78} Z" fill="{fill}"/>'
        cover = f'<path d="M{x+4},{y+h*0.5+3} L{x+4},{y+h*0.78-3}" stroke="{fill}" stroke-width="8"/>'
    elif side == "right":
        tail = f'<path d="M{x+w-4},{y+h*0.5} L{tx},{ty} L{x+w-4},{y+h*0.78} Z" fill="{fill}"/>'
        cover = f'<path d="M{x+w-4},{y+h*0.5+3} L{x+w-4},{y+h*0.78-3}" stroke="{fill}" stroke-width="8"/>'
    else:
        tail = f'<path d="M{x+w*0.35},{y+h-4} L{tx},{ty} L{x+w*0.55},{y+h-4} Z" fill="{fill}"/>'
        cover = f'<path d="M{x+w*0.35+3},{y+h-4} L{x+w*0.55-3},{y+h-4}" stroke="{fill}" stroke-width="8"/>'
    rx = h / 2 if think else 26
    y0 = y + h / 2 - (len(lines) - 1) * size * 1.25 / 2 + size * 0.35
    t = "".join(f'<tspan x="{x+w/2}" dy="{0 if i == 0 else size*1.25}">{_esc(l)}</tspan>' for i, l in enumerate(lines))
    return (f'<g stroke="{INK}" stroke-width="4">{tail}<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>{cover}'
            f'<text y="{y0}" text-anchor="middle" font-family="InterB" font-size="{size}" fill="{INK}" stroke="none">{t}</text></g>')


def caption_box(x, y, w, text, size=22):
    """Narration box in a panel corner, e.g. 'Siku ya kura...'."""
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{size*2}" rx="8" fill="#fff59d" stroke="{INK}" stroke-width="4"/>'
            f'<text x="{x+w/2}" y="{y+size*1.35}" text-anchor="middle" font-family="InterB" font-size="{size}" fill="{INK}">{_esc(text)}</text></g>')


# ---------------------------------------------------------------- the page

def page(title, panels, fonts_dir):
    """Whole 1080 x 1350 cartoon page as an HTML document."""
    n = len(panels)
    if n not in PANEL_H:
        raise SystemExit("STOP: a cartoon has 1 or 2 panels")
    ph = PANEL_H[n]
    gap = 20
    parts = []
    for i, (label, inner) in enumerate(panels):
        py = 118 + i * (ph + gap)
        tag = ""
        if label:
            tag = (f'<rect x="20" y="22" width="{max(120, 26 + 22*len(label))}" height="50" rx="10" fill="{INK}"/>'
                   f'<text x="{20 + max(120, 26 + 22*len(label))/2}" y="57" text-anchor="middle" font-family="Archivo" font-size="30" fill="#ffd54f">{_esc(label)}</text>')
        parts.append(f'''<clipPath id="p{i}"><rect x="0" y="0" width="{PANEL_W}" height="{ph}" rx="18"/></clipPath>
<g transform="translate(40,{py})"><g clip-path="url(#p{i})">{inner}{tag}</g>
<rect x="0" y="0" width="{PANEL_W}" height="{ph}" rx="18" fill="none" stroke="{INK}" stroke-width="6"/></g>''')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350">
<rect width="1080" height="1350" fill="#0b1530"/>
<path d="M40,52 l34,18 l-34,18 Z" fill="none" stroke="#e53935" stroke-width="7" stroke-linejoin="round"/>
<text x="88" y="84" font-family="Archivo" font-size="38" fill="#fff">KASS-mtv</text>
<text x="300" y="84" font-family="InterB" font-size="26" fill="#ffd54f">CARTOON</text>
<text x="1040" y="84" text-anchor="end" font-family="InterB" font-size="26" fill="#b0bec5">{_esc(title)}</text>
{"".join(parts)}
<text x="540" y="1300" text-anchor="middle" font-family="InterB" font-size="22" fill="#cfd8dc">Opinion · Characters are fictional · kassmtvusa.com</text>
<rect x="0" y="1326" width="1080" height="8" fill="#111"/><rect x="0" y="1334" width="1080" height="8" fill="#c62828"/><rect x="0" y="1342" width="1080" height="8" fill="#2e7d32"/>
</svg>'''
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Archivo;src:url(file://{fonts_dir}/ArchivoBlack-Regular.ttf)}}
@font-face{{font-family:InterB;src:url(file://{fonts_dir}/Inter-Bold.otf)}}
body{{margin:0}}</style></head><body>{svg}</body></html>'''


# ---------------------------------------------------------------- video tags
# Mark pieces so tools/make_cartoon_video.py knows what to animate:
# k-char (people walk in / Mheshimiwa rises), k-prop (drops in), k-bubble (pops in order).

def _tag(fn, cls, enter=""):
    def wrapped(*a, **k):
        return f'<g class="{cls}" data-enter="{enter}">{fn(*a, **k)}</g>'
    wrapped.__doc__ = fn.__doc__
    return wrapped


_raw_mheshimiwa = mheshimiwa


def _standing(x, y, s=1.0, belly=1.0, mood="grin", arm="wave"):
    legs = (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="4">'
            '<rect x="-48" y="-70" width="36" height="70" fill="#3a414d"/><rect x="12" y="-70" width="36" height="70" fill="#3a414d"/>'
            '<path d="M-58,0 h50 M8,0 h50" stroke-width="10"/></g>')
    return legs + _raw_mheshimiwa(x, y - 100 * s, s, belly, mood, arm)


_standing.__doc__ = mheshimiwa_standing.__doc__
mheshimiwa = _tag(_raw_mheshimiwa, "k-char", "rise")
mheshimiwa_standing = _tag(_standing, "k-char", "side")
wanjiku = _tag(wanjiku, "k-char", "side")
child = _tag(child, "k-char", "side")
kijana = _tag(kijana, "k-char", "side")
ughaibuni = _tag(ughaibuni, "k-char", "side")
sign = _tag(sign, "k-prop", "drop")
leaflet = _tag(leaflet, "k-prop", "drop")
money_bag = _tag(money_bag, "k-prop", "drop")
box = _tag(box, "k-prop", "drop")
bubble = _tag(bubble, "k-bubble", "pop")
caption_box = _tag(caption_box, "k-bubble", "pop")
