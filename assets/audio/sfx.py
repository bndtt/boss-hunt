#!/usr/bin/env python3
"""Every sound effect of Boss Hunt, synthesised from sines and noise: no samples, no downloads, so all of it is ours.

    python3 assets/audio/sfx.py                 build every sound, the previews and the report
    python3 assets/audio/sfx.py tap_3 coin      build only these (no previews, no report)
    python3 assets/audio/sfx.py --pictures DIR  also draw spectrograms into DIR (needs matplotlib)

Out: sfx/<name>.ogg, preview/<group>.wav (all sounds of a group in a row), preview/contents.txt (what plays when).
The same source always gives the same files: each sound has its own random seed, taken from its name.
"""
import argparse
import subprocess
import sys
import wave
import zlib
from pathlib import Path

import numpy as np

SR = 44100
HERE = Path(__file__).resolve().parent
OUT, PREVIEW = HERE / "sfx", HERE / "preview"
FADE = int(0.02 * SR)
PEAK = 10 ** (-1.5 / 20)  # vorbis overshoots a little when decoded

# Loudest tenth of a second in each group, in dB (K-weighted), so nothing jumps out when sounds follow each other.
LEVEL = {"strikes": -15, "impacts": -12, "soul": -15, "menu": -20, "world": -14, "spare": -14}

rng = np.random.default_rng(0)
SOUNDS = {}


def sound(group, seconds, offset=0.0):
    """Registers a recipe. `offset` moves its level away from the group's."""
    def add(f):
        SOUNDS[f.__name__] = (group, seconds, offset, f)
        return f
    return add


# ------------------------------------------------------------ building blocks

def times(d):
    return np.arange(int(d * SR)) / SR


def decay(d, tau, attack=0.002):
    t = times(d)
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / tau)


def swell(d, peak=0.5, sharp=2.0):
    """0 to 1 at `peak` (a fraction of d) and back to 0."""
    a = times(d) / d
    return np.where(a < peak, a / peak, (1 - a) / (1 - peak)).clip(0) ** sharp


def glide(d, f0, f1, curve=1.0):
    """The phase of a tone that slides from f0 to f1."""
    a = (times(d) / d) ** curve
    return 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** a) / SR


def spectrum(x, gain):
    """Filters x with gain(frequency)."""
    n = 1 << int(np.ceil(np.log2(len(x) + SR // 4)))
    return np.fft.irfft(np.fft.rfft(x, n) * gain(np.fft.rfftfreq(n, 1 / SR)), n)[:len(x)]


def highpass(x, f, order=2):
    return spectrum(x, lambda w: 1 / np.sqrt(1 + (f / np.maximum(w, 1e-3)) ** (2 * order)))


def lowpass(x, f, order=2):
    return spectrum(x, lambda w: 1 / np.sqrt(1 + (w / f) ** (2 * order)))


def air(d, path, width=0.7):
    """Noise through a band that moves: path = [(fraction of d, centre in Hz), ...]; width in octaves."""
    n, hop = 1024, 256
    count = int(d * SR)
    x = rng.standard_normal(count + 2 * n)
    win = np.hanning(n + 1)[:-1]
    w = np.log2(np.maximum(np.fft.rfftfreq(n, 1 / SR), 20))
    at, centre = zip(*path)
    out = np.zeros(len(x))
    for i in range(0, len(x) - n, hop):
        c = np.interp((i - n / 2) / count, at, np.log2(centre))
        out[i:i + n] += win * np.fft.irfft(np.fft.rfft(win * x[i:i + n]) * np.exp(-0.5 * ((w - c) / width) ** 2), n)
    out = out[n:n + count]
    return out / (np.sqrt(np.mean(out ** 2)) + 1e-9) * 0.3


def partials(d, f, table, attack=0.001):
    """Struck things: table = [(ratio, loudness, ring time), ...]."""
    t = times(d)
    x = sum(g * np.exp(-t / tau) * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6.28)) for r, g, tau in table if f * r < 18000)
    return x * np.minimum(1, t / attack)


def chime(d, f, ring=0.35, bright=1.0):
    return partials(d, f, [(1, 1, ring), (2.003, 0.45 * bright, ring * 0.7), (3.01, 0.22 * bright, ring * 0.45), (5.4, 0.16 * bright, ring * 0.22), (8.9, 0.07 * bright, ring * 0.1)])


def blade(d, f, ring=0.4):
    """Steel: a crowd of partials that belong to no chord, each doubled so it shimmers."""
    table = []
    for r in (1, 1.47, 2.09, 2.56, 3.39, 4.08, 5.21, 6.3):
        g, tau = 0.8 / r ** 0.5, ring / r ** 0.6
        table += [(r, g, tau), (r * 1.006, g * 0.7, tau)]
    return partials(d, f, table) * 0.4


def bronze(d, f, ring=1.2):
    return partials(d, f, [(0.5, 0.2, ring * 1.2), (1, 1, ring), (1.19, 0.7, ring * 0.8), (1.5, 0.5, ring * 0.6), (2, 0.8, ring * 0.6), (2.004, 0.5, ring * 0.6),
                           (2.74, 0.45, ring * 0.35), (3.76, 0.3, ring * 0.25), (5.3, 0.2, ring * 0.14), (7.1, 0.12, ring * 0.08)], 0.002)


def boom(d, f0, f1, tau, drive=3.0):
    """A low hit. Driven hard, so a phone that can't play the note still plays its overtones."""
    x = np.sin(glide(d, f0, f1, 0.35)) * decay(d, tau, 0.002)
    x = (np.tanh(drive * x + 0.7) - np.tanh(0.7)) * np.exp(-times(d) / (tau * 2.5))
    # the deep note keeps only a share, the overtones carry the hit
    return 1.9 * spectrum(x, lambda w: 0.12 + 0.88 / (1 + (330 / np.maximum(w, 1e-3)) ** 4))


def crack(d, low, high, tau):
    x = highpass(lowpass(rng.standard_normal(int(d * SR)), high), low)
    return x / np.max(np.abs(x)) * decay(d, tau, 0.0008)


def grains(d, count, make, spread=lambda u: u, size=lambda u: 1.0):
    """Many small sounds: make(u) for u from 0 to 1, placed at spread(u) of d."""
    out = np.zeros(int(d * SR))
    for u in np.sort(rng.uniform(0, 1, count)):
        g = make(u) * size(u)
        i = int(np.clip(spread(u), 0, 1) * d * SR)
        g = g[:len(out) - i]
        out[i:i + len(g)] += g
    return out


def fire(d, density=60):
    return air(d, [(0, 500), (1, 900)], 1.0) * 0.7 + grains(d, int(density * d), lambda u: crack(0.02, 900, 7000, 0.004) * rng.uniform(0.2, 1))


def bolt(d, f=900, tau=0.12):
    """Electric: a tone whose pitch jumps about, with sparks."""
    n = int(d * SR)
    steps = np.repeat(rng.uniform(0.4, 2.6, n // 130 + 1), 130)[:n]
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f * steps) / SR)) * 0.35
    sparks = grains(d, int(90 * d) + 3, lambda u: crack(0.015, 1500, 12000, 0.003) * rng.uniform(0.3, 1))
    return (lowpass(x, 7000) + sparks) * decay(d, tau, 0.001)


