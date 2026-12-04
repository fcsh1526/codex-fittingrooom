"""Draw the revised four-exposure booth story, with the surprise printed last."""

import sys

from PIL import Image, ImageDraw

sys.dont_write_bytecode = True
import render as base


EXPOSURES = (1.23, 4.47, 7.30, 11.33)


def camera_trim(art, indicator):
    d = ImageDraw.Draw(art)
    d.polygon([(0, 0), (450, 0), (450, 77), (419, 92), (31, 92), (0, 77)],
              fill=base.BOOTHS)
    d.rounded_rectangle((171, 15, 279, 79), 14, fill="#644b63", outline="#ae8c96", width=2)
    d.ellipse((197, 20, 253, 73), fill="#231d2d", outline="#b59099", width=2)
    d.ellipse((211, 33, 240, 60), fill="#725c80", outline="#30233a", width=4)
    d.ellipse((215, 35, 225, 44), fill="#d7bb9c")
    d.rounded_rectangle((299, 37, 325, 48), 3, fill=indicator)
    d.polygon([(0, 730), (29, 745), (416, 745), (450, 729),
               (450, 800), (0, 800)], fill=base.BOOTHS)
    return art


def pose(t, trim=True):
    frame = Image.new("RGB", (base.W, base.H), "#a75e68")
    d = ImageDraw.Draw(frame)
    for i, x in enumerate(range(-45, 450, 44)):
        d.polygon([(x, 0), (x+13, 0), (x+45, 800), (x+24, 800)],
                  fill=base.CURTAIN if i % 2 else "#995562")
    open_movement = base.smooth(t, 2.62, 3.40)
    release = base.pulse(t, 2.28, 2.72, 3.27, 3.88)
    confident = base.pulse(t, 0, .31, 1.89, 2.49)
    grin = base.pulse(t, 5.12, 6.28, 8.0, 8.65)
    curiosity = base.smooth(t, 8.25, 10.92)
    startle = base.smooth(t, 11.18, 11.32)

    # Her lean shifts head position and makes the lens exaggerate scale.
    head_x = 224 + 13*curiosity
    head_y = 204 + 13*curiosity - 5*grin
    figure = base.Figure(frame, head_x, head_y, 1.53)
    figure.draw_pose(
        collar=1-open_movement, grip=release,
        smile=max(confident, grin), look=.7*curiosity - .45*startle,
        surprise=.23*curiosity + .77*startle,
    )
    high_collar = 1-open_movement
    if high_collar > .8:
        edge = 53-7*high_collar
        figure.polygon([(-35, edge), (-15, edge+4), (0, edge+5),
                        (15, edge+4), (35, edge), (31, 63), (-31, 63)], base.BLUE, None)
        figure.line([(-35, edge), (-15, edge+4), (0, edge+5),
                     (15, edge+4), (35, edge)], base.INK)
        figure.line([(0, edge+5), (0, 66)], "#aebabf", 1.5)
        if confident > .55:
            figure.ellipse((7, 28, 15, 37), base.SKIN)
            figure.line([(6, 33), (11, 30), (16, 33)], base.INK)
    widen = base.smooth(t, 1.91, 2.70)
    if t >= 8.25:
        scale = base.mix(1.22, 5.05, curiosity)
        cx = base.mix(225, head_x+8, curiosity)
        cy = base.mix(389, head_y+54, curiosity)
        art = base.zoom(frame, scale, cx, cy)
        art = art.rotate(-19*curiosity + 5*startle,
                         resample=Image.Resampling.BICUBIC, fillcolor=base.CURTAIN)
    else:
        art = base.zoom(frame, base.mix(5.15, 1.22, widen),
                        base.mix(224, 225, widen), base.mix(300, 389, widen))
    if trim and t >= 2.17:
        indicator = "#f4bf8c" if t < 8.05 or t >= 11.2 else "#654753"
        return camera_trim(art, indicator)
    return art


def thumbnail(exposure):
    framing = pose(exposure, trim=False)
    if exposure in (EXPOSURES[0], EXPOSURES[-1]):
        framing = framing.crop((12, 115, 438, 657))
    else:
        framing = framing.crop((42, 142, 408, 640))
    return framing.resize((131, 135), Image.Resampling.LANCZOS)


def make_strip():
    strip = Image.new("RGB", (157, 612), "#fff2d7")
    # The first exposure is at the leading edge. The fourth stays hidden longest.
    for index, t in enumerate(reversed(EXPOSURES)):
        strip.paste(thumbnail(t), (13, 13+index*148))
    return strip


def print_slot(t):
    frame = Image.new("RGB", (base.W, base.H), base.BOOTHS)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((26, 28, 424, 777), 34, fill="#af7775", outline="#ad8b85", width=5)
    d.rounded_rectangle((43, 46, 407, 759), 30, fill="#6f4659", outline="#d3a497", width=3)
    d.rounded_rectangle((109, 75, 341, 135), 9, fill="#2f2337", outline="#dabb9e", width=3)
    progress = base.smooth(t, 12.32, 15.25)
    reveal = round(progress * 612)
    if reveal:
        visible = STRIP.crop((0, 612-reveal, 157, 612))
        frame.paste(visible, (147, 112))
    d.line((123, 109, 327, 109), fill="#170f1c", width=5)
    return frame


def scene(t):
    if t >= 12.11:
        return print_slot(t)
    for at in EXPOSURES:
        if t == at or at < t < at+.085:
            still = pose(at)
            return Image.blend(still, Image.new("RGB", still.size, "#fff6ec"), .89)
        if at+.085 <= t < at+.56:
            still = pose(at)
            return Image.blend(still, Image.new("RGB", still.size, "#f9e8d6"), .1)
    return pose(t)


if __name__ == "__main__":
    STRIP = make_strip()
    base.SECONDS = 17
    base.render("03", scene, (1.48, 4.76, 7.57, 10.63, 11.61, 16.34))
