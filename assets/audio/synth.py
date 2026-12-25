"""Instruments and mixing for music.py. Everything is synthesised here: no samples, no downloads.

Every buffer is a ring as long as the loop: a note that rings past the end goes on at the beginning, and filters and room
are circular too. That is what makes the loops seamless, so nothing here may use an ordinary (non-circular) filter on a mix.
"""
import zlib
from functools import lru_cache

import numpy as np

SR = 44100
TAU = 2 * np.pi


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def seeded(*key):
    return np.random.default_rng(zlib.crc32(repr(key).encode()))


def shape(x, curve):
    """Circular filter: `curve` maps frequencies in Hz to a gain (or a complex response)."""
    n = x.shape[-1]
    return np.fft.irfft(np.fft.rfft(x) * curve(np.fft.rfftfreq(n, 1 / SR)), n)


def lowpass(f0, order=2):
    return lambda f: 1 / np.sqrt(1 + (f / f0) ** (2 * order))


def highpass(f0, order=2):
    return lambda f: 1 - 1 / np.sqrt(1 + (f / f0) ** (2 * order))


def bandpass(lo, hi):
    return lambda f: lowpass(hi)(f) * highpass(lo)(f)


def fades(x, attack, release):
    a, r = max(2, int(attack * SR)), max(2, int(release * SR))
    x[:a] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(a) / a)
    x[-r:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(r) / r)
    return x


# Pitched instruments: f(midi, seconds, ...) -> mono array

@lru_cache(None)
def pluck(midi, seconds, bright=0.55, decay=1.0, bend=0.0):
    """Karplus-Strong string (koto, guzheng). The string has a whole number of samples and is then resampled onto the
    exact pitch. `bend` starts the note that many semitones low, like a hand pressing the string."""
    f = hz(midi)
    over = 2
    length = max(8, int(round(over * SR / f - 0.5)))
    made = over * SR / (length + 0.5)
    n = int(seconds * over * SR * 1.1) + 2 * length
    rng = seeded("pluck", midi, bright)
    burst = rng.uniform(-1, 1, length + 1)
    # a low string gets a duller burst, a pluck near the end of the string removes every seventh partial
    k = np.fft.rfftfreq(length + 1) * (length + 1)
    burst = np.fft.irfft(np.fft.rfft(burst) / (1 + (k / (4 + 26 * bright)) ** 2) * (0.25 + np.abs(np.sin(np.pi * k / 7))), length + 1)
    burst -= burst.mean()
    loss = 10 ** (-3 / (f * decay * (2.6 - min(1.7, midi / 60))))
    y = np.zeros(n + length)
    y[: length + 1] = burst
    at = length + 1
    while at < n:
        end = min(at + length - 1, n)
        y[at:end] = loss * 0.5 * (y[at - length:end - length] + y[at - length - 1:end - length - 1])
        at = end
    m = int(seconds * SR)
    t = np.arange(m) / SR
    speed = f / made * over * 2 ** (-bend * np.exp(-t / 0.05) / 12)
    y = np.interp(np.cumsum(speed) - speed[0], np.arange(len(y)), y)
    y = fades(y, 0.001, min(0.25, seconds / 3))
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


@lru_cache(None)
def flute(midi, seconds, breath=1.0, scoop=0.6):
    """Bamboo flute: few overtones, breath that follows the note, a small slide into it and vibrato that comes late."""
    m = int((seconds + 0.18) * SR)
    t = np.arange(m) / SR
    vib = 0.22 * np.clip((t - 0.3) / 0.5, 0, 1) * np.sin(TAU * 5.1 * t)
    phase = TAU * np.cumsum(hz(midi) * 2 ** ((vib - scoop * np.exp(-t / 0.035)) / 12)) / SR
    level = (1 - np.exp(-t / 0.045)) * (0.86 + 0.14 * np.sin(TAU * 5.1 * t + 0.7) * np.clip((t - 0.3) / 0.5, 0, 1))
    y = np.zeros(m)
    for k, a in enumerate((1, 0.42, 0.26, 0.08, 0.05), 1):
        if hz(midi) * k < 12000:
            y += a * level ** (0.6 + 0.4 * k) * np.sin(k * phase + k)
    noise = seeded("flute", midi, seconds).normal(0, 1, m)
    f = hz(midi)
    air = shape(noise, lambda q: np.exp(-((np.log2(np.maximum(q, 1) / (2 * f))) ** 2) * 1.6))
    chiff = shape(noise[::-1], bandpass(1800, 6500)) * np.exp(-t / 0.03)
    y += breath * (0.10 * air / air.std() * level + 0.10 * chiff / chiff.std())
    return fades(y, 0.012, 0.17).astype(np.float32)