def growl(d, f0, f1, rough=27):
    """A big throat: a buzzing tone shaped by two moving resonances."""
    t = times(d)
    p = glide(d, f0, f1)
    x = sum(np.sin(k * p + 0.6 * np.sin(2 * np.pi * rough * t)) / k for k in range(1, 26))
    x = spectrum(x, lambda w: 0.06 + np.exp(-((w - 520) / 220) ** 2) + 0.8 * np.exp(-((w - 1250) / 380) ** 2))
    return highpass(x, 170, 3) * (0.75 + 0.25 * np.sin(2 * np.pi * rough * t)) * 0.7


def bubbles(d, count, low=350, high=1400):
    def one(_):
        f, n = rng.uniform(low, high), rng.uniform(0.03, 0.08)
        return np.sin(glide(n, f, f * 1.9)) * swell(n, 0.2, 1) * rng.uniform(0.3, 1)
    return grains(d, count, one, lambda u: u * 0.92)


def sparkle(d, count, notes, spread=lambda u: u * 0.8, ring=0.09):
    return grains(d, count, lambda u: chime(ring * 3, rng.choice(notes), ring, 0.6) * rng.uniform(0.25, 0.7), spread)


def room(x, seconds=0.5, wet=0.25, dark=4500):
    """The echo of a hall, itself only fading noise."""
    n = int(seconds * SR)
    tail = lowpass(rng.standard_normal(n), dark) * np.exp(-6 * np.arange(n) / n)
    tail /= np.sqrt(np.sum(tail ** 2))
    size = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(tail, size), size)[:len(x)]
    return x + wet * y


def mix(d, *layers):
    """layers = (start in seconds, loudness, sound)."""
    out = np.zeros(int(d * SR))
    for start, gain, x in layers:
        i = int(start * SR)
        x = gain * x[:len(out) - i]
        # a layer that stops while it still rings would click
        n = min(FADE, len(x))
        x[len(x) - n:] *= np.linspace(1, 0, n)
        out[i:i + len(x)] += x
    return out


# D major pentatonic: any of these notes sound right together, whatever is tapped while whatever rings.
D4, E4, FS4, A4, B4 = 293.66, 329.63, 369.99, 440.0, 493.88
D5, E5, FS5, A5, B5 = (2 * f for f in (D4, E4, FS4, A4, B4))
D6, E6, FS6, A6, B6 = (2 * f for f in (D5, E5, FS5, A5, B5))
HIGH = [D6, E6, FS6, A6, B6, 2 * D6, 2 * FS6]


# ------------------------------------------------------------ strikes: wind-up, swing, then the hit
# A wind-up lasts as long as the quiet opening of the full scene (Strikes.luau), and swells into the swing.

@sound("strikes", 0.95)
def jade_windup(d):
    return room(mix(d, (0, 0.5, chime(d, A5, 0.5, 0.5) * swell(d, 0.75, 1.5) * 2), (0, 0.5, air(d, [(0, 1200), (1, 4200)], 0.4) * swell(d, 0.85, 2)),
                    (0.6, 0.6, blade(d - 0.6, 2350, 0.18))), 0.5, 0.3)


@sound("strikes", 0.5)
def jade_swing(d):
    return mix(d, (0, 1.6, air(d, [(0, 5200), (0.35, 2600), (1, 900)], 0.5) * swell(d, 0.16, 1.6)), (0.02, 0.55, blade(d - 0.02, 2900, 0.16)))


@sound("impacts", 1.0)
def jade_impact(d):
    return room(mix(d, (0, 0.7, crack(0.2, 900, 12000, 0.03)), (0, 0.8, boom(0.5, 330, 105, 0.12)), (0.01, 0.8, blade(d - 0.01, 1850, 0.4)),
                    (0.03, 0.35, sparkle(0.7, 16, HIGH))), 0.6, 0.25)


@sound("strikes", 1.3)
def spear_windup(d):
    return room(mix(d, (0, 0.55, sum(np.sin(k * glide(d, D4, 2 * D4)) / k ** 1.4 for k in range(1, 7)) * swell(d, 0.9, 1.6)),
                    (0, 0.7, fire(d, 40) * swell(d, 0.85, 1.3)), (0.2, 0.3, sparkle(d - 0.2, 14, HIGH[:5]))), 0.6, 0.25)


@sound("strikes", 0.8)
def spear_swing(d):
    cry = sum(np.sin(k * glide(0.55, 950, 1900, 0.6) + 3 * np.sin(2 * np.pi * 17 * times(0.55))) / k ** 1.5 for k in range(1, 5))
    return room(mix(d, (0, 1.4, air(d, [(0, 700), (0.3, 2600), (1, 800)], 0.7) * swell(d, 0.2, 1.4)), (0, 0.8, fire(d, 70) * swell(d, 0.25, 1)),
                    (0.05, 0.28, cry * swell(0.55, 0.3, 1.2))), 0.5, 0.25)


@sound("impacts", 1.2)
def spear_impact(d):
    return room(mix(d, (0, 0.6, crack(0.3, 500, 9000, 0.05)), (0, 1, boom(0.8, 300, 90, 0.2, 4)), (0.02, 0.9, fire(d - 0.02, 90) * decay(d - 0.02, 0.28)),
                    (0.04, 0.3, chime(d - 0.04, D5, 0.5) + chime(d - 0.04, A5, 0.5))), 0.7, 0.25)


@sound("strikes", 0.95)
def hammer_windup(d):
    drum = [(t, 0.55 + 0.45 * t / 0.7, boom(0.3, 340, 170, 0.07, 3)) for t in (0, 0.2, 0.36, 0.49, 0.59, 0.67, 0.74)]
    return room(mix(d, *drum, (0, 0.7, bolt(d, 500, 9) * swell(d, 0.9, 1.6))), 0.4, 0.2)


@sound("strikes", 0.55)
def hammer_swing(d):
    return mix(d, (0, 0.7, boom(0.3, 260, 130, 0.07)), (0, 1.5, air(d, [(0, 400), (0.5, 1700), (1, 2800)], 0.7) * swell(d, 0.25, 1.4)))


@sound("strikes", 0.5)
def hammer_fall(d):
    x = np.sin(glide(d, 1300, 260, 1.4)) + 0.5 * np.sin(2 * glide(d, 1300, 260, 1.4))
    return mix(d, (0, 0.35, x * swell(d, 0.8, 1.5)), (0, 1.3, air(d, [(0, 3000), (1, 500)], 0.7) * swell(d, 0.75, 1.5)), (0, 0.4, bolt(d, 1100, 0.4) * swell(d, 0.8, 1)))


@sound("impacts", 1.5)
def hammer_impact(d):
    roll = air(d, [(0, 700), (0.3, 320), (1, 220)], 0.9) * decay(d, 0.45) * (0.7 + 0.3 * np.sin(2 * np.pi * 11 * times(d)))
    return room(mix(d, (0, 0.9, crack(0.25, 600, 12000, 0.035)), (0, 1.1, boom(1, 280, 80, 0.26, 5)), (0, 0.7, bolt(0.6, 1200, 0.14)), (0.03, 1.3, roll)), 0.9, 0.3)


@sound("strikes", 1.0)
def staff_windup(d):
    turn = np.abs(np.sin(np.cumsum(np.interp(times(d) / d, [0, 1], [3.5, 11])) * np.pi / SR)) ** 3
    return mix(d, (0, 1.6, air(d, [(0, 700), (1, 1900)], 0.5) * turn * swell(d, 0.85, 0.6)), (0, 0.12, blade(d, 1250, 0.5) * turn))


