"""Render a photo-booth pickup from four square stills in exposure order."""

from functools import lru_cache
from math import exp, pi, sin

import numpy as np
from PIL import Image, ImageDraw, ImageFilter


SIZE = (720, 1280)
EXIT_Y = 209
PHOTO_SIZE = 230
MARGIN = 12
GUTTER = 16
PAPER_W = PHOTO_SIZE + 2 * MARGIN
PAPER_H = 2 * MARGIN + 4 * PHOTO_SIZE + 3 * GUTTER
FEED_START = .21
FEED_END = 3.14
RESAMPLING = Image.Resampling


def _smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _material(rgb):
    return Image.fromarray(np.uint8(np.clip(rgb, 0, 255)), "RGB")


@lru_cache(maxsize=1)
def _cabinet():
    w, h = SIZE
    rng = np.random.default_rng(47)
    y, x = np.ogrid[:h, :w]
    light = np.exp(-((x - 212) / 360) ** 2 - ((y - 148) / 640) ** 2)
    grain = rng.normal(0, .75, (h, w))
    # Broad glazed reflections and a soft shadow below the collection recess.
    glaze = 5 * np.exp(-((x - .11 * y - 104) / 26) ** 2 - ((y - 180) / 420) ** 2)
    recess = 10 * np.exp(-((y - 238) / 40) ** 2)
    rgb = (np.array([30, 11, 19])
           + light[..., None] * np.array([73, 27, 32])
           + (grain + glaze - recess)[..., None])
    canvas = _material(rgb)
    draw = ImageDraw.Draw(canvas)
    draw.line([(23, 0), (23, h)], (42, 16, 24), width=3)
    draw.line([(26, 0), (26, h)], (105, 46, 51), width=1)
    draw.line([(697, 0), (697, h)], (45, 19, 25), width=2)
    draw.line([(699, 0), (699, h)], (20, 8, 15), width=3)

    housing = (76, 119, 644, 249)
    shadow = Image.new("L", SIZE)
    ImageDraw.Draw(shadow).rounded_rectangle(
        (69, 124, 654, 259), radius=29, fill=200
    )
    canvas.paste((18, 7, 13), (0, 0, w, h), shadow.filter(ImageFilter.GaussianBlur(14)))

    # Brushed metal with hard bands where the upper and lower bevels turn.
    metal_h, metal_w = 131, 569
    metal_y, metal_x = np.ogrid[:metal_h, :metal_w]
    bands = np.interp(
        metal_y[:, 0], [0, 2, 7, 17, 26, 91, 102, 107, 112, 130],
        [74, 191, 107, 66, 132, 106, 153, 196, 97, 42],
    )[:, None]
    streaks = rng.normal(0, 2.1, (metal_h, 1))
    key = 15 * np.exp(-((metal_x - 150) / 145) ** 2)
    silver = bands + streaks + key + rng.normal(0, .65, (metal_h, metal_w))
    metal = _material(silver[..., None] + np.array([8, 3, 1]))
    mask = Image.new("L", (metal_w, metal_h))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, 568, 130), radius=24, fill=255)
    canvas.paste(metal, housing[:2], mask)
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((91, 143, 629, 233), radius=15,
                           fill=(38, 26, 28), outline=(66, 50, 53), width=2)
    for y in range(148, 228):
        value = int(np.interp(y, [148, 178, 193, 216, 227], [55, 28, 8, 13, 43]))
        draw.line((103, y, 617, y), fill=(value + 4, value, value))
    draw.rounded_rectangle((169, 178, 551, 215), radius=11, fill=(14, 10, 12))
    draw.line((179, 214, 541, 214), fill=(76, 60, 60), width=2)
    for x in (118, 602):
        draw.ellipse((x - 5, 150, x + 5, 160), fill=(57, 45, 47),
                     outline=(91, 75, 75))
        draw.line((x - 2, 156, x + 3, 153), fill=(34, 25, 28))
    return canvas


