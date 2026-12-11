#!/usr/bin/env python3
"""Draw the fridge-at-3am entry image (1024x1024 PNG, PIL only).

Concept: THE LEFTOVERS' 3 A.M. MEETING. Inside a dark fridge, under the
warm bulb, a pickle jar stands on a little table chairing a midnight
meeting of the leftovers: jam, mustard, milk and carrots listen around
it. A slice of cake with a bite taken out watches from the shelf, and a
small wall clock shows 3:00. One frame, one joke, no words at all.
Big flat shapes, high contrast, readable at thumbnail size.
"""
from PIL import Image, ImageDraw, ImageFilter
import math, random

W = H = 1024
random.seed(300)  # deterministic condensation dots

img = Image.new("RGB", (W, H), (6, 12, 22))
d = ImageDraw.Draw(img, "RGBA")

# ---- back-wall vertical gradient (dark navy, lighter toward the bulb) ----
top = (16, 34, 56)
bot = (4, 8, 16)
for y in range(H):
    t = y / H
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# ---- faint vertical wall seams ----
for x in (256, 768):
    d.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=3)

# ---- warm bulb glow (blurred radial layers) ----
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
g = ImageDraw.Draw(glow)
for r, a in ((420, 26), (300, 40), (190, 70), (110, 110)):
    g.ellipse([512 - r, 60 - r, 512 + r, 60 + r], fill=(255, 205, 110, a))
glow = glow.filter(ImageFilter.GaussianBlur(60))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")

# ---- light cone from the bulb down to the table ----
d.polygon([(470, 95), (554, 95), (700, 700), (324, 700)],
          fill=(255, 205, 110, 22))

# ---- shelves (back wall ledges) ----
for y in (300, 712):
    d.rounded_rectangle([28, y, 996, y + 18], radius=8, fill=(26, 48, 70, 255))
    d.line([(28, y + 18), (996, y + 18)], fill=(8, 16, 28, 255), width=3)

# ---- small wall clock showing 3:00 (hands only, no digits) ----
cx, cy, cr = 150, 150, 58
d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(232, 236, 240, 255),
          outline=(40, 50, 62, 255), width=6)
d.ellipse([cx - cr + 10, cy - cr + 10, cx + cr - 10, cy + cr - 10],
          outline=(150, 160, 175, 255), width=2)
# minute hand up (12), hour hand right (3)
d.line([(cx, cy), (cx, cy - cr + 16)], fill=(30, 38, 50, 255), width=7)
d.line([(cx, cy), (cx + cr - 20, cy)], fill=(30, 38, 50, 255), width=9)
d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(200, 60, 50, 255))

# ---- bulb fixture + bulb ----
d.rectangle([492, 0, 532, 26], fill=(70, 78, 88, 255))
d.ellipse([478, 22, 546, 96], fill=(255, 226, 150, 255),
          outline=(255, 190, 90, 255), width=4)
d.ellipse([500, 42, 524, 74], fill=(255, 244, 200, 255))

# ---- condensation dots on the back wall ----
for _ in range(90):
    x = random.randint(40, 984)
    y = random.randint(120, 980)
    r = random.randint(2, 5)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(200, 220, 240, 26))

# ---- shelf props, upper shelf: eggs + cake slice with a bite taken ----
for i, x in enumerate((80, 140, 200)):
    d.ellipse([x, 252, x + 52, 300], fill=(238, 232, 220, 255),
              outline=(180, 170, 155, 255), width=2)
