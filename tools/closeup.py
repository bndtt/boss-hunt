"""One creature from any side, large:  sh tools/closeup.sh out.png creatures_savanna2.py GrandMaestro "0 30 -60 0 28 -16" ...   (camera x y z, looking at x y z)"""
import sys, pathlib; A = sys.argv[sys.argv.index('--') + 1:]; D = pathlib.Path(__file__).resolve().parents[1] / 'assets/blender'; sys.path.insert(0, str(D)); sys.dont_write_bytecode = True
out_, file_, name_, *views = A; s = (D / file_).read_text(); s = s[:s.rindex('\nfinish(')]; __file__ = str(D / file_); exec(compile(s, file_, 'exec')); a = out[name_].bake()
for i, v in enumerate(views): x = [float(q) for q in v.split()]; fresh(); a.to_scene(); render(f'{out_}_{i}.png', x[:3], x[3:], lens=46, size=(900, 800), bg=(.42, .62, .78))
