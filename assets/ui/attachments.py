"""Packs the attachments' pictures into src/client/ui/attachart/*.luau, the same format as build.py.
   python3 assets/ui/attachments.py      (after assets/blender/attachments.py)      Contact sheet: assets/preview/attachments.png"""
import base64, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT / 'src/client/ui/attachart'; TMP = pathlib.Path(tempfile.mkdtemp())
run = lambda *a, **k: subprocess.run(a, check=True, capture_output=True, **k).stdout
OUT.mkdir(parents=True, exist_ok=True); sheet = []
for f in sorted((HERE / 'attachments').glob('*.png')):
    p = str(TMP / f.name); sheet.append(p)
    # a dark rim keeps every shape apart from the card behind it
    run('magick', str(f), '-trim', '+repage', '-modulate', '108,112', '-resize', '168x168', '-gravity', 'center', '-background', 'none', '-extent', '180x180',
        '(', '+clone', '-alpha', 'extract', '-morphology', 'Dilate', 'Disk:3', '-blur', '0x0.7', '-background', '#1c0716', '-alpha', 'shape', ')', '+swap', '-compose', 'over', '-composite', p)
    # colour is kept under see-through edges, or they would darken when the picture is scaled
    raw = run('magick', p, '(', p, '-blur', '0x3', '-alpha', 'off', ')', '-compose', 'DstOver', '-composite', p, '-compose', 'CopyOpacity', '-composite', '-depth', '8', 'rgba:-')
    assert len(raw) == 180 * 180 * 4, f.name
    z = run('zstd', '-19', '-c', '--no-check', f'--stream-size={len(raw)}', input=raw)
    (OUT / f'{f.stem}.luau').write_text(f'-- made by assets/ui/attachments.py\nreturn {{ w = 180, h = 180, data = "{base64.b64encode(z).decode()}" }}\n')
    print(f'{f.stem:16} {(OUT / f"{f.stem}.luau").stat().st_size // 1024} KB')
subprocess.run(['magick', 'montage', *sheet, '-background', '#292a66', '-geometry', '260x260+8+8', '-tile', '4x', str(ROOT / 'assets/preview/attachments.png')], check=True)
