"""Real mouse and keyboard in the running game, for click tests. Only use it when Artemis has allowed mouse control.
   with Hand(studio_session) as h: h.click(x, y, hold=.6)   x, y are gui coordinates (AbsolutePosition), h.gui('BossHuntHud.…')"""
import pathlib, subprocess, sys, time, json
sys.path.insert(0, str(pathlib.Path.home() / 'Projects/tools/pc_control')); sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _wayland_util import move_cursor_precise, check_ydotoold, run_ydotool
import studio
RULER = '''local c,i=workspace.CurrentCamera.ViewportSize,game:GetService("GuiService"):GetGuiInset() return c.X..","..c.Y..","..i.Y'''
class Hand:
    def __init__(self, s): self.s = s
    def __enter__(self):
        check_ydotoold(); w = studio.window(); self.w = w
        subprocess.run(['hyprctl', 'dispatch', f'hl.dsp.focus({{ window = "address:{w["address"]}" }})'], capture_output=True)
        vw, vh, self.inset = map(float, str(self.s.lua(RULER)).split(','))
        # Studio's own zoom on this PC; its picture can be narrower than its window
        self.k = 4 / 3; self.x0 = w['at'][0] + 3
        # the viewport ends just above Studio's command bar, 96 px from the bottom
        self.y0 = w['at'][1] + w['size'][1] - 96 - vh * self.k; self.last = None
        # after Play starts, the game sees no mouse until a first click inside it; this one lands on empty ground
        self.last = self.at(vw / 2, vh * .8)
        for _ in range(3): move_cursor_precise(self.last[0] - 5, self.last[1]); time.sleep(.15); move_cursor_precise(*self.last); time.sleep(.15); run_ydotool(['click', '0x40']); time.sleep(.1); run_ydotool(['click', '0x80']); time.sleep(.3)
        return self
    def __exit__(self, *a): run_ydotool(['click', '0x80'])
    def at(self, x, y): return round(self.x0 + x * self.k), round(self.y0 + (y + self.inset) * self.k)
    def move(self, x, y):
        p = json.loads(subprocess.check_output(['hyprctl', 'cursorpos', '-j']))
        if self.last and abs(p['x'] - self.last[0]) + abs(p['y'] - self.last[1]) > 25: raise SystemExit('Someone else moved the mouse: stopping')
        self.last = self.at(x, y)
        for n in range(8):  # Studio ignores cursor jumps and only follows real motion, so jump close and glide the rest
            move_cursor_precise(self.last[0] - 6, self.last[1])
            for _ in range(3): run_ydotool(['mousemove', '-x', '2', '-y', '0']); time.sleep(.015)
            time.sleep(.04)
            if self.s.lua(f'local m=game:GetService("UserInputService"):GetMouseLocation() return (m-Vector2.new({x},{y + self.inset})).Magnitude<6'): self.nudges = n; return
        raise SystemExit(f'the game does not see the mouse at {x:.0f},{y:.0f}')
    def glide(self, x, y, seconds=.4):
        """moves there in steps, for dragging with the button down"""
        fx, fy = json.loads(subprocess.check_output(['hyprctl', 'cursorpos', '-j'])).values(); tx, ty = self.at(x, y)
        for i in range(1, 13): move_cursor_precise(round(fx + (tx - fx) * i / 12) - 1, round(fy + (ty - fy) * i / 12)); run_ydotool(['mousemove', '-x', '1', '-y', '0']); time.sleep(seconds / 12)
        self.last = (tx, ty)
    def down(self): run_ydotool(['click', '0x40'])
    def up(self): run_ydotool(['click', '0x80'])
    def click(self, x, y, hold=.12): self.move(x, y); self.down(); time.sleep(hold); self.up()
    def key(self, code, hold=.05): run_ydotool(['key', f'{code}:1']); time.sleep(hold); run_ydotool(['key', f'{code}:0'])
    def gui(self, path):
        """middle of a gui object, by path under PlayerGui (numbers pick the n-th child)"""
        r = self.s.lua(f'''local o=game.Players.LocalPlayer.PlayerGui for p in ("{path}"):gmatch("[^.]+") do o=tonumber(p) and o:GetChildren()[tonumber(p)] or o:FindFirstChild(p) end local c=o.AbsolutePosition+o.AbsoluteSize/2 return c.X..","..c.Y''')
        return tuple(map(float, str(r).split(',')))