@sound("strikes", 0.4)
def staff_swing(d):
    x = np.sin(glide(d, 1100, 330)) + 0.4 * np.sin(2 * glide(d, 1100, 330))
    return mix(d, (0, 0.4, x * swell(d, 0.35, 1.2)), (0, 1.5, air(d, [(0, 2400), (1, 600)], 0.6) * swell(d, 0.4, 1.3)))


@sound("impacts", 1.5)
def staff_impact(d):
    return room(mix(d, (0, 0.6, crack(0.2, 400, 8000, 0.04)), (0, 1.1, boom(0.9, 270, 82, 0.24, 5)), (0, 0.85, bronze(d, 294, 0.55)),
                    (0.05, 0.8, grains(d - 0.05, 40, lambda u: crack(0.05, 250, 2600, 0.012) * rng.uniform(0.2, 1), lambda u: u ** 1.7 * 0.7, lambda u: 1 - u))), 0.8, 0.25)


@sound("strikes", 0.9)
def ring_windup(d):
    t = times(d)
    hum = sum(np.sin(2 * np.pi * f * t) for f in (D4, D4 * 1.012, A4, A4 * 1.009, D5)) * 0.25
    return mix(d, (0, 0.6, hum * swell(d, 0.9, 0.9)), (0, 1.1, air(d, [(0, 900), (1, 3400)], 0.8) * swell(d, 0.9, 1.6) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))))


@sound("strikes", 1.1)
def ring_swing(d):
    turn = 0.45 + 0.55 * np.sin(np.pi * np.cumsum(np.interp(times(d) / d, [0, 1], [5, 9])) / SR) ** 2
    return mix(d, (0, 1.6, air(d, [(0, 1500), (0.4, 2600), (1, 1100)], 0.8) * turn * swell(d, 0.25, 1)), (0, 0.4, blade(d, 1500, 0.5) * turn))


@sound("strikes", 0.4)
def ring_close(d):
    return mix(d, (0, 1.4, air(d, [(0, 3600), (1, 800)], 0.5) * swell(d, 0.45, 1.6)), (0.08, 0.4, blade(d - 0.08, 1750, 0.12)))


@sound("impacts", 1.3)
def ring_impact(d):
    return room(mix(d, (0, 0.6, crack(0.2, 1000, 10000, 0.03)), (0, 0.9, boom(0.6, 320, 95, 0.16)), (0, 0.9, blade(d, 1180, 0.6)),
                    (0.03, 1.0, air(d - 0.03, [(0, 3200), (1, 900)], 0.9) * decay(d - 0.03, 0.3, 0.03))), 0.6, 0.25)


@sound("strikes", 1.0)
def scythe_windup(d):
    return room(mix(d, (0, 0.55, growl(d, 95, 150, 23) * swell(d, 0.85, 1.5)), (0, 0.7, fire(d, 50) * swell(d, 0.9, 1.2)), (0.66, 0.5, blade(d - 0.66, 1500, 0.2))), 0.5, 0.25)


@sound("strikes", 0.55)
def scythe_swing(d):
    return mix(d, (0, 1.5, air(d, [(0, 600), (0.5, 2100), (1, 1200)], 0.7) * swell(d, 0.3, 1.5)), (0, 0.8, fire(d, 80) * decay(d, 0.2, 0.03)))


@sound("strikes", 0.7)
def scythe_harvest(d):
    return mix(d, (0, 1.8, air(d, [(0, 3800), (0.4, 1400), (1, 420)], 0.6) * swell(d, 0.22, 1.5)), (0.02, 0.6, blade(d - 0.02, 1320, 0.26)))


@sound("strikes", 0.6, 2)
def scythe_bite(d):
    teeth = grains(d, 22, lambda u: crack(0.06, 300, 4200, 0.014) * rng.uniform(0.4, 1), lambda u: u ** 2 * 0.35)
    return mix(d, (0, 0.9, teeth), (0, 0.9, boom(d, 250, 100, 0.14, 4)), (0, 0.4, growl(d, 170, 95, 31) * decay(d, 0.18, 0.02)))


@sound("impacts", 1.5)
def scythe_impact(d):
    return room(mix(d, (0, 0.7, crack(0.25, 500, 9000, 0.05)), (0, 1.1, boom(0.9, 260, 98, 0.26, 5)), (0, 0.55, growl(d, 210, 80, 29) * decay(d, 0.35, 0.02)),
                    (0.02, 1.0, fire(d - 0.02, 110) * decay(d - 0.02, 0.4)), (0, 0.4, blade(d, 1050, 0.4))), 0.8, 0.25)


@sound("strikes", 0.65)
def sickle_windup(d):
    wings = air(d, [(0, 2200), (1, 3600)], 0.5) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 46 * times(d))))
    return mix(d, (0, 1.2, lowpass(wings, 8000) * swell(d, 0.8, 1.2)), (0.1, 0.35, sparkle(d - 0.1, 10, HIGH[:5])))


@sound("strikes", 0.45)
def sickle_swing(d):
    turn = 0.4 + 0.6 * np.sin(2 * np.pi * 14 * times(d)) ** 2
    return mix(d, (0, 1.6, air(d, [(0, 1200), (1, 4200)], 0.5) * turn * swell(d, 0.4, 1)), (0, 0.4, blade(d, 2100, 0.15)))


@sound("strikes", 0.6, 1)
def sickle_catch(d):
    return room(mix(d, (0, 0.6, crack(0.08, 1200, 11000, 0.012)), (0, 0.8, chime(d, A5, 0.25)), (0, 0.6, blade(d, 1900, 0.22))), 0.4, 0.25)


@sound("strikes", 1.0)
def sickle_pull(d):
    x = sum(np.sin(k * glide(d, 880, 130, 1.3)) / k ** 1.2 for k in range(1, 8))
    return mix(d, (0, 0.4, x * swell(d, 0.7, 1.2)), (0, 1.0, fire(d, 60) * swell(d, 0.8, 1.2)), (0, 0.9, air(d, [(0, 2400), (1, 380)], 0.7) * swell(d, 0.75, 1.3)))


@sound("impacts", 1.4)
def sickle_impact(d):
    return room(mix(d, (0, 0.7, crack(0.25, 500, 9000, 0.05)), (0, 1.1, boom(0.8, 270, 84, 0.24, 5)), (0.02, 0.8, fire(d - 0.02, 90) * decay(d - 0.02, 0.35)),
                    (0.02, 0.4, sum(chime(d - 0.02, f, 0.6) for f in (D5, FS5, A5)) * 0.6)), 0.8, 0.25)


@sound("strikes", 0.65)
def maw_windup(d):
    return mix(d, (0, 0.8, growl(d, 85, 170, 21) * swell(d, 0.85, 1.3)), (0, 0.6, fire(d, 40) * swell(d, 0.9, 1.2)))


@sound("strikes", 0.8, 2)
def maw_swing(d):
    split = grains(d - 0.05, 30, lambda u: crack(0.05, 250, 3500, 0.012) * rng.uniform(0.3, 1), lambda u: u * 0.8, lambda u: 1 - 0.6 * u)
    return mix(d, (0, 0.8, crack(0.15, 700, 9000, 0.02)), (0, 0.9, boom(0.5, 270, 105, 0.12, 4)), (0, 0.5, blade(0.5, 980, 0.2)), (0.05, 0.8, split))


@sound("strikes", 0.9, 1)
def maw_rise(d):
    return mix(d, (0, 0.95, growl(d, 110, 260, 34) * swell(d, 0.45, 0.8)), (0, 1.0, fire(d, 90) * swell(d, 0.5, 1)))