@lru_cache(None)
def pad(midi, seconds, colour=900.0, attack=0.8, vowel=False):
    """Soft strings, or with `vowel` a far choir singing 'ah'."""
    release = min(1.6, attack * 1.6)
    m = int((seconds + release) * SR)
    t = np.arange(m) / SR
    rng = seeded("pad", midi, vowel)
    y = np.zeros(m)
    for cents in (-7, 0, 6):
        f = hz(midi) * 2 ** (cents / 1200)
        drift = TAU * f * t + 0.6 * np.sin(TAU * rng.uniform(0.15, 0.4) * t + rng.uniform(0, 6)) + (1.2 if vowel else 0) * np.sin(TAU * rng.uniform(4.6, 5.4) * t)
        for k in range(1, 25):
            q = f * k
            if q > 7000:
                break
            a = k ** -1.1 / (1 + (q / colour) ** 2)
            if vowel:
                a = k ** -0.7 * (0.05 + sum(g * np.exp(-((q - c) / w) ** 2) for c, w, g in ((750, 180, 1), (1150, 200, 0.7), (2800, 400, 0.22))))
            y += a * np.sin(k * drift + rng.uniform(0, TAU))
    return fades(y, attack, release).astype(np.float32)


@lru_cache(None)
def bow(midi, seconds, bite=1.0):
    """Short, hard string stroke for ostinatos."""
    m = int((seconds + 0.12) * SR)
    t = np.arange(m) / SR
    y = np.zeros(m)
    for cents in (-9, 0, 8):
        f = hz(midi) * 2 ** (cents / 1200)
        for k in range(1, 40):
            if f * k > 9000:
                break
            y += np.sin(TAU * f * k * t + k * k + cents) * k ** -0.9 * np.exp(-t * (1.5 + 0.35 * k / bite))
    return fades(y, 0.006, 0.11).astype(np.float32)


@lru_cache(None)
def horn(midi, seconds, power=1.0):
    """War horn: the louder it blows, the brighter it gets."""
    m = int((seconds + 0.2) * SR)
    t = np.arange(m) / SR
    blow = (1 - np.exp(-t / 0.05)) * (0.8 + 0.2 * np.minimum(1, t / 0.5))
    vib = 0.08 * np.clip(t - 0.35, 0, 1) * np.sin(TAU * 4.7 * t)
    y = np.zeros(m)
    for cents in (-5, 5):
        phase = TAU * np.cumsum(hz(midi + cents / 100) * 2 ** ((vib - 0.5 * np.exp(-t / 0.03)) / 12)) / SR
        for k in range(1, 22):
            q = hz(midi) * k
            if q > 8000:
                break
            y += k ** -0.55 * np.exp(-q / (900 + 900 * power)) * blow ** (1 + 0.25 * k) * np.sin(k * phase + 0.4 * k)
    return fades(y, 0.015, 0.18).astype(np.float32)


@lru_cache(None)
def bell(midi, seconds, metal=1.0):
    m = int(seconds * SR)
    t = np.arange(m) / SR
    y = np.zeros(m)
    for ratio, a, life in ((1, 1, 1), (2.0, 0.55, 0.7), (3.01, 0.3 * metal, 0.45), (4.17, 0.22 * metal, 0.3), (5.43, 0.16 * metal, 0.2), (0.5, 0.2, 1.1)):
        if hz(midi) * ratio < 14000:
            y += a * np.sin(TAU * hz(midi) * ratio * t) * np.exp(-t / (life * seconds * 0.24))
    return fades(y, 0.002, seconds * 0.3).astype(np.float32)


# Drums: f(variant) -> mono array. Four variants each, so that a roll never sounds like one recording.

@lru_cache(None)
def odaiko(variant=0, size=1.0):
    """The big one. Phones can't play its 60 Hz, so the skin's upper modes and a driven body carry it there."""
    rng = seeded("odaiko", variant, size)
    m = int(1.5 * SR)
    t = np.arange(m) / SR
    f = 62 / size * rng.uniform(0.98, 1.02)
    y = np.zeros(m)
    for ratio, a, life in ((1, 1.0, 0.42), (1.59, 0.62, 0.24), (2.14, 0.5, 0.17), (2.65, 0.36, 0.13), (3.6, 0.3, 0.09), (5.1, 0.2, 0.06)):
        glide = f * ratio * (t + 0.022 * (1 - np.exp(-t / 0.035)))
        y += a * rng.uniform(0.85, 1.15) * np.sin(TAU * glide) * np.exp(-t / life)
    skin = shape(rng.normal(0, 1, m), bandpass(180, 1500))
    stick = shape(rng.normal(0, 1, m), bandpass(1500, 5000))
    y = np.tanh(1.9 * y) + 0.55 * skin / skin.std() * np.exp(-t / 0.03) * 0.5 + 0.12 * stick / stick.std() * np.exp(-t / 0.007)
    return fades(y, 0.0008, 0.3).astype(np.float32)


