"""Boss Hunt's music: original, composed here and played by the instruments in synth.py.

    nice -n 19 python3 assets/audio/music.py [track ...]     writes assets/audio/music/<track>.ogg and measures it
    nice -n 19 python3 assets/audio/music.py --check         only measures the files that are there

Every track is built on the same theme, written as steps of a five-note scale. Each place has its own scale, so the
theme sounds gentle in the village and dark in front of a boss, and is still recognisable.
"""
import os
import re
import subprocess
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np

import synth as s

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music")
D = 62

# The theme. "step:beats", steps 5 to 9 are the next octave, r is a rest.
THEME = "0:1.5 3:.5 4:1 3:1 | 2:1.5 1:.5 2:2"
CLIMB = "0:1.5 3:.5 4:1 5:1 | 6:1.5 5:.5 3:2"
TURN = "4:1.5 3:.5 2:1 3:1 | 1:1.5 2:.5 1:1 -1:1"
HOME = "2:1 3:1 1:1 -1:1 | 0:3 r:1"
HIGH = "5:1.5 8:.5 9:1 8:1 | 7:1.5 6:.5 7:2"
FALL = "7:1 6:1 5:1 4:1 | 3:1.5 4:.5 3:2"
RUN = "3:.5 4:.5 5:.5 4:.5 3:1 2:1 | 1:.5 2:.5 3:.5 2:.5 1:2"
LAST = "4:.5 3:.5 2:.5 1:.5 2:1 1:1 | 0:4"

SCALES = {
    "yo": (0, 2, 4, 7, 9),
    "road": (0, 2, 5, 7, 9),
    "dark": (0, 2, 3, 7, 8),
    "storm": (0, 1, 5, 7, 8),
    "sea": (0, 4, 5, 7, 11),
}
CHORDS = {
    "D": (2, 6, 9), "Dsus": (2, 7, 9), "D5": (2, 9), "Dm": (2, 5, 9), "D1": (2,), "Dmaj7": (2, 6, 9, 1), "G": (7, 11, 2), "Gm": (7, 10, 2),
    "Gmaj7": (7, 11, 2, 6), "A": (9, 1, 4), "Asus": (9, 2, 4), "Am": (9, 0, 4), "Bm": (11, 2, 6), "Em": (4, 7, 11), "Em7": (4, 7, 11, 2),
    "F#m": (6, 9, 1), "C": (0, 4, 7), "F": (5, 9, 0), "Bb": (10, 2, 5), "Eb": (3, 7, 10), "A5": (9, 4), "Bb5": (10, 5), "Gsus": (7, 0, 2),
}