@sound("impacts", 1.6)
def maw_impact(d):
    return room(mix(d, (0, 0.8, crack(0.12, 500, 7000, 0.02)), (0.05, 0.6, crack(0.2, 300, 5000, 0.04)), (0, 1.1, boom(1, 250, 98, 0.3, 5)),
                    (0.04, 0.75, growl(d - 0.04, 240, 75, 26) * decay(d - 0.04, 0.42, 0.02)), (0.04, 0.8, fire(d - 0.04, 100) * decay(d - 0.04, 0.4))), 0.9, 0.3)


@sound("impacts", 0.55, -4)
def hit_good(d):
    return mix(d, (0, 0.5, crack(0.08, 900, 9000, 0.012)), (0, 0.7, chime(d, D5, 0.2)), (0.06, 0.7, chime(d - 0.06, A5, 0.2)))


@sound("impacts", 1.2, -2)
def hit_perfect(d):
    run = [(i * 0.055, 0.6 + 0.08 * i, chime(d - i * 0.055, f, 0.4)) for i, f in enumerate((D5, FS5, A5, D6))]
    return room(mix(d, (0, 0.5, crack(0.1, 1500, 12000, 0.015)), *run, (0.22, 0.6, sparkle(d - 0.22, 22, HIGH))), 0.7, 0.3)


@sound("impacts", 0.7, -2)
def too_weak(d):
    """The weapon bounces off: a dull clank, then a small slide down. Disappointed, not a punishment."""
    x = np.sin(glide(0.35, 420, 230)) + 0.35 * np.sin(3 * glide(0.35, 420, 230))
    return mix(d, (0, 0.8, partials(d, 410, [(1, 1, 0.07), (1.52, 0.8, 0.05), (2.63, 0.5, 0.04), (4.1, 0.3, 0.02)])), (0, 0.6, boom(0.25, 280, 150, 0.05)),
               (0.14, 0.4, x * swell(0.35, 0.15, 1)))


# ------------------------------------------------------------ the soul

@sound("soul", 0.6)
def soul_dive(d):
    return mix(d, (0, 1.4, air(d, [(0, 500), (0.6, 3400), (1, 1200)], 0.6) * swell(d, 0.55, 1.5)), (0, 0.3, np.sin(glide(d, 300, 1200)) * swell(d, 0.55, 1.5)))


@sound("soul", 0.24, -6)
def soul_squeeze(d):
    return mix(d, (0, 0.6, np.sin(glide(d, 420, 900, 1.5)) * swell(d, 0.8, 1.5)), (0, 0.5, grains(d, 9, lambda u: crack(0.012, 1500, 9000, 0.002) * rng.uniform(0.3, 1))))


def tap(d, tier):
    """One step of the climb. Same key, one note higher each time, and every tier adds something to hear."""
    note = (D5, E5, FS5, A5, B5, D6, FS6)[tier - 1]
    ring = 0.16 + 0.05 * tier
    layers = [(0, 0.4 + 0.04 * tier, crack(0.1, 900, 10000, 0.012 + 0.003 * tier)), (0, 0.55 + 0.05 * tier, boom(0.4, 300, 140 - 6 * tier, 0.05 + 0.015 * tier)), (0, 0.8, chime(d, note, ring))]
    if tier >= 3:
        layers.append((0.01, 0.35, chime(d - 0.01, note / 2, ring)))
    if tier >= 4:
        layers.append((0.03, 0.4, chime(d - 0.03, note * 1.5, ring * 0.8, 0.6)))
    if tier >= 5:
        layers.append((0.05, 0.5, sparkle(d - 0.05, 8 + 5 * (tier - 4), HIGH)))
    if tier >= 6:
        layers.append((0, 0.4, blade(d, 1470, ring)))
    if tier == 7:
        layers += [(0.05 * i, 0.4, chime(d - 0.05 * i, f, 0.7)) for i, f in enumerate((D5, FS5, A5, D6, FS6, A6))]
    return room(mix(d, *layers), 0.3 + 0.08 * tier, 0.12 + 0.03 * tier)


for step, (length, louder) in enumerate(((0.4, -4), (0.45, -3.3), (0.5, -2.6), (0.6, -2), (0.75, -1.3), (0.95, -0.6), (1.5, 0)), 1):
    def recipe(d, tier=step):
        return tap(d, tier)
    recipe.__name__ = f"tap_{step}"
    sound("soul", length, louder)(recipe)


@sound("soul", 0.75, -3)
def soul_leak(d):
    """Light forces its way out. The burst cuts it off, so it is only as long as the rarest soul needs."""
    x = sum(np.sin(glide(d, f, f * 2, 1.2)) for f in (D5, D5 * 1.01, A5))
    return mix(d, (0, 0.25, x * np.minimum(1, times(d) * 3 / d)), (0, 0.8, air(d, [(0, 1500), (1, 6500)], 0.5) * (times(d) / d) ** 0.7))


@sound("soul", 1.2)
def soul_open(d):
    glass = grains(0.6, 34, lambda u: chime(0.12, rng.uniform(1800, 6500), 0.03, 1) * rng.uniform(0.2, 0.8), lambda u: u ** 2)
    return room(mix(d, (0, 0.7, crack(0.25, 700, 11000, 0.04)), (0, 1, boom(0.7, 310, 95, 0.16)), (0, 0.7, glass), (0.05, 0.45, sum(chime(d - 0.05, f, 0.5) for f in (D5, A5, D6)) * 0.6)), 0.7, 0.3)


@sound("soul", 2.0, 2)
def soul_open_rare(d):
    glass = grains(0.9, 60, lambda u: chime(0.12, rng.uniform(1800, 7500), 0.04, 1) * rng.uniform(0.2, 0.8), lambda u: u ** 2)
    rise = [(0.1 + 0.07 * i, 0.5, chime(d - 0.1 - 0.07 * i, f, 0.8)) for i, f in enumerate((D5, FS5, A5, D6, FS6, A6))]
    return room(mix(d, (0, 0.8, crack(0.3, 500, 11000, 0.06)), (0, 1.2, boom(1, 280, 78, 0.28, 5)), (0, 0.7, glass), *rise, (0.3, 0.5, sparkle(d - 0.3, 45, HIGH, lambda u: u * 0.7))), 1.2, 0.35)


@sound("soul", 0.7, -1)
def soul_reveal(d):
    return room(mix(d, (0, 0.7, boom(0.3, 330, 150, 0.06)), (0, 0.6, crack(0.08, 1000, 9000, 0.012)), (0.02, 0.6, sum(chime(d - 0.02, f, 0.3) for f in (A5, D6)))), 0.4, 0.25)


@sound("soul", 0.6)
def soul_grow(d):
    """The creature turns out bigger. Played lower for each size, so one file serves all of them."""
    return mix(d, (0, 1, boom(d, 330, 120, 0.14, 4)), (0, 0.5, crack(0.1, 500, 6000, 0.02)), (0, 0.35, np.sin(glide(0.25, 180, 620, 0.7)) * swell(0.25, 0.3, 1)))


@sound("soul", 0.45, -1)
def soul_fold(d):
    return mix(d, (0, 1.4, air(d, [(0, 3800), (1, 700)], 0.6) * swell(d, 0.4, 1.4)), (0, 0.4, np.sin(glide(d, 1300, 350)) * swell(d, 0.4, 1.4)))


