import sys, os
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]
S = 1728  # 108dp canvas at 16px/dp; safe zone is the centre 66dp circle

def lerp(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

def background(size):
    top, bot = (255, 176, 59), (240, 84, 120)
    img = Image.new('RGB', (size, size))
    d = ImageDraw.Draw(img)
    for y in range(size):
        d.line([(0, y), (size, y)], fill=lerp(top, bot, y/(size-1)))
    # soft light spots for depth
    glow = Image.new('L', (size, size), 0)
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-size*0.2, -size*0.25, size*0.7, size*0.55], fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(size*0.08))
    img = Image.composite(Image.new('RGB', (size, size), (255, 236, 170)), img, glow)
    return img

def controller(size, mono=False):
    u = size/108.0
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    white = (255, 255, 255, 255)
    ink = (255, 255, 255, 255) if mono else (58, 36, 92, 255)
    cx, cy = 54*u, 56*u
    # shadow
    if not mono:
        sh = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        def body(dr, ox, oy, fill):
            dr.rounded_rectangle([cx-30*u+ox, cy-12*u+oy, cx+30*u+ox, cy+8*u+oy], radius=10*u, fill=fill)
            dr.ellipse([cx-33*u+ox, cy-10*u+oy, cx-11*u+ox, cy+19*u+oy], fill=fill)
            dr.ellipse([cx+11*u+ox, cy-10*u+oy, cx+33*u+ox, cy+19*u+oy], fill=fill)
        body(sd, 0, 2.2*u, (90, 20, 50, 110))
        sh = sh.filter(ImageFilter.GaussianBlur(2*u))
        img.alpha_composite(sh)
        d = ImageDraw.Draw(img)
    def body(dr, fill):
        dr.rounded_rectangle([cx-30*u, cy-12*u, cx+30*u, cy+8*u], radius=10*u, fill=fill)
        dr.ellipse([cx-33*u, cy-10*u, cx-11*u, cy+19*u], fill=fill)
        dr.ellipse([cx+11*u, cy-10*u, cx+33*u, cy+19*u], fill=fill)
    body(d, white)
    if mono:
        # cut the controls out so the themed icon still reads as a controller
        cut = Image.new('L', (size, size), 255)
        cd = ImageDraw.Draw(cut)
        target = cd
    else:
        target = d
    fillc = 0 if mono else ink
    # D-pad
    px, py = cx-20*u, cy-1*u
    target.rounded_rectangle([px-2.6*u, py-8*u, px+2.6*u, py+8*u], radius=1.4*u, fill=fillc)
    target.rounded_rectangle([px-8*u, py-2.6*u, px+8*u, py+2.6*u], radius=1.4*u, fill=fillc)
    # three buttons, one colour per game: prism cyan, marble amber, snake green
    bx, by = cx+20*u, cy-1*u
    cols = [(54, 200, 240, 255), (255, 170, 40, 255), (90, 200, 90, 255)]
    pos = [(bx-5.5*u, by+3.2*u), (bx, by-5.5*u), (bx+5.5*u, by+3.2*u)]
    r = 3.6*u
    for (x, y), c in zip(pos, cols):
        target.ellipse([x-r, y-r, x+r, y+r], fill=0 if mono else c)
        if not mono:
            target.ellipse([x-r*0.45-1.0*u, y-r*0.45-1.0*u, x-r*0.45+0.4*u, y-r*0.45+0.4*u], fill=(255, 255, 255, 170))
    # small heart for "family", centred above the buttons row
    hx, hy, hr = cx, cy-2.5*u, 2.7*u
    import math
    pts = []
    for k in range(200):
        t = 2*math.pi*k/200
        x = 16*math.sin(t)**3
        y = -(13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t))
        pts.append((hx + x*hr/7.5, hy + y*hr/7.5))
    target.polygon(pts, fill=0 if mono else (240, 84, 120, 255))
    if mono:
        a = img.split()[3]
        a = Image.composite(a, Image.new('L', (size, size), 0), cut)
        img.putalpha(a)
    return img

bg = background(S)
fg = controller(S)
mono = controller(S, mono=True)

dens = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
for name, f in dens.items():
    dd = os.path.join(OUT, f'mipmap-{name}')
    os.makedirs(dd, exist_ok=True)
    n = int(round(108*f))
    bg.resize((n, n), Image.LANCZOS).save(os.path.join(dd, 'ic_launcher_background.png'))
    fg.resize((n, n), Image.LANCZOS).save(os.path.join(dd, 'ic_launcher_foreground.png'))
    mono.resize((n, n), Image.LANCZOS).save(os.path.join(dd, 'ic_launcher_monochrome.png'))
    # legacy 48dp icons: full-bleed square crop of the 72dp centre, rounded and round
    full = bg.convert('RGBA'); full.alpha_composite(fg)
    c = S*18/108
    crop = full.crop((int(c), int(c), int(S-c), int(S-c)))
    L = int(round(48*f)); big = crop.resize((L*4, L*4), Image.LANCZOS)
    m = Image.new('L', big.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, L*4-1, L*4-1], radius=L*4*0.22, fill=255)
    sq = big.copy(); sq.putalpha(m); sq.resize((L, L), Image.LANCZOS).save(os.path.join(dd, 'ic_launcher.png'))
    m2 = Image.new('L', big.size, 0); ImageDraw.Draw(m2).ellipse([0, 0, L*4-1, L*4-1], fill=255)
    rd = big.copy(); rd.putalpha(m2); rd.resize((L, L), Image.LANCZOS).save(os.path.join(dd, 'ic_launcher_round.png'))

# preview: circle mask, squircle mask, themed, on a light strip
prev = Image.new('RGB', (1500, 560), (238, 238, 242))
full = bg.convert('RGBA'); full.alpha_composite(fg)
full = full.crop((int(S*9/108), int(S*9/108), int(S*99/108), int(S*99/108))).resize((400, 400), Image.LANCZOS)
for i, shape in enumerate(['circle', 'squircle', 'themed']):
    tile = full.copy()
    if shape == 'themed':
        t = Image.new('RGBA', (S, S), (225, 228, 250, 255))
        mm = mono.copy(); r, g, b, a = mm.split(); tint = Image.new('RGBA', (S, S), (60, 70, 140, 255)); tint.putalpha(a)
        t.alpha_composite(tint)
        tile = t.crop((int(S*9/108), int(S*9/108), int(S*99/108), int(S*99/108))).resize((400, 400), Image.LANCZOS)
    m = Image.new('L', (400, 400), 0)
    dr = ImageDraw.Draw(m)
    if shape == 'squircle': dr.rounded_rectangle([0, 0, 399, 399], radius=110, fill=255)
    else: dr.ellipse([0, 0, 399, 399], fill=255)
    tile.putalpha(m)
    prev.paste(tile, (80 + i*470, 80), tile)
prev.save(os.path.join(OUT, 'preview.png'))
