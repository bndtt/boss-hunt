"""Photographs places in the running game as one sheet.
   python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|gate 3" ...   (name|camera xyz, looked-at xyz; do = a Showcase command). Leaves Play running."""
import sys, time, subprocess, pathlib, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import studio
S = tempfile.mkdtemp(prefix='bh') + '/'
views=[l.split('|') for l in sys.argv[2:]]
with studio.Studio() as s:
    if 'Edit' in str(s.info.get('mode')): s.play(True); time.sleep(6)
    for _ in range(80):
        r=s.lua('return tostring(workspace:GetAttribute("ShowState")).." "..tostring(workspace:GetAttribute("SceneryReady"))','Client')
        if ('ready' in r or 'done' in r) and 'nil' not in r: break
        time.sleep(1)
    print(r); out=[]
    for name,cam in views:
        if name=='do':
            s.lua(f'workspace:SetAttribute("Show","{cam}");task.wait(2.5);return 1','Client'); continue
        s.lua(f'workspace:SetAttribute("Close",nil);workspace:SetAttribute("HoldAt",nil);workspace:SetAttribute("Show","look {cam}");task.wait(1.2);return 1','Client')
        p=S+f'v_{name}.png'; studio.shot(p); out.append(p)
        s.lua('workspace:SetAttribute("Close",true);task.wait(1);return 1','Client')
    print('\n'.join(l[-300:] for l in studio.errors()[-200:] if 'sabuiltin' not in l and "isn't defined" not in l)[-3000:])
for p in out:
    w,h=map(int,subprocess.check_output(['magick','identify','-format','%w %h',p]).split()); subprocess.run(['magick',p,'-crop',f'{w-8}x{h-262-96}+4+262','+repage','-resize','1000x',p])
subprocess.run(['magick','montage',*out,'-tile','2x','-geometry','+4+4',sys.argv[1]])
