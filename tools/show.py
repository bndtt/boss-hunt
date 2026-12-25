"""Plays showcase scenes in Studio and captures chosen moments as one sheet.
   python tools/show.py out.png "strike JadeSaber BullDemon full" 0.4 0.9 1.6 ...      (--keep leaves Play running)"""
import sys, time, subprocess, pathlib, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import studio
def lua(s, c): return s.lua(c, 'Client')
def main():
    keep = '--keep' in sys.argv; a = [x for x in sys.argv[1:] if x != '--keep']; out, line, holds = a[0], a[1], [float(x) for x in a[2:]]
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='bh')); shots = []
    with studio.Studio() as s:
        if 'Edit' in str(s.info.get('mode')): s.play(True); time.sleep(6)
        for _ in range(60):
            st = lua(s, 'return tostring(workspace:GetAttribute("ShowState"))')
            if st in ('ready', 'done') or str(st).startswith('error'): break
            time.sleep(1)
        else: print('showcase never got ready:', st); s.play(False); return
        lua(s, f'workspace:SetAttribute("HoldAt",{holds[0] if holds else 999});workspace:SetAttribute("Show",[=[{line}]=]);return 1')
        for i, h in enumerate(holds):
            end = time.time() + 25
            while time.time() < end:
                r = lua(s, f'local t=os.clock();while (workspace:GetAttribute("ShowTime") or 0)<{h}-0.001 and os.clock()-t<8 and workspace:GetAttribute("ShowState")=="running" do task.wait() end;task.wait(.12);return tostring(workspace:GetAttribute("ShowTime")).." "..tostring(workspace:GetAttribute("ShowState"))')
                if str(r).split()[0] not in ('nil',) and float(str(r).split()[0]) >= h - .01 or 'running' not in str(r): break
            p = tmp / f'{i:02}.png'; studio.shot(str(p)); shots.append((p, h))
            if 'running' not in str(r): print('ended early:', r); break
            nxt = holds[i + 1] if i + 1 < len(holds) else 999
            lua(s, f'workspace:SetAttribute("ShowTime",0);workspace:SetAttribute("HoldAt",{nxt});return 1')
        lua(s, 'workspace:SetAttribute("Close",true);return 1'); time.sleep(3)
        print('end:', lua(s, 'return tostring(workspace:GetAttribute("ShowState"))'))
        print('\n'.join(l for l in studio.errors()[-60:] if 'BossHunt' in l or 'fx' in l or 'ReplicatedStorage' in l or 'PlayerScripts' in l)[-2500:])
        if not keep: s.play(False)
    cmd = ['magick', 'montage']
    for p, h in shots: cmd += ['-label', f'{h}s', str(p)]
    cols = '3' if len(shots) > 4 else '2'
    for p, _ in shots:
        w, hh = map(int, subprocess.check_output(['magick', 'identify', '-format', '%w %h', str(p)]).split())
        subprocess.run(['magick', str(p), '-crop', f'{w-8}x{hh-262-96}+4+262', '+repage', '-resize', '900x', str(p)], check=True)
    subprocess.run(cmd + ['-tile', cols + 'x', '-geometry', '+4+4', '-background', '#111', '-fill', 'white', out], check=True); print(out)
main()
