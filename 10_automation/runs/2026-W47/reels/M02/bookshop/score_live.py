"""Synthesize the original stereo score for the bookstore cut."""

import argparse
import math
from pathlib import Path
import wave

import numpy as np


RATE = 48_000
HERE = Path(__file__).resolve().parent
CUES = {
    "cover": 0.0, "eyes": 1.25, "lower": 2.67, "navy_cover": 4.75,
    "mismatch": 5.5, "knit": 6.9, "look_up": 8.45, "finger": 9.45,
    "raise": 10.65, "wipe": 10.98, "return": 11.55, "reveal": 12.38,
    "pair": 14.25,
}


def times(duration):
    return np.arange(round(RATE * duration)) / RATE


def pluck(note, rng, *, bass=False):
    time = times(1.45 if bass else 1.12)
    frequency = 440 * 2 ** ((note - 69) / 12)
    string = np.zeros_like(time)
    position = 0.17 + 0.035 * rng.random()
    for harmonic in range(1, 10):
        # A slightly damped nylon string with a different plucking point per note.
        amplitude = np.sin(np.pi * harmonic * position) / harmonic**1.45
        pitch = frequency * harmonic * (1 + 0.00009 * harmonic**2)
        lifetime = (0.49 if bass else 0.32) / harmonic**0.53
        string += amplitude * np.sin(2 * np.pi * pitch * time) * np.exp(-time / lifetime)
    body = 0.14 * np.sin(2 * np.pi * 189 * time) * np.exp(-time / 0.037)
    attack = 1 - np.exp(-time / 0.0035)
    release = np.clip((time[-1] - time) / 0.12, 0, 1)
    return (string + body) * attack * release


def texture(kind, rng):
    duration, smoothing, pulsing = {
        "page": (0.21, 9, 6),
        "cloth": (0.34, 26, 3),
        "brush": (0.095, 33, 2),
    }[kind]
    time = times(duration)
    noise = rng.normal(0, 1, len(time))
    fibers = np.convolve(noise, np.full(smoothing, 1 / np.sqrt(smoothing)), mode="same")
    phase = time / duration
    envelope = np.sin(np.pi * phase)**2 * (0.65 + 0.35 * np.sin(pulsing * np.pi * phase)**2)
    if kind == "brush":
        fibers += 0.8 * np.sin(2 * np.pi * (160 * time - 530 * time**2))
    return envelope * fibers