@sound("soul", 1.5, -2)
def absorb_pour(d):
    t = times(d)
    x = sum(np.sin(glide(d, f, f * 1.5) + 2 * np.sin(2 * np.pi * 5.5 * t)) for f in (D4, A4, D5)) * 0.35
    return room(mix(d, (0, 0.55, x * swell(d, 0.75, 1)), (0, 0.9, air(d, [(0, 900), (1, 3000)], 0.6) * swell(d, 0.75, 1.2) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))),
                    (0.1, 0.4, sparkle(d - 0.2, 22, HIGH[:5]))), 0.5, 0.25)


@sound("soul", 0.2, -6)
def absorb_drop(d):
    return mix(d, (0, 0.8, np.sin(glide(0.09, 700, 1500)) * swell(0.09, 0.15, 1)), (0.03, 0.5, chime(d - 0.03, D6, 0.06, 0.5)))


@sound("soul", 1.0)
def absorb_done(d):
    return room(mix(d, (0, 1, boom(0.6, 300, 100, 0.15)), (0, 0.4, crack(0.15, 800, 8000, 0.025)), (0.01, 0.6, sum(chime(d, f, 0.45) for f in (D5, FS5, A5, D6)) * 0.6),
                    (0.05, 0.4, sparkle(d - 0.05, 16, HIGH))), 0.6, 0.3)


@sound("soul", 0.5, -2)
def farm_fall(d):
    return mix(d, (0, 0.45, np.sin(glide(d, 1700, 420)) * swell(d, 0.75, 1.2)), (0, 1.0, air(d, [(0, 3600), (1, 900)], 0.5) * swell(d, 0.8, 1.3)))


@sound("soul", 0.9)
def farm_land(d):
    return room(mix(d, (0, 1, boom(0.6, 280, 95, 0.15, 4)), (0, 0.5, crack(0.2, 300, 4000, 0.04)), (0.03, 0.5, chime(d - 0.03, D5, 0.35) + chime(d - 0.03, A5, 0.35))), 0.5, 0.2)


# ------------------------------------------------------------ menu, gold, power

@sound("menu", 0.07)
def click(d):
    return mix(d, (0, 0.8, partials(d, 1150, [(1, 1, 0.014), (2.7, 0.4, 0.006)])), (0, 0.3, crack(0.01, 2000, 9000, 0.002)))


@sound("menu", 0.13)
def press(d):
    return mix(d, (0, 0.9, partials(d, 520, [(1, 1, 0.03), (2.4, 0.4, 0.012)])), (0, 0.3, crack(0.02, 900, 6000, 0.004)))


@sound("menu", 0.26)
def deny(d):
    two = lambda f: (np.sin(2 * np.pi * f * times(0.1)) + 0.4 * np.sin(6 * np.pi * f * times(0.1))) * swell(0.1, 0.08, 0.7)
    return mix(d, (0, 0.7, two(330)), (0.12, 0.7, two(247)))


@sound("menu", 0.25)
def bar_good(d):
    return chime(d, A5, 0.08, 0.7)


@sound("menu", 0.4, 1)
def bar_perfect(d):
    return mix(d, (0, 0.7, chime(d, D6, 0.12)), (0.045, 0.8, chime(d - 0.045, A6, 0.12)))


@sound("menu", 0.3, -3)
def coin(d):
    """Heard every few seconds on the farm, so it stays small."""
    return mix(d, (0, 0.7, partials(d, 2350, [(1, 1, 0.05), (1.51, 0.6, 0.05), (2.4, 0.3, 0.025)])), (0.05, 0.8, partials(d - 0.05, 3140, [(1, 1, 0.07), (1.5, 0.5, 0.05), (2.3, 0.2, 0.03)])))


@sound("menu", 0.9, 1)
def coins(d):
    one = lambda u: partials(0.16, rng.uniform(2000, 3900), [(1, 1, 0.04), (1.51, 0.6, 0.04), (2.4, 0.3, 0.02)]) * rng.uniform(0.35, 1)
    return grains(d, 17, one, lambda u: u ** 1.4 * 0.72)


@sound("menu", 0.7, 2)
def buy(d):
    return room(mix(d, (0, 0.6, press(0.13)), (0.05, 0.5, coins(0.45)), (0.14, 0.6, chime(d - 0.14, D5, 0.2)), (0.22, 0.7, chime(d - 0.22, A5, 0.25))), 0.3, 0.15)


@sound("menu", 0.5, 1)
def equip(d):
    return mix(d, (0, 0.6, air(0.2, [(0, 1500), (1, 4500)], 0.5) * swell(0.2, 0.6, 1.2)), (0.12, 0.8, blade(d - 0.12, 1700, 0.16)))


@sound("menu", 0.09, -3)
def tick(d):
    return partials(d, 1480, [(1, 1, 0.018), (2.9, 0.3, 0.007)])


@sound("menu", 0.26, -2)
def appear(d):
    return mix(d, (0, 0.7, np.sin(glide(0.16, 380, 900, 0.7)) * swell(0.16, 0.25, 1)), (0.07, 0.4, chime(d - 0.07, D6, 0.06, 0.5)))


@sound("menu", 0.55, 1)
def bar_fill(d):
    return mix(d, (0, 0.5, np.sin(glide(d, 350, 1050)) * swell(d, 0.8, 0.8)), (0, 0.6, air(d, [(0, 1000), (1, 4000)], 0.5) * swell(d, 0.8, 1.2)))


@sound("menu", 0.9, 4)
def ready(d):
    """The next creature can be beaten now."""
    return room(mix(d, *((0.08 * i, 0.7, chime(d - 0.08 * i, f, 0.3)) for i, f in enumerate((A5, D6, FS6))), (0.2, 0.3, sparkle(d - 0.2, 12, HIGH))), 0.5, 0.25)


@sound("menu", 0.9, 4)
def seal(d):
    """A gate seal lights up: a stamp, then its glow."""
    return room(mix(d, (0, 0.9, boom(0.3, 300, 140, 0.05)), (0, 0.5, crack(0.08, 600, 5000, 0.014)), (0.05, 0.6, chime(d - 0.05, FS5, 0.35)), (0.05, 0.5, chime(d - 0.05, D6, 0.35))), 0.5, 0.25)


@sound("menu", 1.5, 4)
def welcome(d):
    """The welcome-back card: warm, like opening a door at home."""
    return room(mix(d, *((0.11 * i, 0.7, chime(d - 0.11 * i, f, 0.5, 0.6)) for i, f in enumerate((D5, FS5, A5, D6))), (0.45, 0.35, coins(0.8))), 0.8, 0.3)


@sound("menu", 1.7, 5)
def reward(d):
    """The boss's own weapon is yours."""
    return room(mix(d, (0, 0.6, blade(d, 1470, 0.5)), (0, 0.6, boom(0.5, 290, 110, 0.1)), *((0.1 + 0.09 * i, 0.6, chime(d - 0.1 - 0.09 * i, f, 0.6)) for i, f in enumerate((D5, A5, D6, FS6, A6))),
                    (0.5, 0.35, sparkle(d - 0.5, 26, HIGH))), 0.9, 0.3)


# ------------------------------------------------------------ the world

