"""python3 tools/region_add.py <Id> <shared soul> <boss soul> "Id=Name" x6   Adds a finished, locked region to Config.luau (first
numbers by the steps in docs/new_region.md, power lock x43) and its creatures to Palette.soul. Run once per region."""
import re, sys, pathlib
H, A, G = (1.4, 2.7, 2.2, 1.85, 2.3, 2.7), (1.05, 1.65, 1.6, 1.6, 4.2, 2.4), (1.3, 1.3, 1.3, 1.3, 1.3, 1.5)
rid, soul, boss_soul, *pairs = sys.argv[1:]; pairs = [p.split('=') for p in pairs]; assert len(pairs) == 6
def short(x): e = len(str(int(x))) - 1; m = x / 10 ** e; return round(m, 2 if m < 2 else 1), e
def num(x): m, e = short(x); return f'{m:g}e{e}'
def whole(x): m, e = short(x); return str(int(round(m * 10 ** e))) if e < 9 else f'{m:g}e{e}'
c = pathlib.Path('src/shared/Config.luau'); s = c.read_text(); assert f'id = "{rid}"' not in s, 'already there'
rows = re.findall(r'\t\t\{ id = "\w+", name = "[^"]+", hp = ([\d.e]+), absorb = ([\d.e]+), gold = ([\d.e]+) \},\n', s); hp, ab, go = map(float, rows[-1]); new = ''
for (i, n), h, a, g in zip(pairs, H, A, G): hp *= h; ab *= a; go *= g; new += f'\t\t{{ id = "{i}", name = "{n}", hp = {num(hp)}, absorb = {num(ab)}, gold = {whole(go)} }},\n'
at = s.index('\n\t},\n', s.index('species = {')) + 1; s = s[:at] + new + s[at:]
power = float(re.findall(r'\n\t\t\tpower = ([\d.e]+),', s)[-1]) * 43; end = s.index('\n\t} ::', s.index('\n\tregions = {')) + 1; ids = ', '.join(f'"{i}"' for i, _ in pairs[:5])
s = s[:end] + f'\t\t{{\n\t\t\tid = "{rid}",\n\t\t\tpower = {num(power)},\n\t\t\tspecies = {{ {ids} }},\n\t\t\tboss = "{pairs[5][0]}",\n\t\t}},\n' + s[end:]; c.write_text(s)
p = pathlib.Path('src/client/fx/Palette.luau'); s = p.read_text(); at = s.index('\n}', s.index('Palette.soul = {')) + 1
s = s[:at] + ''.join(f'\t{i} = {{ asset = "{soul}", scale = 0.8, sway = true }},\n' for i, _ in pairs[:5]) + f'\t{pairs[5][0]} = {{ asset = "{boss_soul}", scale = 0.72, sway = true }},\n' + s[at:]; p.write_text(s); print(new)