@lru_cache(maxsize=1)
def _paper_stock():
    rng = np.random.default_rng(193)
    y, x = np.ogrid[:PAPER_H, :PAPER_W]
    grain = rng.normal(0, 1.0, (PAPER_H, PAPER_W))
    edge = -8 * np.exp(-np.minimum(x, PAPER_W - 1 - x) / 1.8)
    fiber = rng.normal(0, .55, (PAPER_H, 1))
    light = 4 * np.sin(pi * (x / PAPER_W + .05)) - y / PAPER_H * 3
    tone = grain + fiber + edge + light
    return _material(np.array([234, 226, 213]) + tone[..., None])


def _print(photos, hidden):
    paper = _paper_stock().copy()
    draw = ImageDraw.Draw(paper)
    for index, photo in enumerate(reversed(photos)):
        y = MARGIN + index * (PHOTO_SIZE + GUTTER)
        if hidden >= y + PHOTO_SIZE:
            continue
        draw.rectangle((MARGIN - 1, y - 1, MARGIN + PHOTO_SIZE, y + PHOTO_SIZE),
                       fill=(130, 118, 111))
        paper.paste(photo.resize((PHOTO_SIZE, PHOTO_SIZE), RESAMPLING.LANCZOS),
                    (MARGIN, y))
    return paper


def _shape(paper, t, shadow=False):
    """Bend the free end, with the paper anchored at the slot."""
    width = PAPER_W + 40
    height = paper.height
    padded = Image.new("RGBA", (width, height))
    padded.paste(paper, (20, 0))
    strips = []
    settling = exp(-7 * max(0.0, t - FEED_END))

    def offset(y):
        bend = (y / PAPER_H) ** 1.5
        sway = 5 * sin(5.8 * (t - FEED_START) - 3.7 * y / PAPER_H) * settling
        return bend * (4 + sway) + (3 + 9 * bend if shadow else 0)

    for top in range(0, height, 12):
        bottom = min(top + 12, height)
        x0, x1 = -offset(top), -offset(bottom)
        strips.append(((0, top, width, bottom),
                       (x0, top, x1, bottom, width + x1, bottom, width + x0, top)))
    return padded.transform(padded.size, Image.Transform.MESH, strips, RESAMPLING.BILINEAR)


def frame(t, photos):
    """Return one 720×1280 RGB frame at local time t; photos are four RGB squares."""
    if len(photos) != 4:
        raise ValueError("four photos are required in exposure order")
    canvas = _cabinet().copy()
    progress = min(1.0, max(0.0, (t - FEED_START) / (FEED_END - FEED_START)))
    # Short acceleration and deceleration, then a nearly even printer feed.
    travel = .86 * progress + .14 * _smooth(progress)
    travel -= .008 * sin(8 * pi * progress) * sin(pi * progress)
    height = round(travel * PAPER_H)
    if height:
        hidden = PAPER_H - height
        paper = _print(photos, hidden).crop((0, hidden, PAPER_W, PAPER_H))
        # The slot lip shades the first few exposed rows; the print itself stays bright.
        rgb = np.asarray(paper, dtype=np.float32)
        shade = 1 - .52 * np.exp(-np.arange(height)[:, None, None] / 10)
        paper = _material(rgb * shade)
        left = (SIZE[0] - PAPER_W) // 2 - 20
        shadow = Image.new("L", SIZE)
        shadow.paste(_shape(paper, t, shadow=True).getchannel("A"), (left, EXIT_Y + 3))
        shadow = shadow.filter(ImageFilter.GaussianBlur(12)).point(lambda a: a * .59)
        canvas.paste((16, 7, 11), (0, 0, *SIZE), shadow)
        shaped = _shape(paper, t)
        canvas.paste(shaped, (left, EXIT_Y), shaped.getchannel("A"))
        ImageDraw.Draw(canvas).line(
            (left + 20, EXIT_Y - 1, left + 20 + PAPER_W - 1, EXIT_Y - 1),
            fill=(52, 42, 43),
        )

    # Let the last exposure register before moving the camera. Keep the lower edge.
    push = _smooth((t - 3.35) / 1.35)
    if push:
        inset_x, inset_y = round(17 * push), round(57 * push)
        canvas = canvas.crop((inset_x, 0, SIZE[0] - inset_x, SIZE[1] - inset_y))
        canvas = canvas.resize(SIZE, RESAMPLING.BICUBIC)
    return canvas