@sound("world", 2.2)
def gate_open(d):
    t = times(d)
    grind = air(d, [(0, 320), (0.5, 480), (1, 300)], 0.7) * (0.65 + 0.35 * np.sin(2 * np.pi * 13 * t + 2 * np.sin(5 * t)))
    creak = growl(1.3, 210, 330, 41) * swell(1.3, 0.4, 1)
    return room(mix(d, (0, 0.9, boom(0.6, 260, 95, 0.14, 4)), (0.05, 1.7, (grind * swell(d, 0.3, 0.7))[:-int(0.05 * SR)]), (0.15, 0.3, creak), (1.7, 0.9, boom(0.5, 240, 88, 0.12, 4)),
                    (0.5, 0.25, chime(d - 0.5, D5, 0.8) + chime(d - 0.5, A5, 0.8))), 0.9, 0.3)


@sound("world", 1.4, -1)
def gate_dissolve(d):
    """The veil between two regions falls apart."""
    return room(mix(d, (0, 0.7, boom(0.5, 300, 110, 0.12)), (0, 1.1, air(d, [(0, 5000), (1, 1400)], 0.7) * decay(d, 0.35, 0.02)), (0, 0.8, sparkle(d, 50, HIGH, lambda u: u ** 1.6 * 0.8))), 0.9, 0.3)


@sound("world", 1.6, -2)
def rare_spawn(d):
    return room(mix(d, (0, 0.8, air(1, [(0, 700), (1, 4200)], 0.5) * swell(1, 0.45, 1.5)), *((0.12 * i, 0.55, chime(d - 0.12 * i, f, 0.6)) for i, f in enumerate((A5, B5, D6, FS6))),
                    (0.4, 0.4, sparkle(d - 0.4, 26, HIGH))), 1, 0.35)


@sound("world", 3.0)
def boss_bell(d):
    """One stroke; the game plays it three times."""
    x = bronze(d, D4, 1.3) * (1 + 0.18 * np.sin(2 * np.pi * 2.3 * times(d)))
    return room(mix(d, (0, 1, x), (0, 0.5, boom(0.4, 250, 120, 0.07)), (0, 0.25, crack(0.05, 500, 5000, 0.01))), 1.2, 0.25)


@sound("world", 2.8)
def thunder(d):
    t = times(d)
    split = grains(0.5, 26, lambda u: crack(0.14, 350, 9000, 0.022) * rng.uniform(0.3, 1), lambda u: u ** 1.5)
    slow = np.interp(t, np.linspace(0, d, 24), rng.uniform(0.35, 1, 24))
    return room(mix(d, (0, 1.1, split), (0, 0.9, boom(0.9, 260, 78, 0.24, 5)), (0.08, 2.4, (air(d, [(0, 520), (0.4, 260), (1, 190)], 0.8) * slow * decay(d, 0.85, 0.05))[:-int(0.08 * SR)])), 1.2, 0.3)


@sound("world", 2.0)
def boss_rise(d):
    return room(mix(d, (0, 1.5, air(d, [(0, 230), (1, 620)], 0.8) * swell(d, 0.8, 1)), (0, 0.6, growl(d, 80, 145, 19) * swell(d, 0.85, 1.3)),
                    (0, 0.7, grains(d, 60, lambda u: crack(0.05, 250, 2500, 0.012) * rng.uniform(0.2, 1), lambda u: u * 0.9))), 0.9, 0.25)


@sound("world", 2.0, 2)
def boss_land(d):
    return room(mix(d, (0, 0.7, crack(0.3, 250, 5000, 0.06)), (0, 1.2, boom(1.2, 230, 96, 0.34, 6)), (0.1, 0.9, growl(1.7, 190, 95, 24) * swell(1.7, 0.2, 1)),
                    (0.05, 1, air(d - 0.05, [(0, 800), (1, 240)], 0.9) * decay(d - 0.05, 0.4))), 1.2, 0.3)


@sound("world", 0.8, -3)
def boss_flame(d):
    """A tail flame goes out."""
    return mix(d, (0, 1.2, air(d, [(0, 2600), (1, 500)], 0.7) * decay(d, 0.16, 0.01)), (0, 0.6, fire(d, 60) * decay(d, 0.2)), (0, 0.4, np.sin(glide(0.4, 900, 260)) * swell(0.4, 0.1, 1)))


@sound("world", 0.9, -1)
def boss_hit(d):
    return room(mix(d, (0, 0.8, crack(0.15, 600, 9000, 0.03)), (0, 0.9, boom(0.6, 300, 105, 0.13, 4)), (0, 0.4, blade(d, 1500, 0.2))), 0.5, 0.2)


@sound("world", 1.3, 1)
def boss_hit_perfect(d):
    return room(mix(d, (0, 0.9, crack(0.2, 500, 11000, 0.04)), (0, 1.1, boom(0.8, 290, 82, 0.22, 5)), (0, 0.5, blade(d, 1300, 0.35)), (0.04, 0.5, sum(chime(d - 0.04, f, 0.4) for f in (D5, A5, D6)))), 0.7, 0.25)


@sound("world", 1.4)
def boss_dying(d):
    x = sum(np.sin(glide(d, f, f * 3, 1.6)) for f in (D4, A4, D5)) * 0.3
    return room(mix(d, (0, 0.8, growl(d, 170, 90, 28) * swell(d, 0.25, 0.9)), (0, 0.6, x * swell(d, 0.92, 1.6)), (0, 1.1, air(d, [(0, 500), (1, 4500)], 0.6) * swell(d, 0.92, 1.8))), 0.6, 0.25)


@sound("world", 3.0, 2)
def boss_fall(d):
    return room(mix(d, (0, 0.8, crack(0.4, 350, 10000, 0.08)), (0, 1.3, boom(1.4, 230, 70, 0.42, 6)), (0.03, 1.1, air(d - 0.03, [(0, 1800), (1, 300)], 1) * decay(d - 0.03, 0.6)),
                    *((0.15 + 0.1 * i, 0.4, chime(d - 0.15 - 0.1 * i, f, 1)) for i, f in enumerate((D5, FS5, A5, D6, FS6))), (0.5, 0.4, sparkle(d - 0.5, 60, HIGH))), 1.6, 0.35)


@sound("world", 1.6, -3)
def boss_leave(d):
    return room(mix(d, (0, 1.3, air(d, [(0, 1800), (1, 350)], 0.7) * swell(d, 0.25, 1.2)), (0, 0.3, growl(d, 130, 75, 17) * swell(d, 0.3, 1.3))), 1, 0.3)


@sound("world", 0.13, -9)
def step_small(d):
    return mix(d, (0, 0.8, boom(d, 330, 190, 0.022, 2)), (0, 0.8, crack(0.05, 400, 3500, 0.009)))


@sound("world", 0.28, -5)
def step_big(d):
    return mix(d, (0, 1, boom(d, 260, 120, 0.05, 3)), (0, 0.4, crack(0.12, 250, 2600, 0.02)))


@sound("world", 0.8, -1)
def step_giant(d):
    return room(mix(d, (0, 1.1, boom(d, 250, 92, 0.16, 5)), (0, 0.4, crack(0.2, 200, 2200, 0.04)),
                    (0.04, 0.4, grains(d - 0.04, 24, lambda u: crack(0.03, 500, 3500, 0.007) * rng.uniform(0.2, 1), lambda u: u ** 1.5 * 0.7, lambda u: 1 - u))), 0.5, 0.2)


@sound("world", 0.8, -3)
def travel(d):
    return room(mix(d, (0, 1.1, air(d, [(0, 600), (0.5, 3600), (1, 1500)], 0.6) * swell(d, 0.45, 1.4)), (0.3, 0.5, chime(d - 0.3, A5, 0.2) + chime(d - 0.3, D6, 0.2))), 0.5, 0.3)


