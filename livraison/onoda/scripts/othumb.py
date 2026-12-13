import sys, io, cairosvg
sys.path.insert(0, '/tmp/on/lib')
from draw import g, text, RED, GOLD, INK, WHITE
from ochars import person
from PIL import Image, ImageEnhance, ImageFilter
W, H = 1080, 1920
bg = Image.open(sys.argv[1]).convert('RGB').resize((W, H), Image.LANCZOS)
bg = ImageEnhance.Brightness(bg).enhance(1.15); bg = ImageEnhance.Color(bg).enhance(1.15)
b = '<defs><linearGradient id="gt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset=".35" stop-color="#000" stop-opacity="0"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#gt)"/>'
# leaflet behind, tilted
lf = (f'<rect x="-170" y="-120" width="340" height="240" rx="10" fill="#f4efdc" stroke="{INK}" stroke-width="9"/>'
      f'<rect x="-150" y="-100" width="300" height="20" fill="#7a2a22"/>' + text(0, 0, 'LA GUERRE', size=52, fill=INK, stroke='none', sw=0)
      + text(0, 64, 'EST FINIE', size=52, fill=INK, stroke='none', sw=0)
      + f'<path d="M-160,-110 L160,110 M160,-110 L-160,110" stroke="{RED}" stroke-width="13" stroke-linecap="round" opacity=".8"/>')
b += g(lf, 830, 800, 1.05, 10)
b += g(person('onoda74', 'determined', ('port', 'port'), rifle='port', look=0.15), 470, 1930, 2.05)
b += text(540, 250, "29 ANS", size=230, fill=GOLD, sw=34)
b += text(540, 430, "DANS LA JUNGLE", size=104, fill=WHITE, sw=24)
b += g(f'<rect x="-250" y="-62" width="500" height="124" rx="22" fill="{RED}" stroke="{INK}" stroke-width="10"/>' + text(0, 34, "POUR RIEN", size=86, fill=WHITE, stroke='none', sw=0), 540, 575, 1.0, -4)
s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{b}</svg>'
ov = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W, output_height=H))).convert('RGBA')
im = bg.convert('RGBA'); im.alpha_composite(ov); im = im.convert('RGB')
im.save('/tmp/on/thumb/hiroo-onoda-miniature-verticale.png'); im.resize((180, 320)).save('/tmp/on/thumb/small.png'); print('ok')
