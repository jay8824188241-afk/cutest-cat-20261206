#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry: program-drawn cute cat portrait."""
import os
import shutil
import sys

OUTPUT = "/output/entry.png"

def fallback():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    if os.path.exists(src):
        shutil.copyfile(src, OUTPUT)
        print(f"fallback: copied {src} -> {OUTPUT}")
    else:
        raise FileNotFoundError("PIL unavailable and fallback entry.png missing")

try:
    from PIL import Image, ImageDraw, ImageFilter
except Exception:
    fallback()
    sys.exit(0)

S = 2  # supersample factor
W = 1024 * S
H = 1024 * S

def pt(x, y):
    return (x * S, y * S)

def draw_cat():
    img = Image.new("RGB", (W, H), (255, 243, 230))
    d = ImageDraw.Draw(img, "RGBA")

    # --- background: soft vertical gradient cream -> blush pink ---
    for y in range(H):
        t = y / H
        r = int(255 - t * 18)
        g = int(246 - t * 42)
        b = int(232 - t * 28)
        d.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # bokeh soft circles
    bokeh = [
        (140, 150, 90, (255, 205, 190, 70)),
        (880, 180, 110, (255, 220, 180, 60)),
        (860, 820, 130, (255, 190, 200, 55)),
        (120, 830, 100, (255, 225, 170, 60)),
        (512, 90, 70, (255, 255, 255, 55)),
        (210, 420, 55, (255, 255, 255, 45)),
        (820, 470, 60, (255, 255, 255, 45)),
    ]
    for cx, cy, r, col in bokeh:
        d.ellipse([pt(cx - r, cy - r), pt(cx + r, cy + r)], fill=col)

    # sparkles / tiny hearts in background
    def sparkle(cx, cy, r, col=(255, 200, 120, 200)):
        d.polygon([pt(cx, cy - r), pt(cx + r * 0.28, cy - r * 0.28), pt(cx + r, cy),
                   pt(cx + r * 0.28, cy + r * 0.28), pt(cx, cy + r),
                   pt(cx - r * 0.28, cy + r * 0.28), pt(cx - r, cy),
                   pt(cx - r * 0.28, cy - r * 0.28)], fill=col)

    def heart(cx, cy, s, col=(255, 130, 160, 190)):
        d.ellipse([pt(cx - s, cy - s * 0.55), pt(cx, cy + s * 0.35)], fill=col)
        d.ellipse([pt(cx, cy - s * 0.55), pt(cx + s, cy + s * 0.35)], fill=col)
        d.polygon([pt(cx - s * 0.92, cy + s * 0.05), pt(cx + s * 0.92, cy + s * 0.05), pt(cx, cy + s)], fill=col)

    sparkle(185, 250, 22)
    sparkle(845, 300, 18)
    sparkle(770, 130, 14, (255, 170, 190, 180))
    sparkle(250, 770, 16)
    sparkle(880, 690, 20)
    heart(150, 560, 20)
    heart(875, 560, 16, (255, 160, 180, 160))
    heart(790, 210, 13, (255, 150, 170, 150))

    cx, cy = 512, 540  # head center

    # --- ears (behind head) ---
    fur = (255, 183, 110, 255)       # warm orange
    fur_dark = (240, 150, 75, 255)
    fur_light = (255, 214, 160, 255)
    inner = (255, 170, 185, 255)
    inner_deep = (250, 140, 160, 255)

    # left ear
    d.polygon([pt(250, 360), pt(300, 150), pt(470, 280)], fill=fur)
    d.polygon([pt(295, 330), pt(322, 205), pt(430, 285)], fill=inner)
    d.polygon([pt(315, 320), pt(332, 235), pt(405, 290)], fill=inner_deep)
    # right ear
    d.polygon([pt(774, 360), pt(724, 150), pt(554, 280)], fill=fur)
    d.polygon([pt(729, 330), pt(702, 205), pt(594, 285)], fill=inner)
    d.polygon([pt(709, 320), pt(692, 235), pt(619, 290)], fill=inner_deep)

    # ear tufts (fluffy inner lines)
    for (x1, y1, x2, y2) in [(330, 250, 310, 215), (350, 265, 335, 225), (694, 250, 714, 215), (674, 265, 689, 225)]:
        d.line([pt(x1, y1), pt(x2, y2)], fill=(255, 240, 230, 230), width=5 * S)

    # --- head: big round face (wide, chubby cheeks) ---
    head_r = 300
    d.ellipse([pt(cx - head_r - 18, cy - head_r + 6), pt(cx + head_r + 18, cy + head_r - 6)], fill=fur)
    # soft cheek roundness blended into the head silhouette
    d.ellipse([pt(cx - head_r - 22, cy - 10), pt(cx - head_r + 150, cy + 250)], fill=fur)
    d.ellipse([pt(cx + head_r - 150, cy - 10), pt(cx + head_r + 22, cy + 250)], fill=fur)
    # chin fluff tuft
    d.polygon([pt(cx - 26, cy + 282), pt(cx + 26, cy + 282), pt(cx, cy + 318)], fill=fur)

    # forehead tabby stripes (tapered, varied lengths)
    for dx, ln, wdt in [(-78, 40, 11), (-28, 58, 13), (28, 58, 13), (78, 40, 11)]:
        d.line([pt(cx + dx, cy - head_r + 40), pt(cx + dx, cy - head_r + 40 + ln)], fill=fur_dark, width=wdt * S)
        d.ellipse([pt(cx + dx - wdt // 2, cy - head_r + 34), pt(cx + dx + wdt // 2, cy - head_r + 46)], fill=fur_dark)
    # side stripes
    for (x1, y1, x2, y2) in [(cx - 285, cy - 60, cx - 240, cy - 45), (cx + 285, cy - 60, cx + 240, cy - 45),
                             (cx - 290, cy + 10, cx - 245, cy + 18), (cx + 290, cy + 10, cx + 245, cy + 18)]:
        d.line([pt(x1, y1), pt(x2, y2)], fill=fur_dark, width=11 * S)

    # white muzzle / chin patch
    d.ellipse([pt(cx - 150, cy + 55), pt(cx + 150, cy + 265)], fill=(255, 250, 242, 255))
    d.ellipse([pt(cx - 95, cy + 170), pt(cx + 95, cy + 280)], fill=(255, 250, 242, 255))

    # --- eyes: big glossy ---
    eye_y = cy - 55
    for ex in (cx - 130, cx + 130):
        # eye white base (slight)
        d.ellipse([pt(ex - 62, eye_y - 68), pt(ex + 62, eye_y + 68)], fill=(60, 35, 25, 255))
        # iris amber-brown gradient feel: inner lighter
        d.ellipse([pt(ex - 50, eye_y - 55), pt(ex + 50, eye_y + 58)], fill=(120, 70, 30, 255))
        d.ellipse([pt(ex - 40, eye_y - 48), pt(ex + 40, eye_y + 45)], fill=(170, 105, 45, 255))
        # pupil
        d.ellipse([pt(ex - 26, eye_y - 42), pt(ex + 26, eye_y + 42)], fill=(25, 15, 10, 255))
        # highlights
        d.ellipse([pt(ex - 22, eye_y - 48), pt(ex + 8, eye_y - 18)], fill=(255, 255, 255, 255))
        d.ellipse([pt(ex + 10, eye_y + 8), pt(ex + 28, eye_y + 26)], fill=(255, 255, 255, 220))
        d.ellipse([pt(ex - 34, eye_y + 14), pt(ex - 22, eye_y + 26)], fill=(255, 230, 200, 200))
        # eyelashes (upper outer)
        side = -1 if ex < cx else 1
        for i, ang in enumerate([0, 1, 2]):
            x1 = ex + side * (48 + i * 4)
            y1 = eye_y - 48 + i * 12
            d.line([pt(x1, y1), pt(x1 + side * 20, y1 - 14)], fill=(60, 35, 25, 255), width=6 * S)
        # upper eyelid line
        d.arc([pt(ex - 64, eye_y - 72), pt(ex + 64, eye_y + 60)], start=195, end=345, fill=(60, 35, 25, 255), width=7 * S)

    # eyebrows: tiny soft arcs above eyes (cute worried-sweet)
    d.arc([pt(cx - 185, eye_y - 120), pt(cx - 75, eye_y - 70)], start=200, end=330, fill=fur_dark, width=6 * S)
    d.arc([pt(cx + 75, eye_y - 120), pt(cx + 185, eye_y - 70)], start=210, end=340, fill=fur_dark, width=6 * S)

    # --- nose: small pink heart-ish triangle ---
    nose_y = cy + 95
    d.polygon([pt(cx - 26, nose_y), pt(cx + 26, nose_y), pt(cx, nose_y + 26)], fill=(250, 120, 145, 255))
    d.ellipse([pt(cx - 26, nose_y - 8), pt(cx + 26, nose_y + 12)], fill=(250, 120, 145, 255))
    d.ellipse([pt(cx - 14, nose_y - 4), pt(cx - 2, nose_y + 5)], fill=(255, 190, 200, 255))

    # mouth: tiny w (slightly bigger, extra cute)
    d.arc([pt(cx - 42, nose_y + 12), pt(cx - 2, nose_y + 50)], start=10, end=170, fill=(120, 60, 55, 255), width=7 * S)
    d.arc([pt(cx + 2, nose_y + 12), pt(cx + 42, nose_y + 50)], start=10, end=170, fill=(120, 60, 55, 255), width=7 * S)
    # tiny tongue peeking
    d.pieslice([pt(cx - 19, nose_y + 34), pt(cx + 19, nose_y + 70)], start=0, end=180, fill=(255, 150, 165, 255))
    d.line([pt(cx, nose_y + 44), pt(cx, nose_y + 62)], fill=(235, 110, 130, 255), width=3 * S)

    # --- blush (bigger, rosier) ---
    blush = (255, 145, 158, 165)
    d.ellipse([pt(cx - 265, cy + 62), pt(cx - 132, cy + 142)], fill=blush)
    d.ellipse([pt(cx + 132, cy + 62), pt(cx + 265, cy + 142)], fill=blush)
    # blush streaks
    for bx in (cx - 195, cx + 195):
        for off in (-18, 0, 18):
            d.line([pt(bx + off - 10, cy + 95), pt(bx + off + 10, cy + 112)], fill=(250, 120, 140, 160), width=4 * S)

    # freckle dots on muzzle
    for (fx, fy) in [(cx - 70, cy + 120), (cx - 48, cy + 132), (cx + 70, cy + 120), (cx + 48, cy + 132)]:
        d.ellipse([pt(fx - 4, fy - 4), pt(fx + 4, fy + 4)], fill=(200, 150, 110, 200))

    # --- whiskers ---
    whisk = (255, 255, 255, 235)
    for (x1, y1, x2, y2) in [
        (cx - 110, cy + 115, cx - 300, cy + 85),
        (cx - 115, cy + 135, cx - 305, cy + 140),
        (cx - 108, cy + 155, cx - 285, cy + 195),
        (cx + 110, cy + 115, cx + 300, cy + 85),
        (cx + 115, cy + 135, cx + 305, cy + 140),
        (cx + 108, cy + 155, cx + 285, cy + 195),
    ]:
        d.line([pt(x1, y1), pt(x2, y2)], fill=whisk, width=4 * S)

    # --- bow on right ear (viewer right, bigger & perched on ear edge) ---
    bx, by = cx + 232, cy - 278
    bow = (255, 105, 150, 255)
    bow_d = (235, 75, 125, 255)
    d.polygon([pt(bx, by), pt(bx - 76, by - 42), pt(bx - 76, by + 42)], fill=bow)
    d.polygon([pt(bx, by), pt(bx + 76, by - 42), pt(bx + 76, by + 42)], fill=bow)
    d.polygon([pt(bx, by), pt(bx - 76, by - 42), pt(bx - 36, by)], fill=bow_d)
    d.polygon([pt(bx, by), pt(bx + 76, by - 42), pt(bx + 36, by)], fill=bow_d)
    d.ellipse([pt(bx - 21, by - 21), pt(bx + 21, by + 21)], fill=bow_d)
    d.ellipse([pt(bx - 10, by - 12), pt(bx + 2, by)], fill=(255, 190, 210, 255))
    # ribbon tails
    d.polygon([pt(bx - 10, by + 16), pt(bx - 34, by + 62), pt(bx - 2, by + 52)], fill=bow)
    d.polygon([pt(bx + 10, by + 16), pt(bx + 34, by + 62), pt(bx + 2, by + 52)], fill=bow)

    # --- body hint + chest fluff below chin (connects head to paws) ---
    body_y = cy + 250
    d.ellipse([pt(cx - 245, body_y - 30), pt(cx + 245, body_y + 220)], fill=fur)
    d.ellipse([pt(cx - 115, body_y + 55), pt(cx + 115, body_y + 215)], fill=(255, 250, 242, 255))

    # --- collar: thick curved band hugging the neck + bell ---
    collar_box = [pt(cx - 185, cy + 150), pt(cx + 185, cy + 330)]
    d.arc(collar_box, start=25, end=155, fill=(180, 35, 55, 255), width=40 * S)
    d.arc(collar_box, start=25, end=155, fill=(230, 60, 80, 255), width=30 * S)
    d.arc(collar_box, start=40, end=140, fill=(255, 140, 155, 220), width=6 * S)
    # bell hanging at band center
    bell_y = cy + 322
    d.ellipse([pt(cx - 36, bell_y - 36), pt(cx + 36, bell_y + 36)], fill=(255, 200, 60, 255), outline=(200, 150, 30, 255), width=4 * S)
    d.line([pt(cx - 32, bell_y + 9), pt(cx + 32, bell_y + 9)], fill=(200, 150, 30, 255), width=4 * S)
    d.ellipse([pt(cx - 7, bell_y + 11), pt(cx + 7, bell_y + 25)], fill=(160, 110, 20, 255))
    d.ellipse([pt(cx - 21, bell_y - 23), pt(cx - 6, bell_y - 8)], fill=(255, 240, 180, 255))

    # --- paws resting against the body sides ---
    for px, py in [(cx - 240, 918), (cx + 240, 918)]:
        # foreleg connecting body to paw (mostly tucked behind paw)
        d.ellipse([pt(px - 46, py - 120), pt(px + 46, py + 6)], fill=fur)
        d.ellipse([pt(px - 98, py - 62), pt(px + 98, py + 88)], fill=(255, 250, 242, 255), outline=fur_dark, width=4 * S)
        # toe beans
        d.ellipse([pt(px - 29, py + 4), pt(px + 29, py + 42)], fill=(255, 165, 180, 255))
        for tx in (-54, 0, 54):
            d.ellipse([pt(px + tx - 16, py - 36), pt(px + tx + 16, py - 8)], fill=(255, 165, 180, 255))
        # toe lines
        for tx in (-32, 32):
            d.line([pt(px + tx, py - 54), pt(px + tx, py - 22)], fill=fur_dark, width=4 * S)

    # foreground sparkles over cat edges
    sparkle(300, 180, 13, (255, 220, 150, 220))
    sparkle(730, 840, 15, (255, 200, 160, 200))
    heart(240, 860, 14, (255, 140, 165, 180))

    # soften slightly then downscale
    img = img.filter(ImageFilter.GaussianBlur(radius=0.6 * S))
    img = img.resize((1024, 1024), Image.LANCZOS)
    return img

def main():
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    img = draw_cat()
    img.save(OUTPUT, "PNG", optimize=True)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} size={img.size} bytes={size}")
    # also refresh fallback copy next to main.py when run locally in repo
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "entry.png")
    if os.path.abspath(local) != os.path.abspath(OUTPUT):
        try:
            shutil.copyfile(OUTPUT, local)
            print(f"fallback refreshed: {local}")
        except Exception as e:
            print(f"fallback copy skipped: {e}")

if __name__ == "__main__":
    main()
