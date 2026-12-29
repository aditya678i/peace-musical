"""Draws the Peace Musical logo and writes every icon the Android & Desktop apps use."""
import os, re, math
import numpy as np
from PIL import Image, ImageDraw

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../')

# Canvas 1254 x 1254; square tile occupies (286, 129.5) to (968, 811.5) -> 682 x 682 centered at (627, 470.5)
CX, CY = 627.0, 470.5
TILE = (286, 129.5, 968, 811.5)

# Glowing violet-to-orchid-to-cyan-violet gradient across the emblem disc
FROM, TO = (420, 620), (835, 310)
STOPS = [
    (0.0, (124, 58, 237)),   # deep electric violet (#7C3AED)
    (0.35, (176, 57, 251)),  # vivid orchid (#B039FB)
    (0.7, (217, 70, 239)),   # bright magenta (#D946EF)
    (1.0, (232, 121, 249)),  # luminous glow (#E879F9)
]


def squircle(x0, y0, x1, y1, r):
    k = 1.0 * r
    a = 0.47 * k
    return (
        f'M{x0+k:.2f} {y0:.2f} L{x1-k:.2f} {y0:.2f} '
        f'C{x1-a:.2f} {y0:.2f} {x1:.2f} {y0+a:.2f} {x1:.2f} {y0+k:.2f} '
        f'L{x1:.2f} {y1-k:.2f} C{x1:.2f} {y1-a:.2f} {x1-a:.2f} {y1:.2f} {x1-k:.2f} {y1:.2f} '
        f'L{x0+k:.2f} {y1:.2f} C{x0+a:.2f} {y1:.2f} {x0:.2f} {y1-a:.2f} {x0:.2f} {y1-k:.2f} '
        f'L{x0:.2f} {y0+k:.2f} C{x0:.2f} {y0+a:.2f} {x0+a:.2f} {y0:.2f} {x0+k:.2f} {y0:.2f} Z'
    )


def circle_path(cx, cy, r):
    c = 0.5522847498 * r
    return (
        f'M{cx:.2f} {cy-r:.2f} '
        f'C{cx+c:.2f} {cy-r:.2f} {cx+r:.2f} {cy-c:.2f} {cx+r:.2f} {cy:.2f} '
        f'C{cx+r:.2f} {cy+c:.2f} {cx+c:.2f} {cy+r:.2f} {cx:.2f} {cy+r:.2f} '
        f'C{cx-c:.2f} {cy+r:.2f} {cx-r:.2f} {cy+c:.2f} {cx-r:.2f} {cy:.2f} '
        f'C{cx-r:.2f} {cy-c:.2f} {cx-c:.2f} {cy-r:.2f} {cx:.2f} {cy-r:.2f} Z'
    )


