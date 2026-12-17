#!/usr/bin/env python3
"""Original cartoon drawn programmatically with PIL (build-time only).

Scene: a frantic twin-bell alarm clock stands sinking into the belly of a
huge orange cat, clashing a cymbal and blasting an air horn at it, while the
cat sleeps blissfully with a pillow pressed over its ear. No text anywhere;
the clock face carries dots instead of numerals.
Rendered at 2x and downscaled to 1024x1024 for smooth edges.
"""
import math
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
OUT = 1024

INK = (74, 42, 32)
CREAM = (255, 243, 214)
ORANGE = (244, 140, 52)
ORANGE_D = (214, 104, 34)
ORANGE_L = (255, 176, 92)
BELLY = (255, 226, 178)
PINK = (244, 130, 140)
RED = (216, 54, 62)
RED_D = (172, 34, 48)
GOLD = (250, 190, 60)
GOLD_D = (224, 148, 32)
TEAL = (38, 128, 128)
TEAL_D = (26, 96, 104)
MINT = (150, 216, 196)
BLUE = (110, 190, 235)


def sc(v):
    return v * S


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W, W), CREAM)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def ell(self, cx, cy, rx, ry, fill, outline=INK, width=9):
        self.d.ellipse([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)],
                       fill=fill, outline=outline, width=sc(width) if outline else 1)

    def circle(self, cx, cy, r, fill, outline=INK, width=9):
        self.ell(cx, cy, r, r, fill, outline, width)

    def line(self, pts, fill=INK, width=9, joint="curve"):
        self.d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
                    width=sc(width), joint=joint)
        for x, y in (pts[0], pts[-1]):
            r = width / 2
            self.d.ellipse([sc(x - r), sc(y - r), sc(x + r), sc(y + r)], fill=fill)

    def arc(self, cx, cy, rx, ry, a0, a1, fill=INK, width=9):
        self.d.arc([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)],
                   a0, a1, fill=fill, width=sc(width))

    def poly(self, pts, fill, outline=INK, width=9):
        p = [(sc(x), sc(y)) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if outline:
            self.d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")

    def rrect(self, x0, y0, x1, y1, r, fill, outline=INK, width=9):
        self.d.rounded_rectangle([sc(x0), sc(y0), sc(x1), sc(y1)], radius=sc(r),
                                 fill=fill, outline=outline, width=sc(width))

    def paste_rot(self, layer, cx, cy, angle):
        rot = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
        self.img.paste(rot, (int(sc(cx) - rot.width / 2), int(sc(cy) - rot.height / 2)), rot)
        self.d = ImageDraw.Draw(self.img, "RGBA")


def blob(w, h, draw_fn):
    layer = Image.new("RGBA", (sc(w), sc(h)), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer, "RGBA"))
    return layer


