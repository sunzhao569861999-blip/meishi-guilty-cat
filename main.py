import os, struct, zlib

W, H = 960, 720
img = bytearray(W * H * 3)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        img[i:i+3] = bytes(c)

def fill(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            px(x, y, c)

def ell(cx, cy, rx, ry, c):
    for y in range(int(cy-ry), int(cy+ry)+1):
        for x in range(int(cx-rx), int(cx+rx)+1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                px(x, y, c)

def circ(cx, cy, r, c):
    ell(cx, cy, r, r, c)

def seg(x0, y0, x1, y1, w, c):
    n = max(abs(x1-x0), abs(y1-y0), 1)
    for i in range(n+1):
        circ(int(x0+(x1-x0)*i/n), int(y0+(y1-y0)*i/n), w, c)

def tri(pts, c):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys)+1):
        xs = []
        for i in range(len(pts)):
            x0, y0 = pts[i]; x1, y1 = pts[(i+1) % len(pts)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(int(x0 + (y-y0)*(x1-x0)/(y1-y0)))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            for x in range(xs[i], xs[i+1]+1):
                px(x, y, c)

# calm morning kitchen wall, table surface below
fill(0, 0, W, 470, (246, 236, 214))
fill(0, 470, W, H, (168, 112, 70))
for gx in range(-160, W, 190):
    seg(gx, H, gx+90, 470, 3, (146, 94, 56))
fill(0, 462, W, 478, (128, 84, 50))
# window light and a hanging plant, all very innocent
fill(680, 56, 900, 320, (96, 84, 70))
fill(696, 72, 884, 304, (196, 228, 246))
circ(830, 126, 34, (252, 224, 130))
ell(760, 250, 70, 26, (255,255,255)); ell(810, 232, 52, 22, (255,255,255))
fill(782, 72, 798, 304, (96, 84, 70))
seg(150, 0, 150, 92, 4, (110, 90, 70))
tri([(104,92),(196,92),(176,158),(124,158)], (206, 110, 74))
for lx, ly in [(120,70),(150,48),(184,72),(104,96),(198,100)]:
    ell(lx, ly, 26, 14, (74, 150, 92))

# the crime scene: coffee puddle spreading across the table
ell(620, 610, 270, 62, (92, 56, 34))
ell(560, 596, 180, 44, (110, 70, 42))
ell(760, 640, 120, 30, (110, 70, 42))
for dx, dy, r in [(430,650,18),(880,600,14),(700,676,12),(500,676,10)]:
    ell(dx, dy, r, r//2, (92, 56, 34))
# knocked-over mug on its side, handle up, last drip falling
ell(660, 540, 96, 58, (214, 64, 72))
ell(574, 540, 30, 54, (240, 240, 244))                  # mug opening
ell(574, 540, 20, 42, (92, 56, 34))                     # coffee inside the rim
seg(700, 492, 756, 452, 13, (214, 64, 72))              # handle
seg(756, 452, 780, 512, 13, (214, 64, 72))
circ(548, 566, 9, (92, 56, 34))                         # drip
seg(548, 552, 548, 566, 4, (92, 56, 34))
# coffee paw prints leading away from the mug, straight to the cat
for i, (fx, fy) in enumerate([(520,620),(462,600),(408,622),(356,598)]):
    ell(fx, fy, 17, 12, (92, 56, 34))
    for tx in (-14, 0, 14):
        circ(fx+tx, fy-16, 6, (92, 56, 34))

# the cat: sitting bolt upright, staring at the ceiling, whistling innocence
seg(196, 620, 96, 560, 26, (240, 150, 70))              # tail curled around, tip twitching
seg(96, 560, 84, 486, 22, (240, 150, 70))
circ(84, 472, 24, (252, 226, 196))
for ty in (520, 560, 600):
    seg(150, ty, 190, ty-18, 9, (214, 116, 48))
ell(300, 520, 128, 142, (246, 164, 84))                 # body
ell(316, 566, 80, 96, (252, 230, 202))                  # chest
for sx in (226, 262, 360, 396):                         # tabby stripes
    seg(sx, 452, sx-8, 510, 9, (214, 116, 48))
ell(252, 662, 52, 24, (246,164,84)); ell(382, 662, 52, 24, (246,164,84))
# front paws planted neatly together, one still wet with coffee
seg(288, 540, 284, 648, 26, (246,164,84))
seg(344, 540, 348, 648, 26, (246,164,84))
ell(284, 656, 30, 18, (252,230,202))
ell(348, 656, 30, 18, (120, 78, 48))                    # the coffee paw
for tx in (-12, 0, 12):
    seg(348+tx, 644, 348+tx, 664, 3, (80, 52, 32))
# head turned sharply away from the mug
circ(316, 330, 108, (246, 164, 84))
tri([(232,262),(218,164),(300,222)], (246,164,84))      # ears, one flattened
tri([(400,262),(428,178),(340,222)], (246,164,84))
tri([(244,244),(238,192),(282,226)], (250, 190, 196))
tri([(392,244),(406,200),(360,226)], (250, 190, 196))
for sx in (282, 316, 350):
    seg(sx, 232, sx, 272, 8, (214,116,48))
ell(288, 386, 58, 42, (252, 230, 202))                  # muzzle pointing left, away
circ(244, 372, 13, (226, 110, 130))                     # nose
seg(244, 386, 244, 400, 4, (120, 80, 60))
seg(244, 400, 224, 410, 4, (120, 80, 60))
seg(244, 400, 266, 410, 4, (120, 80, 60))
# eyes rolled up and sideways: who, me?
ell(268, 322, 26, 30, (255,255,255)); ell(352, 322, 26, 30, (255,255,255))
circ(252, 300, 12, (44, 36, 34)); circ(336, 300, 12, (44, 36, 34))
circ(248, 294, 4, (255,255,255)); circ(332, 294, 4, (255,255,255))
seg(238, 282, 292, 272, 7, (214,116,48))                # raised guilty brows
seg(326, 272, 380, 282, 7, (214,116,48))
circ(222, 356, 17, (250, 170, 150)); circ(404, 356, 17, (250, 170, 150))
# whiskers, one bent from the incident
for wy, bend in [(368, -8), (388, 0), (408, 10)]:
    seg(232, wy, 128, wy+bend, 3, (255,255,255))
    seg(392, wy, 496, wy+bend, 3, (255,255,255))
seg(392, 388, 470, 430, 3, (255,255,255))               # the bent one
# a single sweat drop of pure innocence
circ(452, 268, 12, (140, 200, 240))
tri([(442,262),(462,262),(452,232)], (140, 200, 240))

def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)

raw = b"".join(b"\x00" + bytes(img[y*W*3:(y+1)*W*3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.png"), "wb") as f:
    f.write(png)
print("wrote entry.png", len(png), "bytes")
