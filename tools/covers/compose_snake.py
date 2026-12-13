# Snake Clash cover, same layout as compose.py.
from PIL import Image, ImageFilter, ImageDraw
import sys
sys.path.insert(0, '/tmp/covers/src')
S = 1648/901
W, H = 1280, 720
def box(b): return tuple(int(v*S) for v in b)
def fit_h(im, h): return im.resize((int(im.width*h/im.height), h), Image.LANCZOS)
def fit_w(im, w): return im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)
def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1), rad, fill=255); return m
title = Image.open('/tmp/covers/sc1.png').convert('RGB')
play = Image.open('/tmp/covers/sc3.png').convert('RGB')
# soft green background like the game's grass, with a few blurred berries from the title screen
c = Image.new('RGBA', (W, H))
d = ImageDraw.Draw(c)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(160 - 40*t), int(220 - 30*t), int(140 - 40*t), 255))
g = fit_h(play.crop(box((0, 20, 901, 1100))), 640)
x = W - g.width - 48
sh = Image.new('RGBA', (g.width+80, g.height+80), (0,0,0,0))
ImageDraw.Draw(sh).rounded_rectangle((40,48,40+g.width,48+g.height), 28, fill=(20,60,20,140))
c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (x-40, 40-40))
c.paste(g, (x, 40), rounded(g, 28))
logo = title.crop(box((185, 525, 712, 790)))
# key out the grey title-screen backdrop around the outlined letters
lm = Image.new('L', logo.size, 0)
px = logo.load(); mp = lm.load()
for yy in range(logo.height):
    for xx in range(logo.width):
        r, gg, b = px[xx, yy]
        yellow = r > 200 and gg > 150 and b < 140
        dark = r < 90 and gg < 80 and b < 110
        mp[xx, yy] = 255 if (yellow or dark) else 0
lm = lm.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
logo = fit_w(logo, 560); lm = lm.resize(logo.size, Image.LANCZOS)
lx = (x - logo.width)//2; ly = (H - logo.height)//2
c.paste(logo, (lx, ly), lm)
c.convert('RGB').save('/tmp/covers/out/snake-clash.jpg', quality=86, optimize=True, progressive=True)