def capsule(x1, y1, x2, y2, r):
    """Exact rounded-end capsule from (x1, y1) to (x2, y2) with half-width r."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy * r, ux * r
    k = 0.5522847498
    # 4 points on endcaps
    p1x, p1y = x1 + nx, y1 + ny
    p2x, p2y = x2 + nx, y2 + ny
    p3x, p3y = x2 - nx, y2 - ny
    p4x, p4y = x1 - nx, y1 - ny
    # tangents along +u / -u
    tx, ty = ux * r * k, uy * r * k
    kx, ky = -uy * r * k, ux * r * k
    e2x, e2y = x2 + ux * r, y2 + uy * r
    e1x, e1y = x1 - ux * r, y1 - uy * r
    return (
        f'M{p1x:.2f} {p1y:.2f} L{p2x:.2f} {p2y:.2f} '
        f'C{p2x+tx:.2f} {p2y+ty:.2f} {e2x+kx:.2f} {e2y+ky:.2f} {e2x:.2f} {e2y:.2f} '
        f'C{e2x-kx:.2f} {e2y-ky:.2f} {p3x+tx:.2f} {p3y+ty:.2f} {p3x:.2f} {p3y:.2f} '
        f'L{p4x:.2f} {p4y:.2f} '
        f'C{p4x-tx:.2f} {p4y-ty:.2f} {e1x-kx:.2f} {e1y-ky:.2f} {e1x:.2f} {e1y:.2f} '
        f'C{e1x+kx:.2f} {e1y+ky:.2f} {p1x-tx:.2f} {p1y-ty:.2f} {p1x:.2f} {p1y:.2f} Z'
    )


def arc_stroke(cx, cy, radius, a0_deg, a1_deg, half_w):
    """Smooth circular arc ribbon with rounded caps."""
    n = 28
    pts_out = []
    pts_in = []
    for i in range(n + 1):
        ang = math.radians(a0_deg + (a1_deg - a0_deg) * i / n)
        ca, sa = math.cos(ang), math.sin(ang)
        pts_out.append((cx + (radius + half_w) * ca, cy + (radius + half_w) * sa))
        pts_in.append((cx + (radius - half_w) * ca, cy + (radius - half_w) * sa))
    d = [f'M{pts_out[0][0]:.2f} {pts_out[0][1]:.2f}']
    for px, py in pts_out[1:]:
        d.append(f'L{px:.2f} {py:.2f}')
    # Rounded cap at end (a1)
    ang1 = math.radians(a1_deg)
    tx1, ty1 = -math.sin(ang1) * half_w, math.cos(ang1) * half_w
    d.append(f'C{pts_out[-1][0]+tx1:.2f} {pts_out[-1][1]+ty1:.2f} {pts_in[-1][0]+tx1:.2f} {pts_in[-1][1]+ty1:.2f} {pts_in[-1][0]:.2f} {pts_in[-1][1]:.2f}')
    for px, py in reversed(pts_in[:-1]):
        d.append(f'L{px:.2f} {py:.2f}')
    # Rounded cap at start (a0)
    ang0 = math.radians(a0_deg)
    tx0, ty0 = math.sin(ang0) * half_w, -math.cos(ang0) * half_w
    d.append(f'C{pts_in[0][0]+tx0:.2f} {pts_in[0][1]+ty0:.2f} {pts_out[0][0]+tx0:.2f} {pts_out[0][1]+ty0:.2f} {pts_out[0][0]:.2f} {pts_out[0][1]:.2f} Z')
    return ' '.join(d)


# Primary silhouette: luminous disc (R=236)
ONE = circle_path(CX, CY, 236)

# White inner "Peace Musical" mark:
# - Center axis stem + symmetrical Y peace legs
# - Framing harmonic wave equalizer bars + subtle outer upper-halo crown arcs
BARS_PATHS = [
    # Center vertical stem (also acts as central EQ bar)
    capsule(CX, CY - 142, CX, CY + 148, 16.5),
    # Peace left & right angled legs (from center slightly down to lower ring)
    capsule(CX, CY + 8, CX - 102, CY + 110, 15.5),
    capsule(CX, CY + 8, CX + 102, CY + 110, 15.5),
    # Symmetrical music wave bars flanking top-left and top-right with crisp clearance
    capsule(CX - 48, CY - 114, CX - 48, CY - 24, 13.5),
    capsule(CX + 48, CY - 114, CX + 48, CY - 24, 13.5),
    capsule(CX - 94, CY - 74, CX - 94, CY - 14, 13.5),
    capsule(CX + 94, CY - 74, CX + 94, CY - 14, 13.5),
    # Crisp outer peace circle framing arc (lower peace arc + subtle upper-side halo arcs)
    arc_stroke(CX, CY, 164, 24, 156, 14.0),
    arc_stroke(CX, CY, 164, 196, 232, 13.5),
    arc_stroke(CX, CY, 164, 308, 344, 13.5),
]
WAVE_ALL = ' '.join(BARS_PATHS)


def outline(d, sx=1.0, sy=1.0, dx=0.0, dy=0.0):
    n = [float(x) if re.match(r'[-\d.]', x) else x for x in re.findall(r'[A-Z]|-?[\d.]+', d)]
    polys = []
    out = []
    i = 0
    while i < len(n):
        c = n[i]
        i += 1
        if c == 'M':
            if out:
                polys.append([(x * sx + dx, y * sy + dy) for x, y in out])
            out = [(n[i], n[i + 1])]
            i += 2
        elif c == 'L':
            out.append((n[i], n[i + 1]))
            i += 2
        elif c == 'C':
            a = out[-1]
            b, q, e = [(n[i + k], n[i + k + 1]) for k in (0, 2, 4)]
            i += 6
            for t in np.linspace(0, 1, 24)[1:]:
                out.append(tuple((1 - t) ** 3 * a[k] + 3 * (1 - t) ** 2 * t * b[k] + 3 * (1 - t) * t * t * q[k] + t ** 3 * e[k] for k in (0, 1)))
        elif c == 'Z':
            if out:
                polys.append([(x * sx + dx, y * sy + dy) for x, y in out])
                out = []
    if out:
        polys.append([(x * sx + dx, y * sy + dy) for x, y in out])
    return polys


def draw(w, h, scale, cx, cy, tile=None, bars=True, corner=0.238, rim=False, bg=None):
    z = 4 if max(w, h) > 256 else 8
    W, H = w * z, h * z
    s = scale * z
    dx, dy = cx * z - CX * s, cy * z - CY * s
    im = Image.new('RGBA', (W, H), bg or (0, 0, 0, 0))

    def fill(polys, paint):
        m = Image.new('L', (W, H), 0)
        dr = ImageDraw.Draw(m)
        for poly in polys:
            if len(poly) >= 3:
                dr.polygon(poly, fill=255)
        if isinstance(paint, Image.Image):
            im.paste(paint, (0, 0), m)
        else:
            im.paste(paint, (0, 0, W, H), m)

    if tile:
        t = tile * z
        x0, y0 = (W - t) / 2, (H - t) / 2
        r = t * corner
        if rim:
            g = np.linspace(98, 36, H)[:, None] * np.ones((1, W))
            fill(outline(squircle(x0, y0, x0 + t, y0 + t, r)), Image.fromarray(np.dstack([g * .93, g * .88, g, np.full((H, W), 255)]).astype('uint8'), 'RGBA'))
            e = max(t * .006, z * .8)
            x0 += e
            y0 += e
            t -= 2 * e
            r -= e
        fill(outline(squircle(x0, y0, x0 + t, y0 + t, r)), (7, 6, 11, 255))

    yy, xx = np.mgrid[0:H, 0:W]
    v = np.array(TO, float) - FROM
    p = np.clip((((xx - dx) / s - FROM[0]) * v[0] + ((yy - dy) / s - FROM[1]) * v[1]) / (v @ v), 0, 1)
    col = np.dstack([np.interp(p, [q for q, _ in STOPS], [c[k] for _, c in STOPS]) for k in range(3)] + [np.full((H, W), 255.)]).astype('uint8')
    fill(outline(ONE, s, s, dx, dy), Image.fromarray(col, 'RGBA'))
    if bars:
        fill(outline(WAVE_ALL, s, s, dx, dy), (255, 255, 255, 255))
    return im.resize((w, h), Image.LANCZOS)


def icon(n):
    side = n if n <= 32 else n * .96
    k = side / (TILE[2] - TILE[0])
    g = k * (1.14 if n <= 24 else 1.06 if n <= 48 else 1.0)
    return draw(n, n, g, n / 2, n / 2, side, n > 20, 0.238, n > 48)


def place(d, s, dx, dy):
    return re.sub(r'(-?[\d.]+) (-?[\d.]+)', lambda m: f'{float(m[1])*s+dx:.2f},{float(m[2])*s+dy:.2f}', d)


if __name__ == '__main__':
    os.makedirs(P + 'shared/res/raw', exist_ok=True)
    os.makedirs(P + 'desktop/icons', exist_ok=True)
    R = P + 'android/src/main/res/'
    os.makedirs(R + 'drawable-nodpi', exist_ok=True)
    os.makedirs(R + 'drawable', exist_ok=True)

    icon(512).save(P + 'shared/res/raw/badge.webp', lossless=True, method=6)
    for n in (16, 24, 32, 48, 64, 128, 256, 512):
        icon(n).save(P + f'desktop/icons/{n}.png', optimize=True)
    sizes = (256, 128, 64, 48, 40, 32, 24, 20, 16)
    pics = [icon(n) for n in sizes]
    pics[0].save(P + 'desktop/icons/1-wave.ico', sizes=[(n, n) for n in sizes], append_images=pics[1:])
    icon(288).save(R + 'drawable-nodpi/ic_badge.webp', lossless=True)

    # Android adaptive icon foreground (108dp, middle 66dp visible)
    X = '<vector xmlns:android="http://schemas.android.com/apk/res/android"'
    s = 54.0 / 509.0
    dx, dy = 54.0 - CX * s, 54.0 - CY * s
    grad = (
        f'<aapt:attr name="android:fillColor"><gradient android:type="linear" '
        f'android:startX="{FROM[0]*s+dx:.2f}" android:startY="{FROM[1]*s+dy:.2f}" '
        f'android:endX="{TO[0]*s+dx:.2f}" android:endY="{TO[1]*s+dy:.2f}">'
        + ''.join('<item android:offset="%s" android:color="#FF%02X%02X%02X"/>' % (q, *c) for q, c in STOPS)
        + '</gradient></aapt:attr>'
    )
    big = 'android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"'
    bars_placed = place(WAVE_ALL, s, dx, dy)
    open(R + 'drawable/ic_front.xml', 'w').write(
        f'{X} xmlns:aapt="http://schemas.android.com/aapt" {big}>'
        f'<path android:pathData="{place(ONE, s, dx, dy)}">{grad}</path>'
        f'<path android:fillColor="#FFFFFFFF" android:pathData="{bars_placed}"/></vector>\n'
    )

    def mono_xml(size, k):
        m = size / 2.0
        d = [m - CX * k, m - CY * k]
        return (
            f'{X} android:width="{size}dp" android:height="{size}dp" '
            f'android:viewportWidth="{size}" android:viewportHeight="{size}">'
            f'<path android:fillColor="#FFFFFFFF" android:fillType="evenOdd" '
            f'android:pathData="{place(ONE, k, *d)} {place(WAVE_ALL, k, *d)}"/></vector>\n'
        )

    open(R + 'drawable/ic_mono.xml', 'w').write(mono_xml(108, s))
    open(R + 'drawable/ic_note.xml', 'w').write(mono_xml(24, 21.5 / 509.0))

    # Compose LogoArt.kt (682x682 local viewport)
    L = lambda c: '0xFF%02X%02X%02X' % c
    open(P + 'shared/src/app/bbmplay/ui/LogoArt.kt', 'w').write(
        'package app.bbmplay.ui\n\n'
        '/** Written by packaging/logo/icons.py: Peace Musical logo on a 682 x 682 tile. */\n'
        'internal object LogoArt {\n'
        f'    const val TILE = "{place(squircle(0, 0, 682, 682, 162), 1, 0, 0)}"\n'
        f'    const val ONE = "{place(ONE, 1, -286, -129.5)}"\n'
        f'    const val WAVE = "{place(WAVE_ALL, 1, -286, -129.5)}"\n'
        f'    const val X0 = {FROM[0]-286}f; const val Y0 = {FROM[1]-129.5}f; const val X1 = {TO[0]-286}f; const val Y1 = {TO[1]-129.5}f\n'
        f'    val stops = arrayOf({", ".join(f"{q}f to {L(c)}" for q, c in STOPS)})\n'
        '}\n'
    )

    # Android TV Banner (640x360 crisp raster)
    banner = Image.new('RGBA', (640, 360), (14, 9, 24, 255))
    yy, xx = np.mgrid[0:360, 0:640]
    dist = np.clip(np.hypot((xx - 165) / 260.0, (yy - 180) / 220.0), 0, 1)
    bg_arr = np.zeros((360, 640, 4), dtype='uint8')
    bg_arr[..., 0] = (90 * (1 - dist) + 8 * dist).astype('uint8')
    bg_arr[..., 1] = (35 * (1 - dist) + 6 * dist).astype('uint8')
    bg_arr[..., 2] = (145 * (1 - dist) + 13 * dist).astype('uint8')
    bg_arr[..., 3] = 255
    banner = Image.fromarray(bg_arr, 'RGBA')
    emblem = icon(220)
    banner.paste(emblem, (64, 70), emblem)
    try:
        from PIL import ImageFont
        font_path = P + 'shared/res/font/figtree_800.ttf'
        fnt = ImageFont.truetype(font_path, 48)
        fnt_sub = ImageFont.truetype(P + 'shared/res/font/figtree_600.ttf', 22)
        dr = ImageDraw.Draw(banner)
        dr.text((312, 134), 'Peace Musical', fill=(255, 255, 255, 255), font=fnt)
        dr.text((314, 198), 'Music without noise', fill=(216, 180, 254, 220), font=fnt_sub)
    except Exception:
        pass
    banner.save(R + 'drawable-nodpi/tv_banner.webp', lossless=True)
    print('All Peace Musical icons generated successfully!')