@lru_cache(None)
def nagado(variant=0):
    """Middle drum, for the running patterns."""
    rng = seeded("nagado", variant)
    m = int(0.7 * SR)
    t = np.arange(m) / SR
    f = 118 * rng.uniform(0.98, 1.02)
    y = np.zeros(m)
    for ratio, a, life in ((1, 1, 0.17), (1.59, 0.7, 0.11), (2.3, 0.5, 0.08), (3.2, 0.35, 0.05)):
        y += a * np.sin(TAU * f * ratio * (t + 0.012 * (1 - np.exp(-t / 0.02)))) * np.exp(-t / life)
    skin = shape(rng.normal(0, 1, m), bandpass(400, 3000))
    y = np.tanh(1.6 * y) + 0.3 * skin / skin.std() * np.exp(-t / 0.014)
    return fades(y, 0.0008, 0.15).astype(np.float32)


@lru_cache(None)
def shime(variant=0):
    """Small, tight drum."""
    rng = seeded("shime", variant)
    m = int(0.22 * SR)
    t = np.arange(m) / SR
    f = 410 * rng.uniform(0.985, 1.015)
    y = sum(a * np.sin(TAU * f * r * t) * np.exp(-t / life) for r, a, life in ((1, 1, 0.04), (1.6, 0.6, 0.028), (2.4, 0.4, 0.02)))
    skin = shape(rng.normal(0, 1, m), bandpass(1200, 7000))
    return fades(y + 0.35 * skin / skin.std() * np.exp(-t / 0.016), 0.0006, 0.06).astype(np.float32)


@lru_cache(None)
def wood(variant=0):
    rng = seeded("wood", variant)
    m = int(0.18 * SR)
    t = np.arange(m) / SR
    f = 880 * rng.uniform(0.99, 1.01)
    y = np.sin(TAU * f * t) * np.exp(-t / 0.022) + 0.6 * np.sin(TAU * f * 2.42 * t) * np.exp(-t / 0.012)
    return fades(y, 0.0006, 0.05).astype(np.float32)


@lru_cache(None)
def gong(variant=0, seconds=6.0):
    rng = seeded("gong", variant)
    m = int(seconds * SR)
    t = np.arange(m) / SR
    y = np.zeros(m)
    for _ in range(46):
        f = 90 * 2 ** rng.uniform(0, 5.2)
        bloom = 1 - np.exp(-t / (0.02 + 0.12 * min(1, f / 1500)))
        y += f ** -0.35 * bloom * np.sin(TAU * f * t + rng.uniform(0, 6)) * np.exp(-t / (seconds * 0.3 * (200 / f) ** 0.3))
    return fades(y / np.abs(y).max(), 0.002, seconds * 0.4).astype(np.float32)


@lru_cache(None)
def swell(seconds):
    """A cymbal that grows into the next bar."""
    m = int((seconds + 0.5) * SR)
    t = np.arange(m) / SR
    y = shape(seeded("swell", seconds).normal(0, 1, m), bandpass(2500, 9000))
    y *= np.where(t < seconds, (t / seconds) ** 2.6, np.exp(-(t - seconds) / 0.12))
    return fades(y / np.abs(y).max(), 0.01, 0.1).astype(np.float32)


# Mixing

@lru_cache(None)
def room(n, seconds, dark):
    """Stereo echo of a hall as long as the loop: noise that dies away, high notes first."""
    m = min(n, int(seconds * 1.6 * SR))
    t = np.arange(m) / SR
    out = np.zeros((2, n))
    for side in range(2):
        rng = seeded("room", side, seconds)
        for lo, hi, life in ((120, 500, 1.0), (500, 2000, 0.85), (2000, 7000, 0.5 / dark)):
            part = shape(rng.normal(0, 1, m), bandpass(lo, hi))
            out[side, :m] += part * 10 ** (-3 * t / (seconds * life))
        out[side, :m] *= 1 - np.exp(-np.maximum(t - 0.012, 0) / 0.01)
        for _ in range(7):
            out[side, int(rng.uniform(0.012, 0.07) * SR)] += rng.choice((-1, 1)) * 3
        out[side] /= np.sqrt((out[side] ** 2).sum())
    return np.fft.rfft(out)