def note(scale, step, root=D):
    return root + 12 * (step // 5) + SCALES[scale][step % 5]


def voice(chord, low, count):
    """The chord's notes upwards from `low`."""
    found = [m for m in range(low, low + 40) if m % 12 in CHORDS[chord]]
    return found[:count]


def read(phrase):
    at = 0.0
    for word in phrase.replace("|", " ").split():
        step, beats = word.split(":")
        if step != "r":
            yield at, int(step), float(beats)
        at += float(beats)


class Song:
    def __init__(self, bars, bpm, scale, chords):
        self.bars, self.bpm, self.scale = bars, bpm, scale
        self.chords = chords.split()
        if len(self.chords) != bars:
            raise ValueError(f"{len(self.chords)} chords for {bars} bars")
        self.mix = s.Mix(bars * 4, bpm)
        self.sec = self.mix.beat / s.SR
        self.rng = s.seeded("song", bpm)
        self.hits = 0
        self.sung = []

    def loose(self, amount=0.008):
        return float(np.clip(self.rng.normal(0, amount), -0.02, 0.02))

    def tune(self, bar, phrase, play, stem, root=D, gain=1.0, pan=0.0, stretch=1.0, legato=1.0, grace=False):
        """`play(midi, seconds)` makes the sound. A grace note leans in from the step above on long notes."""
        for at, step, beats in read(phrase):
            m = note(self.scale, step, root)
            beat = bar * 4 + at * stretch
            accent = 1.0 if at % 2 == 0 else 0.86
            self.sung.append((stem, beat, beats * stretch, m))
            if grace and beats >= 1.5:
                up = note(self.scale, step + 1, root)
                self.mix.put(stem, beat - 0.12, play(up, 0.13), gain * 0.5, pan, up)
            self.mix.put(stem, beat, play(m, round(beats * stretch * legato * self.sec, 3)), gain * accent, pan, m, self.loose() + 0.01)

    def pads(self, first, last, stem="pad", low=50, count=4, gain=1.0, **how):
        """Held chords; bars in a row with the same chord are held as one."""
        bar = first
        while bar < last:
            end = bar + 1
            while end < last and self.chords[end] == self.chords[bar]:
                end += 1
            for i, m in enumerate(voice(self.chords[bar], low, count)):
                self.mix.put(stem, bar * 4, s.pad(m, round((end - bar) * 4 * self.sec, 3), **how), gain, (-0.5, 0.4, -0.2, 0.6)[i % 4], m)
            bar = end

    def picks(self, first, last, patterns, stem="koto", low=50, count=5, gain=1.0, step=0.5, ring=2.4, pan=-0.25, bright=0.5):
        """Broken chords: each pattern is one bar, digits choose a chord note, '.' rests. Patterns take turns."""
        for bar in range(first, last):
            tones = voice(self.chords[bar], low, count)
            for i, c in enumerate(patterns[(bar - first) % len(patterns)]):
                if c != ".":
                    m = tones[int(c)]
                    g = gain * (1 if i % 4 == 0 else 0.74) * self.rng.uniform(0.88, 1.06)
                    self.mix.put(stem, bar * 4 + i * step, s.pluck(m, ring, bright), g, pan + 0.1 * int(c), m, self.loose() + 0.01)

    def bass(self, first, last, rhythm, play, stem="bass", low=38, gain=1.0):
        """`rhythm`: 'beat:beats' words, repeated every bar, on the chord's root."""
        for bar in range(first, last):
            root = CHORDS[self.chords[bar]][0]
            m = next(k for k in range(low, low + 12) if k % 12 == root)
            for word in rhythm.split():
                at, beats = map(float, word.split(":"))
                self.mix.put(stem, bar * 4 + at, play(m, round(beats * self.sec, 3)), gain * (1 if at == 0 else 0.8), 0, m)

    def drums(self, first, last, stem, drum, patterns, gain=1.0, pan=0.0, rise=0.0):
        """Sixteen letters a bar: X loud, x normal, o soft. `rise` lets the bars grow from that share to full."""
        for bar in range(first, last):
            pattern = patterns[(bar - first) % len(patterns)]
            for i, c in enumerate(pattern):
                if c != ".":
                    self.hits += 1
                    grow = 1 if not rise else rise + (1 - rise) * (bar - first + i / 16) / (last - first)
                    g = {"X": 1.0, "x": 0.62, "o": 0.34}[c] * grow * self.rng.uniform(0.92, 1.05) * gain
                    self.mix.put(stem, bar * 4 + i * 4 / len(pattern), drum(self.hits * 7 % 4), g, pan, late=abs(self.loose(0.004)))

    def sweep(self, beat, low, high, seconds, stem="koto", gain=0.5, down=False):
        """A run over the open strings."""
        steps = [note(self.scale, k, 50) for k in range(0, 25)]
        steps = [m for m in steps if low <= m <= high]
        for i, m in enumerate(reversed(steps) if down else steps):
            share = i / len(steps)
            self.mix.put(stem, beat, s.pluck(m, 2.0, 0.6), gain * (0.5 + 0.5 * share), -0.5 + share, m, late=seconds * share ** 0.85)


def koto(bright=0.55, ring=2.6, bend=0.0):
    return lambda m, sec: s.pluck(m, max(ring, sec) if sec > 0.2 else 0.3, bright, 1.0, bend)


def flute(breath=1.0):
    return lambda m, sec: s.flute(m, max(0.1, sec * 0.94), breath, 0.6 if sec > 0.2 else 0.1)


def village():
    # calm: strings alone, then the flute, a quiet rise, and home
    g = Song(24, 72, "yo", "D Bm G A D Bm Em7 Asus  D Bm G D Bm Em7 G Asus  G Asus D Bm G Em7 D Dsus")
    slow = ("0.2.3.4.", "0.2.4.3.", "0.1.3.2.", "0.2.3.1.")
    full = ("0.234.32", "0.213.43", "02.34.23", "0.24.321")
    g.picks(0, 8, slow, gain=0.8)
    g.picks(8, 16, full, gain=0.75)
    g.picks(16, 22, full, gain=0.85)
    g.picks(22, 24, ("0..2..3.", "0...2..."), gain=0.7)
    lead = koto(0.62, 3.2, 0.5)
    for bar, phrase in ((0, THEME), (2, TURN), (4, CLIMB), (6, HOME)):
        g.tune(bar, phrase, lead, "lead", D + 12, pan=0.2, grace=bar in (0, 4))
    for bar, phrase in ((8, THEME), (10, CLIMB), (12, FALL), (14, "2:1 3:1 4:1.5 3:.5 | 1:3 r:1"), (18, HIGH), (20, "6:1 5:1 4:1 3:1 | 1:1.5 2:.5 1:2"), (22, "0:4")):
        g.tune(bar, phrase, flute(), "flute", D + 12, pan=0.1, grace=bar in (8, 12, 18))
    for bar, phrase in ((9, "r:2 7:.5 6:.5 5:1"), (13, "r:2 5:.5 6:.5 7:1"), (16, "0:1 2:1 3:1 5:1 | 4:1 3:1 5:1 6:1"), (22, "5:1 3:1 2:1 0:1")):
        g.tune(bar, phrase, lead, "lead", D + 12, gain=0.7, pan=0.3)
    g.pads(0, 8, gain=0.55, colour=700)
    g.pads(8, 24, low=54, gain=0.9, colour=900)
    g.bass(4, 24, "0:4", lambda m, sec: s.pluck(m, 3.0, 0.35), low=38)
    for beat, step in ((0, 5), (30, 8), (32, 7), (46, 9), (64, 5), (68, 6), (72, 7), (76, 8), (88, 5), (92, 7)):
        m = note("yo", step, D + 12)
        g.mix.put("bell", beat, s.bell(m, 4.0, 0.6), 0.8, 0.5, m)
    g.drums(8, 22, "drum", s.odaiko, ("x...............", "o.......o......."), gain=0.6)
    g.sweep(63, 57, 86, 0.75, gain=0.35)
    return g, {"koto": (-4, 0.25, 70), "lead": (0, 0.35, 150), "flute": (0.5, 0.45, 250), "pad": (-9, 0.5, 130), "bass": (-9, 0.15, 45),
               "bell": (-13, 0.7, 400), "drum": (-15, 0.4, 45)}, (2.2, 1.4)


def road():
    # on foot: a light step in wood and small drums, the flute in front
    g = Song(32, 96, "road", "D G G G  D G Asus Asus  D D G D  Em G Asus D  G G D D  Em Em Asus Asus  D G Em Asus  G G Asus D")
    walk = ("0.23.243", "0.24.323", "02.3.42.", "0.34.231")
    g.picks(0, 16, walk, low=50, gain=0.8, ring=1.6, bright=0.6)
    g.picks(16, 24, ("0.2.4.2.", "0.3.4.3."), low=50, gain=0.8, ring=2.2)
    g.picks(24, 32, walk, low=55, gain=0.85, ring=1.6, bright=0.65)
    lead = koto(0.66, 2.0, 0.4)
    for bar, phrase in ((0, THEME), (2, "r:2 5:.5 4:.5 3:1 | 2:.5 1:.5 2:1 r:2"), (17, "r:2 7:.5 6:.5 5:1"), (19, "r:2 5:.5 6:.5 8:1"), (20, HIGH), (22, "8:1 7:1 6:1 5:1 | 6:.5 5:.5 4:.5 3:.5 1:2")):
        g.tune(bar, phrase, lead, "lead", D + 12, pan=0.25)
    for bar, phrase in ((4, THEME), (6, TURN), (8, CLIMB), (10, FALL), (12, RUN), (14, LAST), (16, "3:3 4:1 | 3:3 1:1"), (18, "0:3 1:1 | 3:4"), (24, HIGH), (26, FALL), (28, RUN), (30, LAST)):
        g.tune(bar, phrase, flute(), "flute", D + 12, pan=-0.05, grace=bar in (4, 8, 24))
    g.pads(4, 32, low=54, count=3, colour=850)
    g.bass(0, 16, "0:2 2:1.5 3.5:.5", lambda m, sec: s.pluck(m, 1.4, 0.4), low=38)
    g.bass(16, 22, "0:4", lambda m, sec: s.pluck(m, 2.4, 0.4), low=38)
    g.bass(22, 32, "0:1.5 1.5:.5 2:1.5 3.5:.5", lambda m, sec: s.pluck(m, 1.4, 0.4), low=38)
    g.drums(0, 16, "wood", s.wood, ("x...o..x..o.x...", "x...o..x..x.o.o."), pan=0.4)
    g.drums(22, 32, "wood", s.wood, ("x...o..x..o.x...", "x...o..x..x.o.o."), pan=0.4)
    g.drums(4, 16, "small", s.shime, ("..o...x...o...xo", "..o...x...o.o.x."), pan=-0.35)
    g.drums(20, 24, "small", s.shime, ("o.o.o.o.o.o.o.o.", "o.ooo.ooo.ooxxxx"), pan=-0.35, rise=0.3)
    g.drums(24, 32, "small", s.shime, ("..o.x.xo..o.x.o.", "..o.x.xo..ooxoxo"), pan=-0.35)
    g.drums(0, 16, "big", s.odaiko, ("x.........o.....",), gain=0.7)
    g.drums(23, 24, "big", s.odaiko, ("x.....o.x..xx.xx",), gain=0.8)
    g.drums(24, 32, "big", s.odaiko, ("X.....o...x.....", "X.....o...x...o."), gain=0.8)
    g.sweep(95, 57, 88, 0.55, gain=0.4)
    g.sweep(63, 57, 88, 0.6, gain=0.35, down=True)
    return g, {"koto": (-4, 0.2, 80), "lead": (0, 0.3, 150), "flute": (0.5, 0.35, 250), "pad": (-10, 0.4, 150), "bass": (-7, 0.1, 50),
               "wood": (-13, 0.25, 300), "small": (-12, 0.2, 200), "big": (-8, 0.3, 45)}, (1.6, 1.4)


def boss():
    # drums call, the strings hunt, the theme comes in the horns, a breath, then everything
    g = Song(48, 140, "dark",
             "D5 D5 D5 D5  Dm Dm Bb Dm  Dm Bb Bb A5  Dm Bb Gm A5  Bb A5 Dm A5  Dm Bb Gm A5  Dm A5 Dm A5  Gm Bb Gm A5"
             "  Dm Bb Dm A5  Gm A5 Bb Dm  Dm Bb A5 A5  D5 D5 D5 D5")
    big = ("X.....X...x.X...", "X.....X.x...X.x.", "X.....X...x.X...", "X.x...X.X.x.X.xx")
    mid = ("..x.xx..x.x..xx.", "..x.xx..x.xx.xx.", "..x.xx..x.x..xx.", "x.xxx.xxx.xxxxxx")
    tight = ("xooxooxoxooxooxo",)
    g.drums(0, 4, "big", s.odaiko, ("X.......X.......", "X.......X...x.x.", "X.....X...X.....", "X.X.X.X.XxXxXXXX"))
    g.drums(2, 4, "mid", s.nagado, ("x.o.x.o.x.o.x.o.", "xoxoxoxoxxxxxxxx"), pan=0.3, rise=0.4)
    g.drums(4, 20, "big", s.odaiko, big)
    g.drums(4, 20, "mid", s.nagado, mid, pan=0.3)
    g.drums(12, 20, "tight", s.shime, tight, pan=-0.4)
    g.drums(20, 28, "big", s.odaiko, ("X...............", "............x.x."), gain=0.8)
    g.drums(24, 28, "tight", s.shime, ("o...o...o...o...", "o.o.o.o.o.o.o.o."), pan=-0.4)
    g.drums(28, 32, "big", s.odaiko, ("X...X...X...X...", "X...X...X...X...", "X.X.X.X.X.X.X.X.", "XxXxXxXxXXXXX..."), rise=0.35)
    g.drums(28, 32, "tight", s.shime, ("xxxxxxxxxxxxxxxx",), pan=-0.4, rise=0.2)
    g.drums(32, 44, "big", s.odaiko, big)
    g.drums(32, 44, "mid", s.nagado, mid, pan=0.3)
    g.drums(32, 44, "tight", s.shime, ("XooxooXoxooXooxo",), pan=-0.4)
    g.drums(44, 48, "big", s.odaiko, ("X.....X.....X...", "X.....X.....X.x.", "X.......X.......", "X..............."))
    g.drums(44, 47, "mid", s.nagado, ("..x.x...x.x...x.", "..x.x...x.x...xx", "..o.o...o.o....."), pan=0.3)
    chop = ("0.0010.0.0010.2.", "0.0010.0.0012.1.")
    for a, b, gain in ((4, 20, 0.8), (28, 44, 1.0)):
        for bar in range(a, b):
            tones = voice(g.chords[bar], 50, 3)
            for i, c in enumerate(chop[bar % 2]):
                if c != ".":
                    m = tones[int(c)]
                    g.mix.put("chop", bar * 4 + i / 4, s.bow(m, 0.13), gain * (1 if i % 8 == 0 else 0.7), 0.35, m)
                    g.mix.put("chop", bar * 4 + i / 4, s.bow(m + 12, 0.13), gain * 0.4, -0.35, m + 12)
    blow = lambda m, sec: s.horn(m, sec * 0.92)
    for bar, phrase in ((8, THEME), (10, "4:1.5 3:.5 2:1 3:1 | 1:4"), (12, THEME), (14, CLIMB), (16, "4:1.5 3:.5 2:1 0:1 | 1:1.5 2:.5 1:2"), (18, "2:1 3:1 4:1 5:1 | 3:4"),
                        (32, HIGH), (34, FALL), (36, CLIMB), (38, "4:1.5 3:.5 2:1 3:1 | 0:4"), (40, HIGH), (42, "7:1 6:1 5:1 6:1 | 3:4")):
        g.tune(bar, phrase, blow, "horn", D - 12 if bar < 32 else D)
        if bar >= 32:
            g.tune(bar, phrase, blow, "horn", D - 12, gain=0.6)
    lead = koto(0.8, 1.4, 0.5)
    for bar, phrase in ((5, "r:2 8:.5 7:.5 5:1"), (7, "r:2 7:.5 6:.5 5:1"), (12, "5:.5 5:.5 8:.5 5:.5 9:.5 5:.5 8:.5 5:.5 | 7:.5 5:.5 7:.5 6:.5 7:1 r:1"),
                        (16, "9:.5 5:.5 9:.5 8:.5 7:.5 5:.5 5:.5 5:.5 | 6:.5 5:.5 6:.5 7:.5 6:1 r:1"),
                        (32, "5:.5 5:.5 8:.5 5:.5 9:.5 5:.5 8:.5 5:.5 | 7:.5 5:.5 7:.5 6:.5 7:.5 8:.5 9:.5 10:.5"),
                        (40, "10:.5 9:.5 8:.5 7:.5 9:.5 7:.5 8:.5 5:.5 | 7:.5 8:.5 9:.5 8:.5 7:.5 5:.5 4:.5 3:.5"), (44, "5:1.5 3:.5 2:2 | 0:4")):
        g.tune(bar, phrase, lead, "lead", D, pan=-0.2)
    for bar, phrase in ((20, THEME), (22, CLIMB), (24, FALL), (26, "2:1 3:1 1:1 2:1 | 3:4")):
        g.tune(bar, phrase, flute(1.4), "flute", D + 12, grace=True)
    g.pads(20, 32, low=50, colour=900, attack=0.4)
    g.pads(32, 44, low=57, count=3, colour=1400, attack=0.12, gain=0.9)
    g.bass(4, 20, "0:.9 1.5:.4 2:.9 3:.9", blow, low=33)
    g.bass(20, 28, "0:4", lambda m, sec: s.pluck(m, 2.4, 0.4), low=38)
    g.bass(32, 44, "0:.9 1.5:.4 2:.9 3:.9", blow, low=33)
    for bar in (0, 4, 32, 44):
        g.mix.put("metal", bar * 4, s.gong(), 1.0 if bar == 32 else 0.6, 0.2)
    for bar in (4, 12, 32):
        g.mix.put("metal", (bar - 1) * 4, s.swell(round(4 * g.sec, 3)), 0.7, -0.2)
    return g, {"big": (0, 0.22, 40), "mid": (-5, 0.2, 80), "tight": (-10, 0.15, 250), "chop": (-6, 0.18, 110), "horn": (-1, 0.3, 120), "lead": (-6, 0.25, 200),
               "flute": (-3, 0.45, 250), "pad": (-9, 0.4, 150), "bass": (-7, 0.08, 50), "metal": (-13, 0.3, 200)}, (1.7, 1.5), 5


def world():
    # the largest: the theme at half speed under a choir, giant drums, a held breath, and the whole army
    g = Song(48, 128, "storm",
             "D5 D1 Eb Gm Gm Eb D5 D5  Gm Gm D5 D5 Eb Eb D5 D5  D5 D1 Eb Gm Eb Eb D5 D5  D1 Eb Eb Gm  Eb Eb Gm D5"
             "  D5 D1 Eb Gm Eb Eb Gm Gm Gm Gm Eb Eb  D1 Eb D5 D5")
    giant = ("X.......X.....X.", "X.....X.X...x.x.", "X.......X.....X.", "X...X...X.X.XxXx")
    run = ("x.xxx.xxx.xxx.xx", "x.xxx.xxx.xxx.xx", "x.xxx.xxx.xxx.xx", "xxxxxxxxXxxxXxxx")
    g.drums(0, 8, "big", s.odaiko, ("X...............", "............x.X.", "X...............", "........X.x.X.X."))
    g.drums(8, 24, "big", s.odaiko, giant)
    g.drums(8, 24, "mid", s.nagado, run, pan=0.35, gain=0.9)
    g.drums(16, 24, "tight", s.shime, ("xoxoxoxoxoxoxoxo", "xoxoxoxoxoxoxxxx"), pan=-0.4)
    g.drums(24, 28, "big", s.odaiko, ("X...............", "................", "x...............", "............o.o."), gain=0.9)
    g.drums(28, 32, "big", s.odaiko, ("X.......X.......", "X...X...X...X...", "X.X.X.X.X.X.X.X.", "XXXXXXXXXXXX...."), rise=0.35)
    g.drums(28, 32, "mid", s.nagado, ("xxxxxxxxxxxxxxxx",), pan=0.35, rise=0.15)
    g.drums(32, 44, "big", s.odaiko, giant)
    g.drums(32, 44, "deep", lambda v: s.odaiko(v, 1.35), ("X.......X.......",))
    g.drums(32, 44, "mid", s.nagado, run, pan=0.35)
    g.drums(32, 44, "tight", s.shime, ("XoxoXoxoXoxoXoxo", "XoxoXoxoXoxoXxXx"), pan=-0.4)
    g.drums(44, 48, "big", s.odaiko, ("X.......X.......", "X.......X.......", "X...............", "........x...x..."))
    g.drums(0, 8, "deep", lambda v: s.odaiko(v, 1.35), ("X...............",))
    wave = ("0121012101210121", "0121012101212121")
    for a, b, gain in ((8, 24, 0.75), (30, 44, 1.0)):
        for bar in range(a, b):
            tones = voice(g.chords[bar], 50, 3)
            for i, c in enumerate(wave[bar % 2]):
                m = tones[int(c)]
                g.mix.put("chop", bar * 4 + i / 4, s.bow(m, 0.11), gain * (1 if i % 4 == 0 else 0.62), 0.4 if i % 2 else -0.4, m)
                if a == 30:
                    g.mix.put("chop", bar * 4 + i / 4, s.bow(m + 12, 0.11), gain * 0.35, -0.3, m + 12)
    blow = lambda m, sec: s.horn(m, sec * 0.94, 1.2)
    for bar, phrase in ((0, THEME), (4, "4:1.5 3:.5 1:1 2:1 | 0:4"), (8, "2:1.5 3:.5 4:1 2:1 | 3:4"), (12, "4:1.5 3:.5 1:1 4:1 | 3:4"), (16, HIGH), (20, "6:1 4:1 6:1 4:1 | 3:4"),
                        (32, HIGH), (36, "9:1.5 8:.5 6:1 9:1 | 7:4"), (40, "9:1 7:1 9:1 10:1 | 9:1.5 7:.5 6:2")):
        root = D - 24 if bar < 8 else D - 12
        g.tune(bar, phrase, blow, "horn", root, stretch=2)
        if bar >= 16:
            g.tune(bar, phrase, blow, "horn", root - 12, stretch=2, gain=0.6)
    lead = koto(0.85, 1.4, 0.5)
    for bar, phrase in ((10, "5:.5 5:.5 8:.5 5:.5 9:.5 5:.5 8:.5 5:.5 | 7:.5 5:.5 6:.5 5:.5 7:2"), (14, "8:.5 5:.5 9:.5 5:.5 8:.5 7:.5 6:.5 5:.5 | 3:2 r:2"),
                        (34, "7:.5 5:.5 9:.5 7:.5 10:.5 9:.5 7:.5 6:.5 | 7:.5 9:.5 10:.5 9:.5 7:2"), (38, "7:.5 8:.5 9:.5 8:.5 7:.5 5:.5 7:.5 8:.5 | 9:.5 8:.5 7:.5 5:.5 7:2"),
                        (44, THEME), (46, "0:4")):
        g.tune(bar, phrase, lead, "lead", D, pan=-0.2)
    g.tune(24, THEME, flute(1.5), "flute", D + 12, grace=True)
    g.tune(26, "4:1.5 3:.5 1:1 2:1 | 4:3 r:1", flute(1.5), "flute", D + 12, grace=True)
    g.pads(0, 8, "choir", low=50, count=3, attack=0.9, vowel=True, gain=0.8)
    g.pads(8, 24, "choir", low=57, count=3, attack=0.5, vowel=True, gain=0.8)
    g.pads(24, 32, "choir", low=57, count=4, attack=0.9, vowel=True, gain=0.6)
    g.pads(32, 48, "choir", low=62, count=4, attack=0.2, vowel=True)
    g.bass(8, 24, "0:1.8 2:.9 3:.9", blow, low=33)
    g.bass(28, 48, "0:1.8 2:.9 3:.9", blow, low=33)
    for bar, gain in ((0, 1), (8, 0.7), (16, 0.7), (24, 0.8), (32, 1.2), (40, 0.8), (44, 0.8)):
        g.mix.put("metal", bar * 4, s.gong(1, 8.0), gain, 0.2)
    for bar in (8, 16, 32):
        g.mix.put("metal", (bar - 2) * 4, s.swell(round(8 * g.sec, 3)), 0.8, -0.2)
    return g, {"big": (0, 0.28, 38), "deep": (-6, 0.3, 32), "mid": (-6, 0.2, 80), "tight": (-11, 0.15, 250), "chop": (-7, 0.2, 110), "horn": (-1, 0.32, 80),
               "lead": (-8, 0.3, 200), "flute": (-4, 0.5, 250), "choir": (-5, 0.45, 150), "bass": (-8, 0.08, 45), "metal": (-13, 0.35, 180)}, (2.4, 1.3), 5


def underwater():
    # slow light from above: bells, long pads, strings like drops
    g = Song(20, 66, "sea", "Dmaj7 Gmaj7 Dmaj7 Gmaj7 Dmaj7 F#m Gmaj7 D  Dmaj7 Gmaj7 Dmaj7 F#m  Gmaj7 D Gmaj7 A  Gmaj7 A D D")
    drops = ("0.2.4.3.", "0.3.1.4.", "02..43..", "0.4.2.3.")
    g.picks(0, 8, drops, low=57, gain=0.7, ring=3.0, bright=0.45)
    g.picks(8, 18, ("0.234.32", "02.34.23"), low=57, gain=0.75, ring=3.0, bright=0.45)
    g.picks(18, 20, ("0..2..3.", "0...3..."), low=57, gain=0.6, ring=3.0, bright=0.45)
    chime = lambda m, sec: s.bell(m, max(2.5, sec * 1.6), 0.5)
    for bar, phrase in ((0, THEME), (4, CLIMB), (6, "2:1 3:1 1:1 3:1 | 0:3 r:1"), (16, "5:1.5 3:.5 2:2 | 3:1 2:1 1:1 -1:1"), (18, "0:4")):
        g.tune(bar, phrase, chime, "bell", D + 12, pan=0.2)
    for bar, phrase in ((8, THEME), (10, CLIMB), (12, "7:1 6:1 5:1 6:1 | 3:4"), (14, "2:1.5 3:.5 1:1 5:1 | 4:1.5 3:.5 1:2")):
        g.tune(bar, phrase, flute(1.2), "flute", D + 12, grace=bar == 8)
    for bar in (9, 11, 13, 15):
        g.tune(bar, "r:2 8:.5 10:.5 8:1", chime, "bell", D + 12, gain=0.4, pan=-0.4)
    g.pads(0, 20, low=50, count=5, colour=750, attack=1.5)
    g.pads(8, 18, "choir", low=62, count=3, attack=1.5, vowel=True)
    g.bass(0, 20, "0:4", lambda m, sec: s.pluck(m, 3.6, 0.3), low=38)
    g.drums(8, 18, "drum", s.odaiko, ("x...............", "o.........o....."), gain=0.6)
    return g, {"koto": (-5, 0.5, 90), "bell": (-1, 0.6, 300), "flute": (0, 0.55, 250), "pad": (-6, 0.5, 120), "choir": (-11, 0.6, 250),
               "bass": (-9, 0.2, 45), "drum": (-14, 0.5, 45)}, (3.0, 1.6)


def heaven():
    # above the clouds: harps in runs, bells, flute and choir in open chords
    g = Song(24, 84, "yo", "D D G A Bm F#m G Asus  D A Bm F#m G D Em7 A  G A D Bm G A D D")
    harp = ("01234321", "02134213", "01243423", "01234234")
    g.picks(0, 8, harp, low=57, gain=0.7, ring=2.6, bright=0.7)
    g.picks(8, 22, harp, low=62, gain=0.75, ring=2.6, bright=0.7)
    g.picks(22, 24, ("0.2.3.4.", "0...4..."), low=57, gain=0.7, ring=2.6, bright=0.6)
    lead = koto(0.75, 2.8, 0.5)
    for bar, phrase in ((0, THEME), (2, "r:2 5:.5 6:.5 7:1 | 6:2 r:2"), (4, CLIMB), (6, "2:1 3:1 4:1 2:1 | 1:3 r:1"), (17, "r:2 8:.5 7:.5 6:1"), (19, "r:2 5:.5 7:.5 8:1")):
        g.tune(bar, phrase, lead, "lead", D + 12, pan=0.25, grace=bar == 0)
    for bar, phrase in ((8, THEME), (10, CLIMB), (12, RUN), (14, "4:1.5 2:.5 1:2 | 1:1 2:1 3:2"), (16, HIGH), (18, FALL), (20, "4:1 5:1 6:1 7:1 | 6:1.5 5:.5 4:1 6:1"), (22, "5:4")):
        g.tune(bar, phrase, flute(0.9), "flute", D + 12, grace=bar in (8, 16))
    g.pads(0, 24, low=54, colour=1000, attack=0.9)
    g.pads(8, 24, "choir", low=62, count=4, attack=0.8, vowel=True)
    g.bass(0, 24, "0:4", lambda m, sec: s.pluck(m, 2.8, 0.4), low=38)
    for bar in (0, 4, 8, 12, 16, 18, 20, 22):
        for k, step in enumerate((5, 7, 8)):
            m = note("yo", step, D + 12)
            g.mix.put("bell", bar * 4 + k * 0.5, s.bell(m, 3.4, 0.8), 0.8 - 0.2 * k, 0.5 - 0.4 * k, m)
    for beat, down in ((31, False), (47, True), (63, False), (79, False)):
        g.sweep(beat, 57, 90, 0.65, gain=0.4, down=down)
    g.drums(8, 16, "drum", s.odaiko, ("x...............", "o.......o......."), gain=0.6)
    g.drums(16, 22, "drum", s.odaiko, ("x.......x.......", "x.......x...o.o."), gain=0.8)
    return g, {"koto": (-4, 0.35, 90), "lead": (0, 0.35, 150), "flute": (0.5, 0.45, 250), "pad": (-9, 0.5, 150), "choir": (-8, 0.55, 250),
               "bell": (-11, 0.6, 400), "bass": (-9, 0.15, 45), "drum": (-11, 0.4, 45)}, (2.6, 1.2)


TRACKS = {"village": village, "road": road, "boss": boss, "world": world, "underwater": underwater, "heaven": heaven}
# notes a chord may add to the melody's five
KEYS = {"yo": (0, 2, 4, 5, 7, 9, 11), "road": (0, 2, 4, 5, 7, 9, 11), "sea": (0, 2, 4, 5, 7, 9, 11), "dark": (0, 1, 2, 3, 5, 7, 8, 10), "storm": (0, 1, 3, 5, 7, 8, 10)}
MELODY = {"lead", "flute", "horn", "bell"}


def clashes(song):
    """Melody notes of a beat and a half or more that rub a semitone against the chord under them."""
    found = []
    for stem, beat, long, m in song.sung:
        chord = CHORDS[song.chords[int(beat // 4) % song.bars]]
        if long >= 1.5 and m % 12 not in chord and any((m - p) % 12 in (1, 11) for p in chord):
            found.append(f"bar {int(beat // 4)} {stem} {m} over {song.chords[int(beat // 4) % song.bars]}")
    return found


def save(name, audio):
    os.makedirs(OUT, exist_ok=True)
    raw = (np.clip(audio.T, -1, 1) * 32767).round().astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(s.SR), "-ac", "2", "-i", "-", "-map_metadata", "-1",
                    "-fflags", "+bitexact", "-flags:a", "+bitexact", "-c:a", "libvorbis", "-q:a", "3", f"{OUT}/{name}.ogg"], input=raw, check=True)


def check(name, want=None):
    """Measures the finished file, because nobody has to trust the mix from the script alone."""
    path = f"{OUT}/{name}.ogg"
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<f4").reshape(-1, 2).T.astype(float)
    report = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs, peak = (float(re.search(rf'"{key}" : "([-\d.]+)"', report)[1]) for key in ("input_i", "input_tp"))
    # the step over the seam and its bend, against the loudest ones inside the track
    ring = np.concatenate([x, x[:, :3]], 1)
    step, bend = np.abs(np.diff(ring)).max(0), np.abs(np.diff(ring, 2)).max(0)
    n = x.shape[1]
    seam = max(step[n - 2:n + 1].max() / np.percentile(step, 99.9), bend[n - 3:n].max() / np.percentile(bend, 99.9))
    power = np.abs(np.fft.rfft(x)) ** 2
    f = np.fft.rfftfreq(n, 1 / s.SR)
    share = [power[:, (f >= a) & (f < b)].sum() / power.sum() for a, b in ((0, 120), (120, 400), (400, 2000), (2000, 6000), (6000, 22050))]
    phone = s.loudness(s.shape(x, s.highpass(300, 4))) - s.loudness(x)
    side = np.corrcoef(x)[0, 1]
    bars = np.array_split(x, 12, 1)
    arc = " ".join(f"{10 * np.log10((b ** 2).mean() + 1e-12):.0f}" for b in bars)
    bad = []
    if abs(lufs + 16) > 1:
        bad.append("loudness")
    if peak > -0.5:
        bad.append("peak")
    if seam > 1:
        bad.append("seam")
    if phone < -6:
        bad.append("thin on phones")
    if want and n != want:
        bad.append(f"length {n} not {want}")
    print(f"{name:10} {n / s.SR:5.1f} s {os.path.getsize(path) / 1e6:.2f} MB  {lufs:6.1f} LUFS  peak {peak:5.1f} dBTP  seam {seam:.2f}  phone {phone:5.1f} LU  L/R {side:.2f}")
    print(f"           <120 {share[0]:.0%}  -400 {share[1]:.0%}  -2k {share[2]:.0%}  -6k {share[3]:.0%}  above {share[4]:.1%}   level by twelfths {arc}   {'BAD: ' + ', '.join(bad) if bad else 'ok'}")
    return not bad


def main():
    args = sys.argv[1:]
    only = "--check" in args
    good = True
    for name in [a for a in args if not a.startswith("-")] or TRACKS:
        length = None
        if not only:
            song, balance, hall, *shine = TRACKS[name]()
            tune = {(m - D) % 12 for stem, _, m in song.mix.notes if stem in MELODY}
            rest = {(m - D) % 12 for _, _, m in song.mix.notes}
            if not tune <= set(SCALES[song.scale]) or not rest <= set(KEYS[song.scale]):
                raise ValueError(f"{name}: a note outside the scale")
            for clash in clashes(song):
                print("  rubs:", clash)
            save(name, song.mix.render(balance, hall, *shine))
            length = song.mix.n
            print(f"{name}: {len(song.mix.notes)} notes and {song.hits} drum hits, all notes in the scale")
        good = check(name, length) and good
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
