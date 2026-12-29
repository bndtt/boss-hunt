"""python3 tools/region_shots.py out.png <region number> name,name...   Studio photos of a region: step1..step5 gate arena boss side; front = the boss as a player sees him; near = the gate from in front of the herd, high = over the heads of a tall one; herd = one of each creature on step 1; keeps Play running."""
import sys, time, subprocess, tempfile
sys.path.insert(0, 'tools'); import studio
S = tempfile.mkdtemp(prefix='bh') + '/'; out, n, names = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(',')
z0, y0 = -46 - (n - 1) * 654, (n - 1) * 36; gz, gy = z0 - 490, y0 + 36; az = gz - 80
V = {f'step{k}': ((10, gy - 6 * (6 - k) + 13, gz + 20 + 94 * (5 - k) + 98), (-4, gy - 6 * (6 - k) + 5, gz + 20 + 94 * (5 - k) + 28)) for k in range(1, 6)}
V |= dict(gate=((12, gy + 10, gz + 78), (0, gy + 26, gz)), near=((9, gy + 13, gz + 47), (0, gy + 25, gz)), high=((14, gy + 37, gz + 80), (0, gy + 28, gz)), arena=((14, gy + 9, az + 62), (0, gy + 36, az - 90)), boss=((26, gy + 14, az + 62), (0, gy + 26, az - 18)), front=((0, gy + 6, az + 44), (0, gy + 30, az - 18)), side=((66, gy + 20, az + 26), (0, gy + 27, az - 18)))
st1 = (y0 + 6, z0 - 55); V |= dict(herd=((0, st1[0] + 13, st1[1] + 44), (0, st1[0] + 7, st1[1] - 6)))
with studio.Studio() as s:
    if 'Edit' in str(s.info.get('mode')): s.play(True); time.sleep(6)
    def lua(c): return str(s.lua(c, 'Client'))
    for _ in range(90):
        r = lua('return tostring(workspace:GetAttribute("ShowState")).." "..tostring(workspace:GetAttribute("SceneryReady"))')
        if ('ready' in r or 'done' in r) and 'nil' not in r: break
        time.sleep(1)
    print(r, end=''); P = []
    for nm in names:
        if nm.startswith('do:'): print(lua(f'workspace:SetAttribute("Show","{nm[3:]}");task.wait(3);return 1')); continue
        c, l = V[nm]
        lua(f'local h=game.Players.LocalPlayer.Character.HumanoidRootPart; h.Anchored=true; h.CFrame=CFrame.new({60 if nm != "herd" else 80},{c[1] - 8},{c[2] + 6}); return 1'); time.sleep(3)
        for _ in range(60):
            if 'nil' not in lua('return tostring(workspace:GetAttribute("SceneryReady"))'): break
            time.sleep(1)
        lua(f'workspace:SetAttribute("Close",nil);workspace:SetAttribute("HoldAt",nil);workspace:SetAttribute("Show","look {c[0]} {c[1]} {c[2]} {l[0]} {l[1]} {l[2]}");task.wait(2.5);return 1'); p = S + nm + '.png'; studio.shot(p); P.append(p); lua('workspace:SetAttribute("Close",true);task.wait(.6);return 1')
    print('\n'.join(x[-260:] for x in studio.errors()[-200:] if 'sabuiltin' not in x and "isn't defined" not in x)[-1500:])
for p in P:
    w, h = map(int, subprocess.check_output(['magick', 'identify', '-format', '%w %h', p]).split()); subprocess.run(['magick', p, '-crop', f'{w - 8}x{h - 262 - 96 - round(w * .064)}+4+262', '+repage', '-resize', '900x', p])
subprocess.run(['magick', 'montage', *P, '-tile', '2x', '-geometry', '+4+4', out])