# cake slice on a plate, right side of the top shelf
d.ellipse([770, 282, 950, 302], fill=(210, 214, 220, 255))  # plate
# slice: pink frosting triangle, bite notch at the front corner
d.polygon([(800, 282), (920, 282), (800, 196)], fill=(244, 170, 196, 255))
d.polygon([(800, 282), (920, 282), (812, 214)], fill=(250, 225, 200, 255))
d.polygon([(800, 196), (920, 282), (888, 282)], fill=(214, 110, 150, 255))
d.ellipse([884, 258, 924, 298], fill=(16, 34, 56, 255))  # the bite
d.ellipse([884, 258, 924, 298], outline=(244, 170, 196, 255), width=3)
# cherry on top
d.ellipse([792, 178, 816, 202], fill=(200, 30, 50, 255))
d.line([(804, 180), (812, 166)], fill=(60, 140, 70, 255), width=3)

# ---- floor shadow under the table ----
d.ellipse([252, 900, 772, 970], fill=(0, 0, 0, 90))

# ---- table (round wooden top + legs) ----
d.polygon([(330, 700), (694, 700), (668, 950), (356, 950)],
          fill=(96, 58, 30, 255))  # pedestal
d.ellipse([300, 640, 724, 730], fill=(146, 94, 52, 255))  # tabletop
d.ellipse([300, 640, 724, 700], fill=(178, 122, 70, 255))
d.ellipse([318, 648, 706, 686], fill=(196, 140, 84, 255))
# tiny papers on the table: the meeting's agenda (blank, no words)
d.polygon([(430, 668), (500, 660), (512, 690), (442, 698)], fill=(240, 238, 228, 255))
d.polygon([(560, 664), (620, 672), (610, 696), (552, 690)], fill=(232, 230, 220, 255))


def face(draw, cx, cy, r, look=(0, 0)):
    """Two wide eyes + small open smile, looking toward `look`."""
    ex, ey = r * 0.42, r * 0.30
    for sx in (-1, 1):
        ex0 = cx + sx * ex - 13 + look[0]
        ey0 = cy - ey - 14 + look[1]
        draw.ellipse([ex0, ey0, ex0 + 26, ey0 + 30], fill=(255, 255, 255, 255))
        draw.ellipse([ex0 + 8 + look[0], ey0 + 10 + look[1],
                      ex0 + 18 + look[0], ey0 + 22 + look[1]], fill=(20, 24, 30, 255))
    draw.arc([cx - 16, cy + 6, cx + 16, cy + 34], start=15, end=165,
             fill=(30, 20, 16, 255), width=5)


def jar(draw, x, y, w, h, body, lid, contents, look=(0, 0), arm_up=False):
    """A glass jar with a lid, contents, a face, and optional raised arms."""
    # arms behind the body: thick and light so they read against the dark
    if arm_up:
        arm_c = (150, 210, 115, 255)
        for sx in (-1, 1):
            ax = x + (6 if sx < 0 else w - 6)
            draw.line([(ax, y + h * 0.55), (ax + sx * 44, y - h * 0.12)],
                      fill=arm_c, width=17)
            draw.ellipse([ax + sx * 44 - 12, y - h * 0.12 - 12,
                          ax + sx * 44 + 12, y - h * 0.12 + 12], fill=arm_c)
    # glass body
    draw.rounded_rectangle([x, y, x + w, y + h], radius=22,
                           fill=contents, outline=(235, 242, 248, 255), width=5)
    # glass shine
    draw.rounded_rectangle([x + 12, y + 14, x + 30, y + h - 24], radius=9,
                           fill=(255, 255, 255, 70))
    # lid
    draw.rounded_rectangle([x - 4, y - 26, x + w + 4, y + 6], radius=10, fill=lid)
    draw.line([(x - 4, y - 8), (x + w + 4, y - 8)], fill=(0, 0, 0, 60), width=2)
    face(draw, x + w // 2, y + h // 2 - 6, w // 2, look)


def pickle_slices(draw, x, y, w, h):
    for px, py, pr in ((0.30, 0.30, 26), (0.62, 0.55, 30), (0.38, 0.72, 24),
                       (0.68, 0.28, 20)):
        cx, cy = x + w * px, y + h * py
        draw.ellipse([cx - pr, cy - pr * 0.7, cx + pr, cy + pr * 0.7],
                     fill=(52, 110, 44, 255), outline=(30, 70, 28, 255), width=3)
        draw.ellipse([cx - 8, cy - 5, cx + 8, cy + 5], fill=(140, 190, 90, 255))


def jam_blobs(draw, x, y, w, h):
    for px, py, pr in ((0.35, 0.35, 22), (0.65, 0.60, 26), (0.45, 0.75, 18)):
        cx, cy = x + w * px, y + h * py
        draw.ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=(150, 20, 40, 255))