def main():
    c = Canvas()
    d = c.d

    # ---- background: warm dawn wall (vertical gradient) ----
    top, bot = (255, 214, 150), (255, 166, 120)
    for y in range(W):
        t = y / W
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=col)
    c.d = ImageDraw.Draw(c.img, "RGBA")
    d = c.d

    # simple dawn sun + clouds, kept quiet behind the gag
    c.circle(185, 185, 118, (255, 224, 150), None)
    c.circle(185, 185, 92, (255, 205, 105), None)
    for ang in range(0, 360, 45):
        x0 = 185 + 140 * math.cos(math.radians(ang)); y0 = 185 + 140 * math.sin(math.radians(ang))
        x1 = 185 + 172 * math.cos(math.radians(ang)); y1 = 185 + 172 * math.sin(math.radians(ang))
        if x1 > 20 and y1 > 20:
            c.line([(x0, y0), (x1, y1)], (245, 170, 80), 13)
    for (x, y, rx) in [(760, 130, 120), (860, 105, 90), (660, 108, 80)]:
        c.ell(x, y, rx, 42, (255, 238, 210), None)

    # floor + big teal rug
    d.rectangle([0, sc(800), W, W], fill=(196, 120, 84))
    c.line([(0, 800), (1024, 800)], INK, 8)
    c.ell(512, 925, 520, 130, TEAL, INK, 9)
    c.ell(512, 925, 430, 98, (52, 150, 148), None)
    c.ell(512, 925, 330, 68, TEAL, None)

    # ================= CAT (huge, sprawled) =================
    # tail curling up on the left, striped
    tail_pts = [(215, 830), (120, 800), (78, 700), (95, 590), (150, 520)]
    c.line(tail_pts, ORANGE, 74)
    c.line(tail_pts, ORANGE, 74)
    for (x, y, a) in [(105, 745, 20), (88, 650, 0), (112, 560, -25)]:
        c.line([(x - 30, y + 14), (x + 30, y - 14)], ORANGE_D, 17)
    c.line([(122, 498), (182, 526)], ORANGE_D, 15)  # tail-tip stripe

    # body
    c.ell(500, 790, 400, 215, ORANGE, INK, 11)
    # haunch shading + stripes on back
    c.arc(330, 735, 150, 130, 150, 300, ORANGE_D, 20)
    for x, y in [(300, 640), (395, 612), (500, 600)]:
        c.line([(x, y), (x + 14, y + 62)], ORANGE_D, 20)
    # belly
    c.ell(520, 845, 270, 140, BELLY, None)
    c.arc(520, 845, 270, 140, 15, 165, INK, 8)

    # hind paw sticking out front-left with toe beans
    c.ell(250, 945, 120, 58, ORANGE, INK, 10)
    for dx in (-58, 0, 58):
        c.ell(250 + dx, 928, 24, 30, PINK, INK, 6)
    c.ell(250, 968, 42, 24, PINK, INK, 6)

    # pillow under the head (mint, squashed)
    def pillow(dd):
        dd.rounded_rectangle([sc(8), sc(30), sc(392), sc(190)], radius=sc(80),
                             fill=MINT, outline=INK, width=sc(10))
        dd.ellipse([sc(40), sc(55), sc(360), sc(120)], fill=(178, 230, 212))
    c.paste_rot(blob(400, 220, pillow), 795, 845, 6)

    # head (big, right)
    # ears first
    c.poly([(648, 640), (620, 478), (762, 548)], ORANGE, INK, 11)
    c.poly([(660, 612), (648, 522), (724, 562)], PINK, None)
    c.poly([(902, 560), (978, 430), (990, 612)], ORANGE, INK, 11)
    c.poly([(922, 556), (960, 486), (962, 584)], PINK, None)
    c.circle(800, 700, 205, ORANGE, INK, 11)
    # forehead stripes
    for x in (740, 800, 860):
        c.line([(x, 512), (x + (x - 800) // 6, 572)], ORANGE_D, 19)
    # cheek stripes
    for sgn in (-1, 1):
        for i in range(2):
            y = 712 + i * 44
            c.line([(800 + sgn * 196, y), (800 + sgn * 140, y + 12)], ORANGE_D, 16)
    # muzzle
    c.ell(800, 792, 128, 82, BELLY, None)
    # closed blissful eyes (happy downward arcs)
    c.arc(716, 688, 52, 40, 15, 165, INK, 13)
    c.arc(884, 688, 52, 40, 15, 165, INK, 13)
    # nose + contented mouth + tongue tip
    c.poly([(776, 758), (824, 758), (800, 788)], PINK, INK, 7)
    c.arc(766, 782, 36, 30, 10, 150, INK, 9)
    c.arc(834, 782, 36, 30, 30, 170, INK, 9)
    c.ell(800, 832, 26, 34, PINK, INK, 7)
    c.line([(800, 812), (800, 848)], (214, 96, 110), 6)
    # whiskers
    for sgn in (-1, 1):
        for dy, tilt in [(-16, -14), (8, 2), (32, 18)]:
            c.line([(800 + sgn * 92, 772 + dy), (800 + sgn * 228, 772 + dy + tilt)],
                   (255, 250, 240), 7)
    # blush
    c.ell(652, 762, 40, 24, (255, 150, 130, 160), None)
    c.ell(948, 762, 40, 24, (255, 150, 130, 160), None)

    # front paw draped lazily over the belly edge
    def paw(dd):
        dd.rounded_rectangle([sc(6), sc(6), sc(104), sc(250)], radius=sc(50),
                             fill=ORANGE, outline=INK, width=sc(10))
        for dx in (30, 55, 80):
            dd.ellipse([sc(dx - 11), sc(196), sc(dx + 11), sc(228)], fill=PINK, outline=INK, width=sc(5))
        dd.ellipse([sc(30), sc(160), sc(80), sc(196)], fill=PINK, outline=INK, width=sc(5))
    c.paste_rot(blob(110, 258, paw), 585, 880, -18)

    # sleep bubbles drifting from the nose (shapes, never letters)
    for (x, y, r) in [(905, 600, 20), (952, 528, 30), (1000 - 24, 438, 42)]:
        c.circle(x, y, r, (255, 255, 255, 150), (255, 255, 255), 6)
        c.circle(x - r // 3, y - r // 3, max(5, r // 4), (255, 255, 255, 220), None)

    # ================= CLOCK (frantic, on the belly) =================
    cx, cy, R = 415, 430, 168
    # trembling legs sunk into the belly
    for sgn in (-1, 1):
        c.line([(cx + sgn * 78, cy + 140), (cx + sgn * 108, cy + 218)], INK, 20)
        c.ell(cx + sgn * 118, cy + 228, 46, 20, RED_D, INK, 8)  # shoe
    # belly dent under the shoes
    c.arc(cx, cy + 205, 190, 55, 20, 160, ORANGE_D, 10)

    # arms: left arm raised clashing a cymbal, right arm blasting air horn
    c.line([(cx - 150, cy + 30), (cx - 238, cy - 88)], INK, 24)   # left arm
    c.circle(cx - 244, cy - 96, 26, CREAM, INK, 8)                # glove
    c.line([(cx + 150, cy + 46), (cx + 236, cy - 6)], INK, 24)    # right arm
    c.circle(cx + 242, cy - 10, 26, CREAM, INK, 8)

    # cymbal (gold disc) + clash starburst
    def cymbal(dd):
        dd.ellipse([sc(4), sc(38), sc(196), sc(112)], fill=GOLD, outline=INK, width=sc(9))
        dd.ellipse([sc(58), sc(52), sc(142), sc(98)], fill=(255, 214, 110))
        dd.ellipse([sc(86), sc(28), sc(114), sc(66)], fill=GOLD_D, outline=INK, width=sc(7))
    c.paste_rot(blob(200, 150, cymbal), cx - 292, cy - 112, 24)
    for ang in (200, 240, 285, 330):
        x0 = cx - 292 + 105 * math.cos(math.radians(ang))
        y0 = cy - 112 + 78 * math.sin(math.radians(ang))
        x1 = cx - 292 + 150 * math.cos(math.radians(ang))
        y1 = cy - 112 + 112 * math.sin(math.radians(ang))
        c.line([(x0, y0), (x1, y1)], GOLD_D, 11)

    # air horn aimed at the cat's ear: can + cone
    hx, hy = cx + 268, cy - 26
    c.rrect(hx - 26, hy + 6, hx + 30, hy + 96, 14, TEAL, INK, 8)       # can
    c.rrect(hx - 26, hy + 34, hx + 30, hy + 58, 6, GOLD, None)         # stripe
    c.poly([(hx + 6, hy + 14), (hx + 118, hy - 52), (hx + 118, hy + 34), (hx + 6, hy + 2)],
           RED, INK, 9)                                                # cone
    c.ell(hx + 118, hy - 9, 17, 44, RED_D, INK, 8)                     # cone mouth
    # sound waves blasting toward the (pillow-covered) ear
    for i, rr in enumerate((46, 84, 122)):
        c.arc(hx + 128, hy - 9, rr, rr * 0.92, -52, 52, (214, 84, 92), 13 - i * 2)

    # bells: left one ringing hard, right one drooping, exhausted
    for sgn, droop in [(-1, 0), (1, 26)]:
        bx, by = cx + sgn * 128, cy - 168 + droop
        c.line([(cx + sgn * 96, cy - 128), (bx, by + 26)], INK, 16)
        def bell(dd, sgn=sgn):
            dd.pieslice([sc(4), sc(4), sc(156), sc(156)], 180, 360,
                        fill=GOLD, outline=INK, width=sc(10))
            dd.rectangle([sc(4), sc(74), sc(156), sc(86)], fill=GOLD)
            dd.line([sc(4), sc(86), sc(156), sc(86)], fill=INK, width=sc(9))
            dd.ellipse([sc(34), sc(26), sc(84), sc(58)], fill=(255, 224, 140))
        c.paste_rot(blob(160, 100, bell), bx, by, sgn * (18 + droop // 2))
    # hammer between bells, mid-swing
    c.line([(cx, cy - 158), (cx + 44, cy - 222)], INK, 14)
    c.circle(cx + 50, cy - 228, 22, RED, INK, 8)
    # ringing motion arcs
    for sgn in (-1, 1):
        for rr in (58, 92):
            a0, a1 = (150, 245) if sgn < 0 else (-65, 30)
            c.arc(cx + sgn * 150, cy - 190, rr, rr, a0, a1, INK, 10)

    # clock body
    c.circle(cx, cy, R, RED, INK, 12)
    c.circle(cx, cy, R - 30, CREAM, INK, 8)
    # dot markers instead of numerals
    for i in range(12):
        a = math.radians(i * 30)
        rr = R - 52
        c.circle(cx + rr * math.sin(a), cy - rr * math.cos(a),
                 11 if i % 3 == 0 else 7, INK, None)
    # clock hands doubling as a panicked moustache, both pointing up
    c.line([(cx, cy + 34), (cx - 40, cy - 12)], INK, 15)
    c.line([(cx, cy + 34), (cx + 52, cy + 2)], INK, 15)
    c.circle(cx, cy + 34, 13, RED_D, INK, 6)
    # squeezed-shut shouting eyes
    c.line([(cx - 88, cy - 78), (cx - 34, cy - 52)], INK, 14)
    c.line([(cx - 88, cy - 26), (cx - 34, cy - 52)], INK, 14)
    c.line([(cx + 88, cy - 78), (cx + 34, cy - 52)], INK, 14)
    c.line([(cx + 88, cy - 26), (cx + 34, cy - 52)], INK, 14)
    # wide-open shouting mouth
    c.ell(cx, cy + 92, 44, 56, (120, 30, 40), INK, 9)
    c.ell(cx, cy + 122, 30, 24, PINK, None)
    c.rrect(cx - 34, cy + 44, cx + 34, cy + 66, 8, (255, 255, 255), INK, 6)
    # sweat drops flying off
    for (x, y, s) in [(cx - 196, cy - 60, 20), (cx + 200, cy - 118, 24),
                      (cx - 168, cy + 66, 16), (cx + 186, cy + 96, 17)]:
        c.poly([(x, y - s * 1.5), (x - s * 0.75, y + s * 0.5), (x + s * 0.75, y + s * 0.5)],
               BLUE, INK, 6)
        c.circle(x, y + s * 0.45, s * 0.72, BLUE, None)
    # bandage on the rim: it has been at this a while
    def band(dd):
        dd.rounded_rectangle([sc(2), sc(16), sc(118), sc(54)], radius=sc(18),
                             fill=(245, 205, 160), outline=INK, width=sc(7))
        dd.rounded_rectangle([sc(44), sc(22), sc(76), sc(48)], radius=sc(8),
                             fill=(255, 236, 205), outline=INK, width=sc(5))
    c.paste_rot(blob(120, 70, band), cx - 148, cy + 72, 52)

    # ---- props that already failed, scattered on the rug ----
    # tipped-over empty coffee mug
    def mug(dd):
        dd.rounded_rectangle([sc(10), sc(10), sc(110), sc(96)], radius=sc(16),
                             fill=(120, 170, 220), outline=INK, width=sc(9))
        dd.arc([sc(96), sc(26), sc(150), sc(80)], -80, 80, fill=INK, width=sc(10))
        dd.ellipse([sc(22), sc(20), sc(98), sc(44)], fill=(90, 58, 40))
    c.paste_rot(blob(160, 110, mug), 118, 938, 96)
    c.ell(196, 986, 52, 13, (120, 78, 50, 170), None)  # spilled coffee
    # a feather that tickled nothing
    def feather(dd):
        dd.ellipse([sc(30), sc(4), sc(86), sc(150)], fill=(255, 255, 255), outline=INK, width=sc(7))
        dd.line([sc(58), sc(10), sc(58), sc(168)], fill=INK, width=sc(6))
        for i in range(5):
            y = 34 + i * 24
            dd.line([sc(58), sc(y), sc(36), sc(y + 16)], fill=(190, 200, 215), width=sc(5))
            dd.line([sc(58), sc(y), sc(80), sc(y + 16)], fill=(190, 200, 215), width=sc(5))
    c.paste_rot(blob(116, 176, feather), 918, 950, 58)

    img = c.img.resize((OUT, OUT), Image.LANCZOS)
    img.save("asset.png", optimize=True)
    print("asset.png", img.size)


if __name__ == "__main__":
    main()
