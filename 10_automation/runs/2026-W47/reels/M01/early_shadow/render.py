"""Draw two silent, hand-animated portrait previs cuts with Pillow and FFmpeg."""

from math import pi, sin
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent
FFMPEG = HERE.parents[5] / "openmontage/.local/bin/ffmpeg.exe"
W, H, FPS, SECONDS = 450, 800, 24, 16
PAPER = "#eedbc2"
INK = "#272a39"
NAVY = "#283c5d"
BLUE = "#415778"
CREAM = "#fff0d3"
SKIN = "#edb58f"
HAIR = "#352b34"
SHADOW = "#61566b"


def smooth(t, a, b):
    u = min(1, max(0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def pulse(t, start, up, down, end):
    return smooth(t, start, up) - smooth(t, down, end)


def mix(a, b, u):
    return a + (b - a) * u


class Figure:
    def __init__(self, frame, x, y, k=1, shadow=False):
        self.draw = ImageDraw.Draw(frame)
        self.x, self.y, self.k = x, y, k
        self.shadow = shadow

    def point(self, x, y):
        return round(self.x + x * self.k), round(self.y + y * self.k)

    def polygon(self, points, fill, border=INK):
        coords = [self.point(*p) for p in points]
        self.draw.polygon(coords, fill=SHADOW if self.shadow else fill)
        if not self.shadow and border:
            self.draw.line(coords + coords[:1], border, width=max(1, round(2.3 * self.k)), joint="curve")

    def line(self, points, fill=INK, width=2):
        self.draw.line(
            [self.point(*p) for p in points], SHADOW if self.shadow else fill,
            width=max(1, round(width * self.k)), joint="curve",
        )

    def ellipse(self, box, fill, border=None):
        self.draw.ellipse(
            (*self.point(*box[:2]), *self.point(*box[2:])),
            fill=SHADOW if self.shadow else fill,
            outline=None if self.shadow else border, width=max(1, round(2 * self.k)),
        )

    def stroke(self, points, fill, width):
        if not self.shadow:
            self.line(points, INK, width + 4)
        self.line(points, fill, width)
        for x, y in points:
            r = width / 2
            self.ellipse((x-r, y-r, x+r, y+r), fill, INK)

    def hand(self, x, y, grip, lift, tilt):
        if grip:
            self.ellipse((x-8, y-8, x+8, y+7), SKIN, INK)
            if not self.shadow:
                self.line([(x-4, y+1), (x+2, y-3)], "#a66f65", 1)
            return
        direction = mix(1, -1, lift)
        self.ellipse((x-7, y-7, x+7, y+8), SKIN, INK)
        for finger, height in [(-5, 10), (-2, 15), (2, 17), (5, 13)]:
            self.stroke([(x+finger, y+2*direction),
                         (x+finger+tilt*5, y+height*direction)], SKIN, 3.1)
        self.stroke([(x+2, y+1), (x+9, y+4*direction)], SKIN, 3.6)

    def draw_pose(self, collar=0, both=0, grip=0, wave=0, tilt=0, look=0,
                  bow=0, smile=0, surprise=0, wink=0):
        # Feet remain anchored across all variations of the pose.
        self.polygon([(-38, 236), (-4, 237), (-3, 302), (-11, 445),
                      (-45, 445), (-43, 321)], "#464651")
        self.polygon([(-7, 236), (39, 236), (43, 317), (46, 445),
                      (12, 445), (4, 314), (-8, 282)], "#50505c")
        self.polygon([(-44, 439), (-12, 439), (-10, 461), (-64, 461),
                      (-65, 455), (-56, 448)], "#25262d")
        self.polygon([(12, 440), (44, 440), (58, 449), (61, 460),
                      (10, 460)], "#25262d")
        if not self.shadow:
            self.line([(-24, 270), (-23, 323), (-28, 435)], "#666571")
            self.line([(24, 272), (24, 322), (32, 435)], "#696874")
            self.line([(-63, 458), (-13, 458)], "#9a8583")
            self.line([(13, 457), (58, 457)], "#9a8583")
        head_x, head_y = 8*look, 9*bow
        self.ellipse((head_x-36, head_y-14, head_x+36, head_y+89), HAIR, INK)
        self.polygon([(-17, 63), (17, 63), (20, 105), (-21, 105)], SKIN)
        self.polygon([(-49, 102), (-21, 88), (21, 88), (50, 102),
                      (45, 243), (-44, 243)], NAVY)
        self.polygon([(-19, 91), (18, 91), (17, 187), (-14, 187)], CREAM)
        self.polygon([(-18, 165), (13, 165), (17, 242), (-16, 242)], CREAM)
        for side in (-1, 1):
            # Shoulder, elbow and hand track together along the same gesture.
            raised = max(both, wave if side == 1 else 0)
            elbow_x = side * mix(58, 67, max(raised, grip))
            elbow_y = mix(mix(177, 145, raised), 162, grip)
            wx = side * mix(53, 77, raised)
            wy = mix(226, 102, raised)
            wx = mix(wx, side*(25-2*collar), grip)
            wy = mix(wy, 110-25*collar, grip)
            if side == 1:
                wx += tilt*10*wave
                wy += (1-abs(tilt))*4*wave
            shoulder = (side*44, 112)
            elbow = (elbow_x, elbow_y)
            wrist = (wx, wy)
            self.stroke([shoulder, elbow, wrist], NAVY, 24)
            if not self.shadow:
                self.line([(elbow_x*.97, elbow_y), (wx*.97, wy)], BLUE, 2)
            self.hand(wx, wy, grip > .8, raised, tilt if side == 1 else 0)
        if not self.shadow:
            self.line([(-33, 191), (-25, 187)], "#7f92ab")
            self.line([(25, 187), (33, 191)], "#7f92ab")
            self.line([(-39, 233), (-17, 233)], BLUE)
            self.line([(18, 233), (40, 233)], BLUE)

        self.ellipse((head_x-29, head_y+2, head_x+28, head_y+75), SKIN, INK)
        self.ellipse((head_x-33, head_y+30, head_x-23, head_y+44), SKIN, INK)
        self.ellipse((head_x+23, head_y+30, head_x+33, head_y+44), SKIN, INK)
        self.polygon([(head_x-31, head_y+29), (head_x-34, head_y+5),
                      (head_x-26, head_y-10), (head_x-12, head_y-17),
                      (head_x+13, head_y-17), (head_x+27, head_y-7),
                      (head_x+32, head_y+8), (head_x+30, head_y+29),
                      (head_x+16, head_y+15), (head_x+8, head_y+3),
                      (head_x-9, head_y+17)], HAIR)
        if not self.shadow:
            self.line([(head_x-27, head_y+44), (head_x-27, head_y+50)], "#fff0d3", 2.5)
            self.line([(head_x+27, head_y+44), (head_x+27, head_y+50)], "#fff0d3", 2.5)
            self.line([(head_x-17, head_y+1), (head_x-8, head_y-8),
                       (head_x+6, head_y-11)], "#685161", 1.1)
            for side in (-1, 1):
                ex = head_x + side * 11 + 3 * look
                ey = head_y + 32 + 2 * bow
                self.line([(ex-5, ey-6-4*surprise), (ex, ey-8-4*surprise),
                           (ex+5, ey-7-4*surprise)], HAIR, 1.7)
                if (smile > .55 and side == -1) or (wink and side == 1) or bow > .6:
                    self.line([(ex-5, ey+1), (ex, ey-2), (ex+5, ey+1)], INK, 2)
                else:
                    self.ellipse((ex-2+2*look, ey-2-surprise, ex+2+2*look,
                                  ey+3+surprise), INK)
            mx = head_x + 5 * look
            self.line([(mx, head_y+37), (mx+2, head_y+45), (mx-2, head_y+46)], "#ad716a", 1.2)
            if wink:
                self.ellipse((mx-7, head_y+55, mx+12, head_y+64), "#713f51")
                self.ellipse((mx+2, head_y+60, mx+11, head_y+71), "#db817c")
            elif smile > .25:
                self.polygon([(mx-10, head_y+54), (mx, head_y+57),
                              (mx+10, head_y+54), (mx+6, head_y+62),
                              (mx, head_y+65), (mx-6, head_y+63)], "#793f50", None)
                self.line([(mx-7, head_y+56), (mx+6, head_y+57)], CREAM, 2.5)
            elif surprise > .4:
                self.ellipse((mx-4, head_y+52, mx+4, head_y+61), "#9b525a")
            else:
                self.line([(mx-6, head_y+55), (mx, head_y+55), (mx+6, head_y+54)], "#985b64", 1.7)
        # In the raised state the funnel reaches up to her mouth.
        top = 95 - collar * 42
        self.polygon([(-41+6*collar, top), (-15, top+6), (0, top+7),
                      (15, top+6), (41-6*collar, top), (32, 113),
                      (0, 119 if collar > .35 else 108), (-32, 113)], BLUE)
        if collar < .98:
            gap = 12*(1-collar)
            self.polygon([(-gap, top+5), (gap, top+5), (gap*.7, 113),
                          (-gap*.7, 113)], CREAM, None)
        if not self.shadow:
            self.line([(0, top+8), (0, 113)], "#aebabf", 1.5)
            self.line([(0, top+9), (2, top+15)], "#dad3c9", 2.2)
        if grip > .7:
            for side in (-1, 1):
                self.hand(side*(25-2*collar), 110-25*collar, True, 0, 0)


def zoom(frame, scale, cx, cy):
    return frame.transform((W, H), Image.Transform.AFFINE,
                           (1/scale, 0, cx-W/(2*scale), 0, 1/scale, cy-H/(2*scale)),
                           Image.Resampling.BICUBIC, fillcolor=PAPER)


def shadow_scene(t):
    frame = Image.new("RGB", (W, H), "#e9d6b8")
    d = ImageDraw.Draw(frame)
    d.polygon([(0, 410), (205, 0), (450, 0), (450, 679), (0, 679)], "#f6e7cb")
    d.polygon([(0, 679), (450, 679), (450, 800), (0, 800)], "#c9ae89")
    d.line((0, 678, 450, 678), fill="#a28c83", width=3)
    d.line((0, 717, 450, 717), fill="#b29779", width=2)
    d.ellipse((60, 673, 237, 689), fill="#a8907e")
    both = pulse(t, .15, 1.05, 2.8, 3.45)
    ghost_grip = pulse(t, 3.92, 4.65, 5.37, 5.97)
    ghost_collar = smooth(t, 4.58, 5.28)
    person_grip = pulse(t, 7.0, 7.65, 8.82, 9.35)
    person_collar = smooth(t, 7.95, 8.7)
    real_wave = pulse(t, 11.10, 11.5, 12.25, 12.68)
    shadow_wave = pulse(t, 11.84, 12.24, 12.99, 13.42)
    face = pulse(t, 5.15, 5.70, 7.06, 7.61) + .85 * smooth(t, 12, 12.45)
    Figure(frame, 319, 185, 1.02, shadow=True).draw_pose(
        collar=ghost_collar, both=both, grip=ghost_grip, wave=shadow_wave,
        tilt=sin((t-11.84)*4*pi),
    )
    Figure(frame, 137, 204, 1.025).draw_pose(
        collar=person_collar, both=both, grip=person_grip, wave=real_wave,
        tilt=sin((t-11.1)*4*pi), look=face, bow=pulse(t, 6.68, 7.46, 7.95, 8.72),
        surprise=pulse(t, 5.15, 5.75, 6.6, 7.15), smile=smooth(t, 12.94, 13.24),
    )
    # A continuous pullback establishes where the two matching hands come from.
    reveal = smooth(t, 1.08, 2.62)
    ending = smooth(t, 13.66, 14.72)
    return zoom(frame, mix(2.65, 1, reveal) + .25*ending,
                mix(192, 225, reveal)-12*ending, mix(329, 400, reveal)-34*ending)


BOOTHS = "#30253a"
CURTAIN = "#8d505b"
PHOTO_TIMES = (3.2, 6.9, 10.75)


def portrait(t, camera=True):
    frame = Image.new("RGB", (W, H), "#a75e68")
    d = ImageDraw.Draw(frame)
    for i, x in enumerate(range(-45, 450, 44)):
        d.polygon([(x, 0), (x+13, 0), (x+45, 800), (x+24, 800)],
                  fill=CURTAIN if i % 2 else "#995562")
    d.ellipse((46, 543, 366, 582), fill="#b07880")
    p = pulse(t, 5.1, 5.88, 8.20, 9.04)
    amused = pulse(t, 4.15, 4.59, 4.93, 5.54)
    Figure(frame, 213, 214-7*amused, 1.6).draw_pose(
        collar=pulse(t, 5.6, 6.27, 8.65, 9.20), grip=p,
        smile=pulse(t, 4.04, 4.76, 7.43, 7.93) + smooth(t, 8.92, 9.74),
        look=pulse(t, 0, .6, 1.06, 2.20)*.82,
        bow=pulse(t, 5.0, 5.52, 5.72, 6.22)*.45,
        wink=0 < t-10.55 < .56,
    )
    stage = smooth(t, .55, 2.0)
    if camera:
        art = zoom(frame, 1+.37*stage, 225, 357)
        d = ImageDraw.Draw(art)
        d.polygon([(0, 0), (450, 0), (450, 76), (419, 92), (31, 92), (0, 76)],
                  fill=BOOTHS)
        d.rounded_rectangle((173, 16, 277, 78), radius=15, fill="#5b455c", outline="#b48c91", width=2)
        d.ellipse((196, 19, 252, 73), fill="#1f1d2b", outline="#b48c91", width=2)
        d.ellipse((212, 34, 237, 59), fill="#735f7a", outline="#30243d", width=3)
        d.ellipse((215, 36, 223, 43), fill="#d8c9ad")
        d.rounded_rectangle((298, 36, 325, 48), 3, fill="#ecbd8e")
        d.polygon([(0, 712), (31, 747), (405, 747), (450, 710), (450, 800), (0, 800)],
                  fill=BOOTHS)
        return art
    return zoom(frame, 1.75, 213, 295)


def print_slot(t):
    frame = Image.new("RGB", (W, H), BOOTHS)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((26, 48, 424, 759), 34, fill="#af7775", outline="#ad8b85", width=5)
    d.rounded_rectangle((43, 65, 407, 738), 30, fill="#6f4659", outline="#d6a58e", width=3)
    d.rounded_rectangle((82, 109, 367, 184), 14, fill="#261f2d", outline="#d1a38e", width=4)
    slide = smooth(t, 11.9, 14.15)
    y = round(mix(-570, 137, slide))
    strip = Image.new("RGB", (176, 535), CREAM)
    for shot, time in enumerate(PHOTO_TIMES):
        photo = portrait(time, camera=False)
        crop = photo.crop((31, 115, 419, 485)).resize((150, 148), Image.Resampling.LANCZOS)
        strip.paste(crop, (13, 15+shot*165))
    bottom = min(H, y + strip.height)
    if bottom > 144:
        frame.paste(strip.crop((0, max(0, 144-y), strip.width, bottom-y)),
                    (137, max(144, y)))
    d.line((90, 142, 360, 142), fill="#160f1d", width=6)
    return frame


def snapshot_scene(t):
    if t >= 11.65:
        return print_slot(t)
    for at in PHOTO_TIMES:
        if at+.1 <= t < at+.65:
            still = portrait(at)
            return Image.blend(still, Image.new("RGB", (W, H), "#f9e8d6"), .13)
        if at <= t < at+.10:
            still = portrait(at)
            return Image.blend(still, Image.new("RGB", (W, H), "#fff5e7"), .88)
    return portrait(t)


def render(case, scene, sample_times):
    output = HERE / f"{case}.mp4"
    args = [
        str(FFMPEG), "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS),
        "-i", "-", "-an", "-c:v", "libx264", "-preset", "fast", "-crf", "17",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as ffmpeg:
        for index in range(FPS * SECONDS):
            ffmpeg.stdin.write(scene(index/FPS).tobytes())
        ffmpeg.stdin.close()
        if ffmpeg.wait():
            raise RuntimeError(f"FFmpeg failed for {output.name}")
    cell_w, cell_h, gap = 180, 320, 7
    sheet = Image.new("RGB", (3*cell_w+4*gap, 2*cell_h+3*gap), "#eee5df")
    for index, time in enumerate(sample_times):
        row, column = divmod(index, 3)
        art = scene(time).resize((cell_w, cell_h), Image.Resampling.LANCZOS)
        sheet.paste(art, (gap+column*(cell_w+gap), gap+row*(cell_h+gap)))
    sheet.save(HERE / f"{case}.jpg", quality=94)


if __name__ == "__main__":
    render("01", shadow_scene, (.94, 2.75, 5.52, 8.27, 11.62, 15.1))
    render("02", snapshot_scene, (.26, 3.44, 5.88, 7.15, 11.0, 15.05))
