#!/usr/bin/env python3
"""Do the sound files, the table of moments and the code that plays them agree?   python3 tests/sounds.py"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bank = (ROOT / "src/shared/SoundBank.luau").read_text()
moments = set(re.findall(r"(\w+) = \d+,", bank))
files = {p.stem for p in (ROOT / "assets/audio/sfx").glob("*.ogg")}
code = "\n".join(p.read_text() for p in (ROOT / "src/client").rglob("*.luau") if "meshes" not in p.parts)
asked = set(re.findall(r'Snd\.at\("(\w+)"', code)) | set(re.findall(r'Sfx\.play\("\w+", [^,()]+, "(\w+)"', code))
asked |= set(re.findall(r'OwnSound\.play\("(\w+)"', code))
names = set(re.findall(r'"(\w+)"', code))
# put together from pieces while the game runs
built = {f"tap_{i}" for i in range(1, 8)} | {f"{w}_{p}" for w in re.findall(r'\w+ = "(\w+)"', bank) for p in ("windup", "swing", "impact")}

problems = [f"{n}: in the table, but no file" for n in sorted(moments - files)]
problems += [f"{n}: a file, but not in the table" for n in sorted(files - moments)]
problems += [f"{n}: played, but not in the table" for n in sorted((asked | built) - moments)]
print("\n".join(problems) or "sounds agree")
print("ready, but nothing plays them yet:", ", ".join(sorted(moments - names - built)))
sys.exit(bool(problems))
