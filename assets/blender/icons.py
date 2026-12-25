"""3D icons for the interface: coin, soul flame (power), home pagoda, shrine gate. Writes assets/ui/icons/*.png; assets/ui/build.py packs them."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
OUT = pathlib.Path(__file__).resolve().parents[1] / 'ui/icons'
gold=lambda p,n: mix(rgb('#b86a10'),rgb('#ffe98a'),.5+.5*n[1]*.6+.25*n[0])
def icon(name, a, span, cam=(-4, 5, -14), look=(0, 0, 0)):
    fresh(); a.bake().to_scene()
    sc = bpy.context.scene; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
    render(OUT / f'{name}.png', cam, look, ortho=span, size=(512, 512), ground=False)
c=Asset('coin').seg('a',(0,0,0)); M=rot(90,0,0)
c.add('a',lathe([(.02,-.3),(2.3,-.3),(2.6,-.42),(3.0,-.36),(3.1,0),(3.0,.36),(2.6,.42),(2.3,.3),(.02,.3)],gold,28,(0,0,0),M,25))
for x,y,sx,sy in ((0,1,2.5,.5),(0,-1,2.5,.5),(1,0,.5,2.5),(-1,0,.5,2.5)): c.add('a',box((x,y,-.36),(sx,sy,.4),'#ffd95a',bevel=.08))
c.add('a',box((0,0,-.3),(1.5,1.5,.1),'#7a3c08'))
for i in range(4):
    t=i*math.pi/2+math.pi/4; c.add('a',ball((math.cos(t)*1.75,math.sin(t)*1.75,-.34),(.24,.24,.14),'#fff0a8',sub=2))
icon('coin',c,7)
f=Asset('soul').seg('a',(0,0,0)); j=lambda p,n: mix(rgb('#00a88c'),rgb('#8effd8'),.5+.12*p[1]+.25*n[1])
f.add('a',blob([ball((0,-1,0),(1.75,1.7,1.3),j),tube([(0,-.4,0),(.75,1.0,0),(.15,2.3,0),(.75,3.3,0)],[1.35,1.0,.55,.03],j,10,14),tube([(-1.0,-.6,0),(-1.6,.7,0),(-1.25,1.7,0)],[.8,.45,.03],j,8,10),tube([(1.1,-.8,0),(1.9,.2,0),(1.75,1.1,0)],[.7,.35,.03],j,8,10)],.12,1800))
f.add('a',blob([ball((0,-1.15,-1.0),(1.0,1.0,.5),'#eafffa'),tube([(0,-.6,-1.0),(.35,.3,-.95),(.1,1.0,-.8)],[.7,.4,.03],'#eafffa',8,8)],.1,500),'g')
icon('soul',f,7.4,look=(0,.35,0))
red=lambda p,n: mix(rgb('#8e1f2c'),rgb('#ff5a4a'),.5+.5*n[1]); roof=lambda p,n: mix(rgb('#25306e'),rgb('#7c8cff'),.5+.5*n[1])
h=Asset('home').seg('a',(0,0,0))
h.add('a',box((0,-1.5,0),(3.6,2.2,2.6),'#fff0dc',bevel=.08)); h.add('a',box((0,-1.75,-1.35),(1.1,1.7,.2),'#ffb52e',bevel=.05),'g')
for x in(-1.75,1.75):h.add('a',box((x,-1.5,-1.3),(.34,2.3,.34),red))
h.add('a',box((0,-2.75,0),(4.7,.4,3.5),'#b9a2c4',bevel=.08))
for y,s in((-.1,1),(1.35,.62)):
    h.add('a',lathe([(3.5*s,-.05),(3.55*s,.12),(2.3*s,.55),(1.3*s,1.3),(.02,1.35)],roof,4,(0,y,0),rot(0,45,0),20))
    for a in range(4):
        t=a*math.pi/2+math.pi/4; o=(math.cos(t),math.sin(t)); h.add('a',tube([(o[0]*2.2*s,y+.6,o[1]*2.2*s),(o[0]*3.3*s,y+.2,o[1]*3.3*s),(o[0]*3.95*s,y+.75,o[1]*3.95*s)],[.14,.2,.03],gold,6,8))
h.add('a',box((0,1.35,0),(1.7,.55,1.7),'#fff0dc')); h.add('a',ball((0,3.0,0),.42,gold,sub=2))
icon('home',h,8.6,cam=(-7,6,-14),look=(0,.1,0))
b=Asset('gate').seg('a',(0,0,0))
for x in(-1.7,1.7):b.add('a',lathe([(.42,-3),(.34,-2.6),(.3,2)],red,10,(x,0,0))); b.add('a',lathe([(.55,0),(.5,.5),(.36,.55)],'#2a2344',10,(x,-3.05,0)))
b.add('a',tube([(-3.2,2.55,0),(-1.6,2.15,0),(0,2.05,0),(1.6,2.15,0),(3.2,2.55,0)],[.34,.38,.38,.38,.34],roof,6,16)); b.add('a',box((0,1.6,0),(5.0,.4,.5),red)); b.add('a',box((0,.55,0),(4.6,.36,.4),red)); b.add('a',box((0,1.1,-.1),(.8,1.0,.4),gold,bevel=.05))
icon('gate',b,7.8,cam=(-5,1.5,-14),look=(0,-.2,0))
