# Builds docs/games/<id>/cover.jpg (1280x720) from the screenshots taken by screenshot.js.
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
S = 1648/901
W, H = 1280, 720
def box(b): return tuple(int(v*S) for v in b)
def bg_from(img, dark):
    r = max(W/img.width, H/img.height)
    im = img.resize((int(img.width*r)+1, int(img.height*r)+1), Image.LANCZOS)
    x, y = (im.width-W)//2, (im.height-H)//2
    im = im.crop((x, y, x+W, y+H)).filter(ImageFilter.GaussianBlur(22))
    return ImageEnhance.Brightness(im).enhance(dark)
def rounded(im, rad):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1), rad, fill=255); return m
def panel(canvas, im, x, y, rad, glow):
    sh = Image.new('RGBA', (im.width+80, im.height+80), (0,0,0,0))
    ImageDraw.Draw(sh).rounded_rectangle((40,40,40+im.width,40+im.height), rad, fill=glow)
    sh = sh.filter(ImageFilter.GaussianBlur(18)); canvas.alpha_composite(sh, (x-40, y-40))
    canvas.paste(im, (x, y), rounded(im, rad))
def fit_h(im, h): return im.resize((int(im.width*h/im.height), h), Image.LANCZOS)
def fit_w(im, w): return im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)

# Prism Breaker
title = Image.open('/tmp/covers/pb1.png').convert('RGB')
play = Image.open('/tmp/covers/pb3.png').convert('RGB')
c = bg_from(play, 0.5).convert('RGBA')
g = fit_h(play.crop(box((40,500,860,1530))), 640)
panel(c, g, W-g.width-48, 40, 28, (40,230,255,150))
logo = fit_w(title.crop(box((225,350,680,530))), 600)
tag = fit_w(title.crop(box((110,550,790,592))), 600)
lx = (W-g.width-48-600)//2
ly = (H-logo.height)//2
lm = Image.eval(logo.convert('L'), lambda v: 0 if v < 40 else min(255, int((v-40)*2.2)))
c.paste(logo, (lx, ly), lm)
tm = Image.eval(tag.convert('L'), lambda v: 0 if v < 110 else min(255, int((v-110)*3)))
c.convert('RGB').save('/tmp/covers/out/prism-breaker.jpg', quality=86, optimize=True, progressive=True)

# Marble Groove
mg = Image.open('/tmp/covers/mg2.png').convert('RGB')
c = bg_from(mg.crop(box((0,300,901,585))), 0.85).convert('RGBA')
board = fit_h(mg.crop(box((30,595,872,1435))), 640)
panel(c, board, W-board.width-56, 40, 24, (60,20,30,170))
badge = fit_h(mg.crop(box((26,50,198,220))), 440)
bm = Image.new('L', badge.size, 0); ImageDraw.Draw(bm).ellipse((6,6,badge.width-7,badge.height-7), fill=255)
bm = bm.filter(ImageFilter.GaussianBlur(2))
bx = (W-board.width-56-badge.width)//2; by = (H-badge.height)//2
sh = Image.new('RGBA', (badge.width+80, badge.height+80), (0,0,0,0))
ImageDraw.Draw(sh).ellipse((40,50,40+badge.width,50+badge.height), fill=(40,10,20,170))
c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)), (bx-40, by-40))
c.paste(badge, (bx, by), bm)
c.convert('RGB').save('/tmp/covers/out/marble-groove.jpg', quality=86, optimize=True, progressive=True)