# ------------------------------------------------------------ spare: the water and heaven weapons, their gates, two world bosses

@sound("spare", 1.0)
def trident_windup(d):
    return mix(d, (0, 0.9, bubbles(d, 34) * np.linspace(0.3, 1, int(d * SR))), (0, 1.1, air(d, [(0, 350), (1, 1300)], 0.6) * swell(d, 0.88, 1.4)), (0.6, 0.3, blade(d - 0.6, 1700, 0.18)))


@sound("spare", 0.7)
def trident_swing(d):
    return mix(d, (0, 1.6, air(d, [(0, 600), (0.35, 2300), (1, 700)], 0.8) * swell(d, 0.25, 1.3)), (0.05, 0.5, bubbles(d - 0.05, 18, 500, 1900)))


@sound("spare", 1.4, 1)
def trident_impact(d):
    splash = air(d, [(0, 2600), (0.3, 1500), (1, 600)], 1.1) * decay(d, 0.3, 0.006)
    return room(mix(d, (0, 0.5, crack(0.2, 600, 9000, 0.03)), (0, 1, boom(0.8, 290, 88, 0.2, 4)), (0.01, 1.5, splash[:-441]), (0.12, 0.5, bubbles(d - 0.12, 30, 400, 1700)), (0, 0.35, blade(d, 1400, 0.3))), 0.7, 0.25)


@sound("spare", 1.0)
def anchor_windup(d):
    link = lambda u: partials(0.12, rng.uniform(650, 1150), [(1, 1, 0.03), (1.57, 0.8, 0.025), (2.8, 0.5, 0.015), (4.3, 0.3, 0.01)]) * rng.uniform(0.5, 1)
    return mix(d, (0, 0.8, grains(d, 13, link, lambda u: u * 0.85)), (0, 0.9, air(d, [(0, 240), (1, 520)], 0.6) * swell(d, 0.9, 1.4)))


@sound("spare", 0.7)
def anchor_swing(d):
    return mix(d, (0, 1.7, air(d, [(0, 320), (0.5, 1150), (1, 480)], 0.7) * swell(d, 0.45, 1.3)), (0, 0.35, growl(d, 95, 150, 16) * swell(d, 0.5, 1.2)))


@sound("spare", 2.0, 2)
def anchor_impact(d):
    return room(mix(d, (0, 0.6, crack(0.2, 300, 5000, 0.04)), (0, 1.2, boom(1.1, 240, 74, 0.32, 6)), (0, 0.9, bronze(d, 196, 0.7)), (0.05, 1.1, air(d - 0.05, [(0, 1500), (1, 350)], 1) * decay(d - 0.05, 0.4)),
                    (0.3, 0.35, bubbles(d - 0.3, 40, 300, 1200))), 1.1, 0.3)


@sound("spare", 1.0)
def fan_windup(d):
    beat = np.sin(np.pi * np.cumsum(np.interp(times(d) / d, [0, 1], [3, 7])) / SR) ** 2
    return room(mix(d, (0, 1.2, air(d, [(0, 900), (1, 2100)], 0.5) * beat * swell(d, 0.85, 0.8)), (0.1, 0.4, sparkle(d - 0.1, 12, HIGH[:5]))), 0.6, 0.3)


@sound("spare", 0.9)
def fan_swing(d):
    whistle = np.sin(glide(d, 700, 1250, 0.6) + 1.5 * np.sin(2 * np.pi * 6 * times(d))) * swell(d, 0.35, 1.6)
    return mix(d, (0, 1.8, air(d, [(0, 700), (0.35, 2000), (1, 900)], 0.9) * swell(d, 0.3, 1.2)), (0, 0.22, whistle))


@sound("spare", 1.5, 1)
def fan_impact(d):
    return room(mix(d, (0, 0.8, boom(0.6, 310, 105, 0.14)), (0, 1.7, air(d, [(0, 3400), (1, 700)], 0.9) * decay(d, 0.34, 0.006)), (0.02, 0.5, sum(chime(d - 0.02, f, 0.6) for f in (A5, D6, FS6)) * 0.7)), 0.9, 0.35)


@sound("spare", 1.1)
def bow_windup(d):
    creak = grains(d, 40, lambda u: partials(0.03, 380 + 500 * u, [(1, 1, 0.006), (2.3, 0.5, 0.004)]) * rng.uniform(0.3, 0.8), lambda u: u * 0.8)
    x = sum(np.sin(glide(d, f, f * 2)) for f in (A4, A4 * 1.008, E5)) * 0.3
    return mix(d, (0, 0.6, creak), (0, 0.6, x * swell(d, 0.93, 1.8)), (0.2, 0.35, sparkle(d - 0.2, 16, HIGH)))


@sound("spare", 0.7)
def bow_swing(d):
    string = partials(d, 196, [(k, 1 / k ** 0.8, 0.14 / k ** 0.4) for k in range(1, 14)])
    return mix(d, (0, 0.6, string), (0, 0.4, crack(0.03, 900, 8000, 0.006)), (0.02, 1.3, air(d - 0.02, [(0, 1500), (0.4, 5200), (1, 2400)], 0.4) * swell(d - 0.02, 0.2, 1.4)),
               (0.02, 0.25, np.sin(glide(d - 0.02, 2600, 1200)) * swell(d - 0.02, 0.1, 1.6)))


@sound("spare", 1.8, 1)
def bow_impact(d):
    return room(mix(d, (0, 0.8, crack(0.2, 1200, 13000, 0.03)), (0, 1, boom(0.8, 300, 88, 0.2, 4)), (0, 0.5, sum(chime(d, f, 0.8) for f in (D5, A5, D6, FS6)) * 0.6), (0.05, 0.6, sparkle(d - 0.05, 60, HIGH, lambda u: u ** 1.5 * 0.8))), 1.1, 0.35)


@sound("spare", 2.4)
def gate_water(d):
    return room(mix(d, (0, 0.9, boom(0.6, 250, 90, 0.14, 4)), (0, 1.5, air(d, [(0, 400), (0.4, 1500), (1, 600)], 0.9) * swell(d, 0.35, 0.9)), (0.2, 0.7, bubbles(d - 0.2, 70, 300, 1500)),
                    (0.5, 0.3, chime(d - 0.5, D5, 0.9, 0.5) + chime(d - 0.5, A5, 0.9, 0.5))), 1.2, 0.35)


@sound("spare", 2.6)
def gate_heaven(d):
    t = times(d)
    choir = sum(sum(np.sin(k * 2 * np.pi * f * t + 0.5 * np.sin(2 * np.pi * 5 * t + f)) * a for k, a in ((1, 1), (2, 0.5), (3, 0.25))) for f in (D4, A4, D5, FS5)) * 0.12
    return room(mix(d, (0, 0.9, choir * swell(d, 0.45, 0.9)), (0, 0.6, boom(0.5, 290, 110, 0.1)), (0.1, 0.45, sparkle(d - 0.1, 60, HIGH, lambda u: u * 0.8)), (0, 0.7, air(d, [(0, 1200), (1, 4200)], 0.6) * swell(d, 0.5, 1.2))), 1.4, 0.4)


