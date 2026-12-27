# -*- coding: utf-8 -*-
# Copyright (c) 2026 Uğur ERGÜN
# SPDX-License-Identifier: GPL-3.0-or-later
"""Ugur AI simgesi: koyu zemin, neon camgöbeği->macenta "U" harfi ve kıvılcım.
Yalnızca Pillow ile üretilir; harici görsel kullanılmaz.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
S = 1024


def gradient(size, c1, c2):
    h = Image.linear_gradient("L").resize((size, size))
    v = h.rotate(90)
    g = ImageChops.add(h.point(lambda x: x // 2), v.point(lambda x: x // 2))
    return Image.composite(Image.new("RGB", (size, size), c2),
                           Image.new("RGB", (size, size), c1), g)


def rounded_mask(size, radius):
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size - 1, size - 1), radius, fill=255)
    return m


def build():
    cyan, magenta = (0, 240, 255), (255, 40, 220)
    bg = Image.new("RGB", (S, S), (9, 8, 22))
    halo = Image.new("RGB", (S, S), (0, 0, 0))
    ImageDraw.Draw(halo).ellipse((120, 160, 904, 944), fill=(40, 10, 80))
    bg = ImageChops.add(bg, halo.filter(ImageFilter.GaussianBlur(160)))

    # kalın "U"
    mask = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(mask)
    w = 120
    x0, x1, top, bot = 270, 754, 240, 780
    r = (x1 - x0) // 2
    md.line((x0 + w // 2, top, x0 + w // 2, bot - r), fill=255, width=w)
    md.line((x1 - w // 2, top, x1 - w // 2, bot - r), fill=255, width=w)
    md.arc((x0, bot - 2 * r, x1, bot), 0, 180, fill=255, width=w)
    md.ellipse((x0, top - w // 2, x0 + w, top + w // 2), fill=255)
    # sağ üst ucu kıvılcım için kesilir
    cut = Image.new("L", (S, S), 0)
    ImageDraw.Draw(cut).rectangle((x1 - w - 4, top - 90, x1 + 40, top + 150), fill=255)
    mask = ImageChops.subtract(mask, cut)

    neon = gradient(S, cyan, magenta)
    letter = Image.new("RGB", (S, S), (0, 0, 0))
    letter.paste(neon, (0, 0), mask)
    img = ImageChops.add(bg, letter.filter(ImageFilter.GaussianBlur(60)))
    img = ImageChops.add(img, letter.filter(ImageFilter.GaussianBlur(26)))
    img.paste(neon, (0, 0), mask)
    core = mask.filter(ImageFilter.MinFilter(61))
    img.paste(Image.new("RGB", (S, S), (235, 255, 255)), (0, 0),
              core.point(lambda v: int(v * 0.7)))

    # kıvılcım
    sp = Image.new("L", (S, S), 0)
    cx, cy, R, rr = x1 - w // 2, top + 20, 150, 26
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rad = R if i % 2 == 0 else rr
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    ImageDraw.Draw(sp).polygon(pts, fill=255)
    sg = Image.new("RGB", (S, S), (0, 0, 0))
    sg.paste(Image.new("RGB", (S, S), magenta), (0, 0), sp)
    img = ImageChops.add(img, sg.filter(ImageFilter.GaussianBlur(30)))
    img.paste(Image.new("RGB", (S, S), (255, 255, 255)), (0, 0), sp)

    # neon çerçeve
    ring = Image.new("L", (S, S), 0)
    ImageDraw.Draw(ring).rounded_rectangle((26, 26, S - 27, S - 27), 210, outline=255, width=14)
    rg = gradient(S, magenta, cyan)
    rc = Image.new("RGB", (S, S), (0, 0, 0))
    rc.paste(rg, (0, 0), ring)
    img = ImageChops.add(img, rc.filter(ImageFilter.GaussianBlur(14)))
    img.paste(rg, (0, 0), ring)

    out = img.convert("RGBA")
    out.putalpha(rounded_mask(S, 230))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    big = build()
    big.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "ugur_ai.png"))
    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    big.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, "ugur_ai.ico"), sizes=sizes)
    print("simge yazıldı:", OUT)


if __name__ == "__main__":
    main()
