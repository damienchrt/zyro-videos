import sys; sys.path.insert(0, '/tmp/on/lib')
from ochars import person, NAMES
from draw import svg, g, text, INK, GOLD, WHITE
import cairosvg
cells = [('onoda', dict(expr='determined', arms=('down', 'salute'))), ('onoda74', dict(expr='suspicious', arms=('port', 'port'), rifle='port')),
         ('major', dict(expr='neutral', arms=('paper', 'paper'), prop='paper')), ('tani74', dict(expr='sad', arms=('paper', 'paper'), prop='paper')),
         ('suzuki', dict(expr='shock', arms=('up', 'up'))), ('akatsu', dict(expr='worried', arms=('down', 'hold'), rifle='shoulder')),
         ('shimada', dict(expr='angry', arms=('hip', 'hold'), rifle='shoulder')), ('kozuka', dict(expr='happy', arms=('down', 'binoc'), prop='binoc'))]
o = text(540, 110, 'PERSONNAGES', size=96, fill=GOLD, sw=16)
for i, (who, kw) in enumerate(cells):
    cx = 270 + 540 * (i % 2); cy = 180 + 430 * (i // 2)
    o += f'<rect x="{cx-255}" y="{cy}" width="510" height="415" rx="24" fill="#22324a"/>'
    o += g(person(who, **kw), cx, cy + 360, 0.55)
    o += text(cx, cy + 400, NAMES[who], size=30, fill=WHITE, sw=8)
open('/tmp/on/sheet.svg', 'w').write(svg(o, '#152033').replace('height="1920"', 'height="1920"'))
cairosvg.svg2png(bytestring=svg(o, '#152033').encode(), write_to='/mnt/project-files/onoda/planche-personnages.png')