@sound("spare", 1.6)
def phoenix_cry(d):
    p = 2 * np.pi * np.cumsum(np.interp(times(d) / d, [0, 0.12, 0.45, 1], [700, 1650, 1450, 620])) / SR + 1.6 * np.sin(2 * np.pi * 9 * times(d))
    return room(mix(d, (0, 0.6, sum(np.sin(k * p) / k ** 1.1 for k in range(1, 8)) * swell(d, 0.2, 0.9)), (0, 0.6, fire(d, 60) * swell(d, 0.4, 1))), 1.1, 0.4)


@sound("spare", 1.0, 1)
def thunder_drum(d):
    skin = partials(d, 185, [(1, 0.6, 0.22), (1.59, 1, 0.16), (2.14, 0.9, 0.13), (2.65, 0.7, 0.1), (3.6, 0.5, 0.06)])
    return room(mix(d, (0, 1, skin), (0, 0.8, boom(0.7, 270, 100, 0.13, 4)), (0, 0.4, crack(0.06, 400, 5000, 0.012)), (0.02, 0.35, bolt(0.5, 900, 0.1))), 0.8, 0.25)


# ------------------------------------------------------------ finishing, measuring, writing

def k_weight(x):
    """Roughly how loud the ear takes each pitch to be (the shape broadcast loudness meters use)."""
    return spectrum(x, lambda w: (1 / np.sqrt(1 + (60 / np.maximum(w, 1e-3)) ** 4)) * (1 + 0.585 / (1 + (1500 / np.maximum(w, 1e-3)) ** 4)))


def loudest(x, window=0.1):
    """The loudest stretch in dB. Whole-file averages would make short and long sounds impossible to compare."""
    n = int(window * SR)
    p = np.concatenate([[0], np.cumsum(k_weight(np.pad(x, (n, n))) ** 2)])
    return 10 * np.log10(np.max(p[n:] - p[:-n]) / n + 1e-12)


def limit(x, ceiling):
    """Turns peaks down smoothly over a few milliseconds instead of cutting them off."""
    n = int(0.003 * SR)
    over = np.maximum(1, np.abs(x) / ceiling)
    held = np.max(np.lib.stride_tricks.sliding_window_view(np.pad(over, n, constant_values=1), 2 * n + 1), axis=1)
    kernel = np.hanning(2 * n + 1)
    return x / np.maximum(np.convolve(np.pad(held, n, mode="edge"), kernel / kernel.sum(), "valid"), 1)


def render(name):
    global rng
    group, seconds, offset, recipe = SOUNDS[name]
    rng = np.random.default_rng(zlib.crc32(name.encode()))
    x = recipe(seconds)
    # Phones play nothing down there, and it would only eat the room the audible part needs.
    x = highpass(x, 130, 3)
    first = int(np.argmax(np.abs(x) > 0.004 * np.max(np.abs(x))))
    x = x[max(0, first - 20):]
    head, tail = int(0.001 * SR), int(min(0.12, 0.25 * seconds) * SR)
    x[:head] *= np.linspace(0, 1, head)
    x[-tail:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, tail))
    target = LEVEL[group] + offset
    for _ in range(4):
        x = limit(x * 10 ** ((target - loudest(x)) / 20), PEAK)
    return x


def save_wav(path, x):
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes((np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes())


def save_ogg(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).round().astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "libvorbis", "-q:a", "6",
                    "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact", str(path)], input=pcm, check=True)


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").astype(float)


def measure(name):
    """Reads the finished file back, so this is what a player would get."""
    x = load(OUT / f"{name}.ogg")
    group, _, offset, _ = SOUNDS[name]
    top = np.max(np.abs(x))
    power = np.abs(np.fft.rfft(k_weight(x))) ** 2
    w = np.fft.rfftfreq(len(x), 1 / SR)
    total = power.sum()
    m = {
        "length": len(x) / SR, "peak": 20 * np.log10(top), "loud": loudest(x), "want": LEVEL[group] + offset,
        "wait": 1000 * int(np.argmax(np.abs(x) > 0.02 * top)) / SR, "low": 100 * power[w < 150].sum() / total,
        "mid": 100 * power[(w >= 300) & (w < 5000)].sum() / total, "centre": np.sqrt((power * w ** 2).sum() / total),
        "start": 20 * np.log10(np.max(np.abs(x[:3])) + 1e-9), "end": 20 * np.log10(np.max(np.abs(x[-20:])) + 1e-9), "dc": abs(np.mean(x)),
    }
    bad = []
    if m["peak"] > -0.2: bad.append("clips")
    if abs(m["loud"] - m["want"]) > 1.5: bad.append("level")
    if m["wait"] > 90: bad.append("late")
    if m["low"] > 12: bad.append("low")
    if m["mid"] < 40: bad.append("phone")
    if m["start"] > -34 or m["end"] > -50: bad.append("click")
    if m["dc"] > 0.002: bad.append("dc")
    return m, bad


def pictures(folder, names):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    folder.mkdir(parents=True, exist_ok=True)
    for group in LEVEL:
        members = [n for n in names if SOUNDS[n][0] == group]
        if not members:
            continue
        rows = -(-len(members) // 5)
        fig, axes = plt.subplots(rows, 5, figsize=(20, 3 * rows), squeeze=False)
        for ax in axes.flat:
            ax.axis("off")
        for ax, name in zip(axes.flat, members):
            ax.axis("on")
            x = load(OUT / f"{name}.ogg")
            ax.specgram(np.pad(x, (0, 1024)) + 1e-9, NFFT=1024, Fs=SR, noverlap=896, vmin=-140, vmax=-40, cmap="magma")
            ax.set_yscale("log")
            ax.set_ylim(80, 18000)
            wavebox = ax.twinx()
            wavebox.plot(np.arange(len(x)) / SR, x, color="white", lw=0.3, alpha=0.6)
            wavebox.set_ylim(-1, 5)
            wavebox.set_yticks([])
            ax.set_title(name, fontsize=10)
            ax.tick_params(labelsize=7)
        fig.tight_layout()
        fig.savefig(folder / f"{group}.png", dpi=70)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*")
    parser.add_argument("--pictures", type=Path)
    args = parser.parse_args()
    names = args.names or list(SOUNDS)
    OUT.mkdir(exist_ok=True)
    PREVIEW.mkdir(exist_ok=True)
    built = {}
    failed = 0
    print(f"{'sound':18}{'sec':>6}{'peak':>7}{'loud':>7}{'want':>6}{'wait':>6}{'<150':>6}{'mid%':>6}{'centre':>8}")
    for name in names:
        built[name] = render(name)
        save_ogg(OUT / f"{name}.ogg", built[name])
        m, bad = measure(name)
        failed += bool(bad)
        print(f"{name:18}{m['length']:6.2f}{m['peak']:7.1f}{m['loud']:7.1f}{m['want']:6.0f}{m['wait']:6.0f}{m['low']:6.1f}{m['mid']:6.0f}{m['centre']:8.0f}  {' '.join(bad)}")
    print(f"{len(names)} sounds, {failed} outside the limits")
    if not args.names:
        lines = []
        for group in LEVEL:
            row, at = [], 0.0
            lines.append(f"{group}.wav")
            for name in (n for n in names if SOUNDS[n][0] == group):
                lines.append(f"  {int(at // 60)}:{at % 60:04.1f}  {name}")
                row += [built[name], np.zeros(int(0.45 * SR))]
                at += len(built[name]) / SR + 0.45
            save_wav(PREVIEW / f"{group}.wav", np.concatenate(row))
        (PREVIEW / "contents.txt").write_text("\n".join(lines) + "\n")
    if args.pictures:
        pictures(args.pictures, names)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