def synthesize(path, duration, cue, short):
    music = np.zeros((round(RATE * duration), 2))
    foley = np.zeros_like(music)
    rng = np.random.default_rng(20261204)

    def add(bus, at, sound, gain, pan=0):
        start = round(at * RATE)
        size = min(len(sound), len(bus) - start)
        if size > 0:
            balance = np.array([np.sqrt(1 - pan), np.sqrt(1 + pan)])
            bus[start:start + size] += sound[:size, None] * (gain * balance)

    def notes(section, events, *, bass=False):
        for offset, pitch, gain, pan in events:
            add(music, cue[section] + offset, pluck(pitch, rng, bass=bass), gain, pan)

    notes("cover", [(0.12, 72, .22, -.14), (.64, 76, .17, -.07)])
    notes("eyes", [(.03, 79, .24, .13), (.42, 76, .16, .02), (.91, 74, .16, -.08)])
    notes("lower", [(.08, 72, .23, -.12), (.81, 67, .16, .04),
                    (1.30, 72, .20, -.06), (1.78, 76, .16, .12)])
    notes("navy_cover", [(.16, 74, .19, .04), (.49, 71, .14, -.12)])
    for section, offset, pitch in (
        ("cover", .12, 48), ("eyes", .03, 48), ("lower", .08, 53),
        ("lower", 1.30, 55), ("navy_cover", .16, 50),
        ("return", .00, 48), ("reveal", .91, 53),
    ):
        notes(section, [(offset, pitch, .115, .0)], bass=True)

    notes("return", [(.0, 72, .25, -.12), (.32, 76, .18, .03)])
    notes("reveal", [(.01, 79, .22, .10), (.47, 76, .17, -.02),
                     (.93, 74, .15, -.08)])

    # An actual tonic cadence for each cut, timed from the chosen endpoint.
    if short:
        closing = [(1.06, 67, .15, -.06), (.61, 72, .21, -.12), (.58, 76, .08, .12)]
    else:
        add(music, cue["pair"], pluck(55, rng, bass=True), .10, .02)
        notes("pair", [(.02, 76, .19, -.15), (.44, 79, .20, .15)])
        closing = [(1.36, 74, .17, .05), (.82, 72, .23, -.12), (.79, 76, .09, .12)]
    for before_end, pitch, gain, pan in closing:
        if duration >= before_end:
            add(music, duration - before_end, pluck(pitch, rng), gain, pan)
    bass_at = duration - (.61 if short else .82)
    if bass_at >= 0:
        add(music, bass_at, pluck(48, rng, bass=True), .13)

    for section in ("eyes", "lower", "navy_cover", "return", "reveal"):
        add(music, cue[section] + .24, texture("brush", rng), .014, -.08)
    point = times(.25)
    point_envelope = np.exp(-point / .075) * np.clip((.25 - point) / .025, 0, 1)
    add(foley, cue["finger"] + .01, pluck(77, rng)[:len(point)] * point_envelope, .14, .13)
    for section, offset, kind, gain, pan in (
        ("eyes", .00, "page", .023, -.13),
        ("lower", .12, "page", .039, .12),
        ("navy_cover", .00, "page", .027, .15),
        ("knit", .03, "cloth", .055, .04),
        ("look_up", .03, "cloth", .015, -.08),
        ("raise", .04, "page", .042, .18),
        ("wipe", .06, "page", .031, -.12),
        ("reveal", .02, "cloth", .020, .13),
    ):
        add(foley, cue[section] + offset, texture(kind, rng), gain, pan)

    def space(signal):
        wet = signal.copy()
        for delay, gain in ((.024, .092), (.041, .058), (.067, .037), (.099, .019)):
            offset = round(delay * RATE)
            if offset < len(signal):
                wet[offset:] += gain * signal[:-offset, ::-1]
        return wet

    music = space(music)
    time = times(duration)
    # Fade the preceding note within 35 ms, with no reflections after the cut.
    before = np.clip((cue["mismatch"] - time) / .035, 0, 1)
    gate = np.where(time >= cue["return"], 1, before)
    mix = music * gate[:, None] + space(foley)
    mix *= np.clip((duration - time) / .22, 0, 1)[:, None]
    peak = np.max(np.abs(mix), initial=0)
    if peak > 0:
        mix *= .68 / peak
    with wave.open(str(path), "wb") as output:
        output.setparams((2, 2, RATE, 0, "NONE", "not compressed"))
        output.writeframes(np.round(mix * 32767).astype("<i2").tobytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--short", action="store_true", help="Use the shorter tonic cadence")
    parser.add_argument("--duration", type=float, help="Exact length in seconds")
    parser.add_argument("--output", type=Path, help="Destination WAV")
    parser.add_argument("--cue", action="append", default=[], metavar="NAME=SECONDS",
                        help="Move one cue in seconds. Repeatable.")
    args = parser.parse_args()
    cue = CUES.copy()
    for edit in args.cue:
        try:
            name, value = edit.split("=", 1)
            seconds = float(value)
            if name not in cue or not math.isfinite(seconds) or seconds < 0:
                raise ValueError
            cue[name] = seconds
        except ValueError:
            parser.error(f"Invalid cue {edit!r}. Names: {', '.join(cue)}")
    if cue["mismatch"] >= cue["return"]:
        parser.error("The mismatch cue must precede the return cue")
    duration = args.duration if args.duration is not None else (14.25 if args.short else 16.25)
    if not math.isfinite(duration) or duration <= 0:
        parser.error("Duration must be finite and positive")
    path = args.output or HERE / ("score_short.wav" if args.short else "score_live.wav")
    synthesize(path, duration, cue, args.short)


if __name__ == "__main__":
    main()
