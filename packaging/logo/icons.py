"""Generates all Peace Musical icons, Android adaptive resources, Desktop icons, and GitHub README artwork from peace_glyph.png."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(HERE, '../../')) + '/'
GLYPH = Image.open(os.path.join(HERE, 'peace_glyph.png')).convert('RGBA')


def squircle_poly(x0, y0, x1, y1, r):
    pts = []
    # Smooth superellipse-style rounded corners matching Android/iOS squircles
    corners = [
        (x1 - r, y0 + r, -math.pi / 2, 0.0),
        (x1 - r, y1 - r, 0.0, math.pi / 2),
        (x0 + r, y1 - r, math.pi / 2, math.pi),
        (x0 + r, y0 + r, math.pi, 3 * math.pi / 2),
    ]
    for cx, cy, a0, a1 in corners:
        for i in range(25):
            a = a0 + (a1 - a0) * i / 24.0
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_badge(n, rim=True):
    """Renders the dark glossy squircle badge with the crisp purple P-note emblem centered inside."""
    z = 4 if n > 256 else 8
    W = H = n * z
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    side = W if n <= 32 else int(W * 0.96)
    x0, y0 = (W - side) / 2.0, (H - side) / 2.0
    r = side * 0.238

    def fill_poly(poly, paint):
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).polygon(poly, fill=255)
        if isinstance(paint, Image.Image):
            im.paste(paint, (0, 0), m)
        else:
            im.paste(paint, (0, 0, W, H), m)

    if rim and n > 48:
        g = np.linspace(98, 34, H)[:, None] * np.ones((1, W))
        rim_arr = np.dstack([g * 0.93, g * 0.88, g, np.full((H, W), 255.0)]).astype('uint8')
        fill_poly(squircle_poly(x0, y0, x0 + side, y0 + side, r), Image.fromarray(rim_arr))
        e = max(side * 0.006, z * 0.8)
        x0 += e
        y0 += e
        side -= 2 * e
        r -= e

    # Deep obsidian-violet backdrop inside squircle
    fill_poly(squircle_poly(x0, y0, x0 + side, y0 + side, r), (8, 7, 13, 255))

    # Place P-note glyph cleanly centered with comfortable breathing room
    gw, gh = GLYPH.size
    target_h = int(side * 0.67)
    target_w = int(target_h * gw / gh)
    resized = GLYPH.resize((target_w, target_h), Image.LANCZOS)
    px = int((W - target_w) / 2 + side * 0.01)
    py = int((H - target_h) / 2)
    im.paste(resized, (px, py), resized)
    return im.resize((n, n), Image.LANCZOS)


def draw_adaptive_foreground(n=432):
    """Android 108dp adaptive icon foreground: glyph centered inside the 66dp safe zone."""
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0))
    gw, gh = GLYPH.size
    target_h = int(n * 0.56)
    target_w = int(target_h * gw / gh)
    resized = GLYPH.resize((target_w, target_h), Image.LANCZOS)
    im.paste(resized, (int((n - target_w) / 2 + n * 0.01), int((n - target_h) / 2)), resized)
    return im


# Monochrome vector silhouette matching the P + play-cutout + eighth-note head (evenOdd in 100x100 box)
MONO_P = (
    "M28,16 L54,16 C75,16 86,28 86,44 C86,60 74,70 54,70 L41,70 L41,78 "
    "C41,87 34,93 25,93 C17,93 12,88 12,81 C12,73 19,67 28,67 L28,67 L28,16 Z "
    "M43,29 L43,57 L69,43 Z"
)


def scale_path(d, size, pad=0.22):
    """Fits the 0..100 vector path neatly inside size x size."""
    import re
    s = size * (1.0 - 2 * pad) / 100.0
    dx, dy = size * pad, size * pad
    def sub(m):
        nums = m.group(0).split(',')
        return f'{float(nums[0])*s+dx:.2f},{float(nums[1])*s+dy:.2f}'
    return re.sub(r'\d+(?:\.\d+)?,\d+(?:\.\d+)?', sub, d)


if __name__ == '__main__':
    R = P + 'android/src/main/res/'
    os.makedirs(P + 'shared/res/raw', exist_ok=True)
    os.makedirs(P + 'desktop/icons', exist_ok=True)
    os.makedirs(R + 'drawable-nodpi', exist_ok=True)
    os.makedirs(R + 'drawable', exist_ok=True)

    # 1. Shared UI & Notification Badges
    draw_badge(512).save(P + 'shared/res/raw/badge.webp', lossless=True, method=6)
    draw_badge(288).save(R + 'drawable-nodpi/ic_badge.webp', lossless=True)

    # 2. Android Adaptive Foreground + Monochrome + Notification icons
    old_xml_front = R + 'drawable/ic_front.xml'
    if os.path.exists(old_xml_front):
        os.remove(old_xml_front)
    draw_adaptive_foreground(432).save(R + 'drawable-nodpi/ic_front.webp', lossless=True)

    X = '<vector xmlns:android="http://schemas.android.com/apk/res/android"'
    with open(R + 'drawable/ic_mono.xml', 'w') as f:
        f.write(f'{X} android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">'
                f'<path android:fillColor="#FFFFFFFF" android:fillType="evenOdd" android:pathData="{scale_path(MONO_P, 108, 0.24)}"/></vector>\n')
    with open(R + 'drawable/ic_note.xml', 'w') as f:
        f.write(f'{X} android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">'
                f'<path android:fillColor="#FFFFFFFF" android:fillType="evenOdd" android:pathData="{scale_path(MONO_P, 24, 0.14)}"/></vector>\n')

    # 3. Desktop icons (.png + .ico)
    for n in (16, 24, 32, 48, 64, 128, 256, 512):
        draw_badge(n).save(P + f'desktop/icons/{n}.png', optimize=True)
    sizes = (256, 128, 64, 48, 40, 32, 24, 20, 16)
    pics = [draw_badge(n) for n in sizes]
    pics[0].save(P + 'desktop/icons/peace-musical.ico', sizes=[(n, n) for n in sizes], append_images=pics[1:])
    old_ico = P + 'desktop/icons/1-wave.ico'
    if os.path.exists(old_ico):
        os.remove(old_ico)

    # 4. Android TV Banner (640x360) + GitHub README logo & banner
    draw_badge(512).save(os.path.join(HERE, 'peace-musical-logo.png'), optimize=True)

    banner = Image.new('RGBA', (640, 360), (14, 9, 24, 255))
    yy, xx = np.mgrid[0:360, 0:640]
    dist = np.clip(np.hypot((xx - 165) / 260.0, (yy - 180) / 220.0), 0, 1)
    bg_arr = np.zeros((360, 640, 4), dtype='uint8')
    bg_arr[..., 0] = (90 * (1 - dist) + 8 * dist).astype('uint8')
    bg_arr[..., 1] = (35 * (1 - dist) + 6 * dist).astype('uint8')
    bg_arr[..., 2] = (145 * (1 - dist) + 13 * dist).astype('uint8')
    bg_arr[..., 3] = 255
    banner = Image.fromarray(bg_arr)
    emblem = draw_badge(216)
    banner.paste(emblem, (64, 72), emblem)
    fnt = ImageFont.truetype(P + 'shared/res/font/figtree_800.ttf', 46)
    fnt_sub = ImageFont.truetype(P + 'shared/res/font/figtree_600.ttf', 20)
    dr = ImageDraw.Draw(banner)
    dr.text((296, 134), 'Peace Musical', fill=(255, 255, 255, 255), font=fnt)
    dr.text((298, 196), 'Ad-free music & lossless audio', fill=(216, 180, 254, 230), font=fnt_sub)
    banner.save(R + 'drawable-nodpi/tv_banner.webp', lossless=True)
    banner.save(os.path.join(HERE, 'peace-musical-banner.png'), optimize=True)
    print('All Peace Musical icons & README banners generated cleanly!')
