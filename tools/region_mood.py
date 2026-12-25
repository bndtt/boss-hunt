"""python3 tools/region_mood.py out.png <region number> <view> "clock brightness ar ag ab or og ob air(r g b) decay(r g b) haze density" ...: tries moods live on one view"""
import sys, time, subprocess, tempfile
sys.path.insert(0, 'tools'); import studio
src = open('tools/region_shots.py').read(); n = int(sys.argv[2]); z0, y0 = -46 - (n - 1) * 654, (n - 1) * 36; gz, gy = z0 - 490, y0 + 36; az = gz - 80
exec(src[src.index('V = {'):src.index('with studio')]); c, l = V[sys.argv[3]]; S = tempfile.mkdtemp() + '/'; P = []
with studio.Studio() as s:
    lua = lambda q: str(s.lua(q, 'Client'))
    lua(f'local h=game.Players.LocalPlayer.Character.HumanoidRootPart; h.Anchored=true; h.CFrame=CFrame.new(60,{c[1]-8},{c[2]+6}); return 1'); time.sleep(5)
    for i, m in enumerate(sys.argv[4:]):
        q = m.split(); lua(f'local L=game.Lighting; local A=L:FindFirstChildOfClass("Atmosphere"); local c=Color3.fromRGB; L.ClockTime={q[0]}; L.Brightness={q[1]}; L.Ambient=c({q[2]},{q[3]},{q[4]}); L.OutdoorAmbient=c({q[5]},{q[6]},{q[7]}); A.Color=c({q[8]},{q[9]},{q[10]}); A.Decay=c({q[11]},{q[12]},{q[13]}); A.Haze={q[14]}; A.Density={q[15]}; return 1')
        lua(f'workspace:SetAttribute("Close",nil);workspace:SetAttribute("Show","look {c[0]} {c[1]} {c[2]} {l[0]} {l[1]} {l[2]}");task.wait(1.5);return 1'); p = f'{S}{i}.png'; studio.shot(p); P.append(p); lua('workspace:SetAttribute("Close",true);task.wait(.5);return 1')
for p in P: w, h = map(int, subprocess.check_output(['magick', 'identify', '-format', '%w %h', p]).split()); subprocess.run(['magick', p, '-crop', f'{w-8}x{h-480}+4+262', '+repage', '-resize', '900x', p])
subprocess.run(['magick', 'montage', *P, '-tile', '2x', '-geometry', '+4+4', sys.argv[1]])