def carrot_sticks(draw, x, y, w, h):
    for px, ang in ((0.30, -18), (0.55, 8), (0.72, -6)):
        cx = x + w * px
        draw.polygon([(cx - 12, y + 18), (cx + 12, y + 18),
                      (cx + 5, y + h - 14), (cx - 5, y + h - 14)],
                     fill=(232, 110, 30, 255))
        draw.line([(cx, y + 18), (cx, y + 4)], fill=(70, 150, 60, 255), width=5)


# ---- the chair: pickle jar standing ON the table, arms raised ----
PX, PY, PW, PH = 437, 452, 150, 190
pickle_slices(d, PX, PY, PW, PH)
jar(d, PX, PY, PW, PH, (60, 130, 50), (200, 60, 60), (96, 168, 74, 255),
    look=(0, -2), arm_up=True)
# chair's little paper hat (the meeting's chair)
d.polygon([(462, 428), (562, 428), (512, 396)], fill=(250, 240, 200, 255))
d.ellipse([500, 414, 524, 438], fill=(220, 40, 60, 255))

# ---- listeners, seated behind the table ----
# jam jar, left
JX, JY, JW, JH = 268, 520, 132, 172
jam_blobs(d, JX, JY, JW, JH)
jar(d, JX, JY, JW, JH, (170, 40, 55), (70, 78, 88), (196, 46, 64, 255),
    look=(10, 0))
# mustard jar, right
MX, MY, MW, MH = 624, 520, 132, 172
jar(d, MX, MY, MW, MH, (220, 170, 40), (200, 40, 40), (240, 190, 60, 255),
    look=(-10, 0))

# ---- front row: milk carton + carrot jar, leaning on the table edge ----
# milk carton
d.polygon([(368, 760), (452, 760), (452, 920), (368, 920)],
          fill=(245, 245, 240, 255), outline=(200, 205, 210, 255), width=3)
d.polygon([(368, 760), (392, 726), (428, 726), (452, 760)],
          fill=(220, 225, 230, 255), outline=(200, 205, 210, 255), width=3)
d.polygon([(392, 726), (428, 726), (428, 742), (392, 742)],
          fill=(90, 140, 200, 255))
d.rectangle([384, 800, 436, 860], fill=(90, 140, 200, 255))
d.ellipse([392, 812, 428, 848], fill=(255, 255, 255, 255))
face(d, 410, 830, 46, look=(6, -4))
# carrot jar, front right
CX, CY, CW, CH = 580, 748, 128, 172
carrot_sticks(d, CX, CY, CW, CH)
jar(d, CX, CY, CW, CH, (230, 120, 40), (90, 90, 96), (250, 190, 110, 255),
    look=(-8, -2))

# ---- vignette: darken the corners so the table glows ----
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
v = ImageDraw.Draw(vig)
v.ellipse([-260, -260, 1284, 1284], fill=(0, 0, 0, 0))
mask = Image.new("L", (W, H), 0)
m = ImageDraw.Draw(mask)
m.ellipse([-300, -300, 1324, 1324], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(180))
dark = Image.new("RGBA", (W, H), (2, 4, 10, 150))
img = Image.composite(img, Image.alpha_composite(img.convert("RGBA"), dark),
                      mask)
img = img.convert("RGB")

img.save("/home/hatch/workspace/makefun/fridge-3am-20261211/entry.png",
         optimize=True)
print("saved entry.png")