def _k_weight(f):
    """The ear curve of ITU-R BS.1770, from the standard's own two filters."""
    z = np.exp(-1j * TAU * f / 48000)
    head = (1.53512485958697 - 2.69169618940638 * z + 1.19839281085285 * z ** 2) / (1 - 1.69065929318241 * z + 0.73248077421585 * z ** 2)
    low = (1 - 2 * z + z ** 2) / (1 - 1.99004745483398 * z + 0.99007225036621 * z ** 2)
    return head * low * (f < 20000)


def loudness(x):
    """Integrated loudness in LUFS, gated like the standard."""
    x = np.atleast_2d(x)
    w = (shape(x, _k_weight) ** 2).sum(0)
    if x.shape[0] == 1:
        w = w * 2
    step = int(0.1 * SR)
    b = w[: len(w) // step * step].reshape(-1, step).mean(1)
    b = np.convolve(np.concatenate([b, b[:3]]), np.ones(4) / 4, "valid")
    b = b[b > 10 ** ((-70 + 0.691) / 10)]
    if not len(b):
        return -120.0
    b = b[b > b.mean() / 10]
    return -0.691 + 10 * np.log10(b.mean())


def limit(x, ceiling):
    """Peak limiter on a ring: looks 3 ms ahead and lets go slowly, running twice round so that the end knows the start."""
    hop = 64
    n = x.shape[1]
    peaks = np.abs(x).max(0)
    pads = -n % hop
    blocks = np.pad(peaks, (0, pads)).reshape(-1, hop).max(1)
    want = np.minimum(1, ceiling / np.maximum(blocks, 1e-9))
    for shift in (-2, -1, 1, 2):
        want = np.minimum(want, np.roll(want, shift))
    back = 1 - np.exp(-hop / SR / 0.12)
    gain = np.empty_like(want)
    g = 1.0
    for _ in range(2):
        for i, w in enumerate(want.tolist()):
            g = w if w < g else g + (w - g) * back
            gain[i] = g
    gain = np.minimum(np.minimum(gain, np.roll(gain, -1)), np.roll(gain, -2))
    centres = (np.arange(len(gain)) + 0.5) * hop
    curve = np.interp(np.arange(n), centres, gain, period=n + pads)
    return np.clip(x * curve, -ceiling, ceiling)


class Mix:
    """One loop. Notes go into named stems; `render` sets each stem to its own loudness, so the balance is a number."""

    def __init__(self, beats, bpm):
        self.beat = int(round(SR * 60 / bpm / 60)) * 60
        self.n = self.beat * beats
        self.stems = {}
        self.notes = []

    def put(self, stem, at_beat, sound, gain=1.0, pan=0.0, midi=None, late=0.0):
        buf = self.stems.setdefault(stem, np.zeros((2, self.n), np.float32))
        at = int(at_beat * self.beat + late * SR) % self.n
        angle = (pan + 1) * np.pi / 4
        sides = np.array([[np.cos(angle)], [np.sin(angle)]], np.float32) * gain * 1.414
        done = 0
        while done < len(sound):
            size = min(self.n - at, len(sound) - done)
            buf[:, at:at + size] += sides * sound[done:done + size]
            done, at = done + size, 0
        if midi is not None:
            self.notes.append((stem, at_beat, midi))

    def render(self, balance, hall, shine=0.0, target=-16.0, ceiling=0.84):
        """balance: stem -> (loudness relative to the others in LU, share sent to the hall, low cut in Hz).
        shine: dB of extra treble, so that drums and strokes cut through a phone speaker."""
        missing = set(self.stems) ^ set(balance)
        if missing:
            raise ValueError(f"stems and balance differ: {missing}")
        dry, wet = np.zeros((2, self.n)), np.zeros((2, self.n))
        for name, (level, send, cut) in balance.items():
            x = shape(self.stems[name].astype(np.float64), highpass(cut))
            x *= 10 ** ((level - 20 - loudness(x)) / 20)
            dry += x
            wet += send * x
        x = dry + np.fft.irfft(np.fft.rfft(wet) * room(self.n, *hall), self.n)
        lift = 10 ** (shine / 20) - 1
        x = shape(x, lambda f: highpass(32, 3)(f) * (1 + lift * highpass(1800, 1)(f)))
        for _ in range(4):
            x *= 10 ** ((target - loudness(x)) / 20)
            x = limit(x, ceiling)
        return x
