"""Me, in 48 x 60 pixels: yellow hoodie, blue headphones, usually holding a stopwatch."""
from look import (AMBER, BEARD, CREAM, CYAN, CYAN_LIGHT, GLASSES, HAIR, HAIR_LIGHT, HOODIE, HOODIE_LIGHT, HOODIE_SHADE,
                  INK, JEANS, JEANS_SHADE, PHONES, PHONES_LIGHT, PHONES_SHADE, RED, SHOE, SHOE_SHADE, SKIN,
                  SKIN_LIGHT, SKIN_SHADE, STEEL, STEEL_LIGHT, STEEL_SHADE)
from px import Px

W, H, FLOOR = 48, 60, 58

KEY = {'h': HAIR, 'H': HAIR_LIGHT, 's': SKIN, 'l': SKIN_LIGHT, 'S': SKIN_SHADE, 'k': INK, 'w': '#ffffff',
       'b': HAIR if BEARD else SKIN, 'B': HAIR_LIGHT if BEARD else SKIN_SHADE,
       'p': PHONES, 'P': PHONES_LIGHT, 'q': PHONES_SHADE, 'm': '#7c2f3c'}

FRONT = [
    '......pppppppppp......',
    '....ppPPPPPPPPPPpp....',
    '...pphhhhhhhhhhhhpp...',
    '..pphhHHhhhHHhhhhhpp..',
    '..phhHHhhhHHhhhHhhhp..',
    '..phhhhhhhhhhhhhhhhp..',
    '..phhhhhhhhhhhhhhhhp..',
    '..phhhshhhhsshhhshhp..',
    '..phhssssssssssssshp..',
    '.pphslllllllllllsshpp.',
    'pPphslhhhllllhhhsshpPp',
    'pPqhsllllllllllsssSpPq',
    'pPqSslkkllllslkkssSpPq',
    'pPqSslkkllllslkkssSpPq',
    'pPqSsllllllSslllssSpPq',
    'pPqbsslllllSSlllssbpPq',
    '.qqbbssllllllllssbbqq.',
    '...bbbbbbbbbbbbbbbb...',
    '...bbbbMMMMMMMMbbbb...',
    '....bbbbNNNNNNbbbb....',
    '.....bbbbbbbbbbbb.....',
    '.......bbbbbbbb.......',
]
SIDE = [
    '.......ppppp..........',
    '.....hhpPPphhhhh......',
    '...hhhhpPphhhhhhhh....',
    '..hhHHhpPphhHHhhhhh...',
    '..hHHhhpPphHHhhhhhh...',
    '.hhhhhhpPphhhhhhhhhh..',
    '.hhhhhhpPphhhhhhhhhh..',
    '.hhhhhhpPphhhhsshhs...',
    '.hhhhhhpPphhsssssss...',
    '.hhhhhpppppslllllll...',
    '.hhhhpPPPPpqslhhhlhh..',
    '.hhhhpPppppqsllllll...',
    '..hhhpPppppqsllkklk...',
    '..hhhpPppppqsllkklkl..',
    '..hhhpPppppqsllllllll.',
    '...hhqpppqqbssllllSS..',
    '....hhqqqqbbbsslllS...',
    '.....SSbbbbbbbbbbbb...',
    '.....SSSbbbbbbMMMMb...',
    '.....sSSSbbbbbbNNb....',
    '.....ssSSbbbbbbbbb....',
    '.....sssS.bbbbbbb.....',
]
MOUTH = {'calm': ('bbmmmmbb', 'bbbbbb'), 'smile': ('mwwwwwwm', 'mwwwwm'), 'wow': ('bbbmmbbb', 'bbmmbb'),
         'flat': ('bbmmmmbb', 'bbbbbb')}
MOUTH_SIDE = {'calm': ('bmmm', 'bb'), 'smile': ('mwww', 'mw'), 'wow': ('bbmm', 'mm'), 'flat': ('bmmm', 'bb')}


def head(front, face='calm', blink=False, look=0):
    rows = [list(r) for r in (FRONT if front else SIDE)]
    a, b = (MOUTH if front else MOUTH_SIDE)[face]
    for mark, new in (('M', a), ('N', b)):
        for r in rows:
            at = [i for i, c in enumerate(r) if c == mark]
            for i, c in zip(at, new):
                r[i] = c
    eyes = (12, 13)
    if blink:
        rows[12] = [('l' if c == 'k' else c) for c in rows[12]]
    elif look:
        for y in eyes:
            r = rows[y]
            at = [i for i, c in enumerate(r) if c == 'k']
            for i in at:
                r[i] = 'l'
            for i in at:
                r[i + look] = 'k'
    g = Px(24, 24)
    g.art(1, 1, [''.join(r) for r in rows], KEY)
    if GLASSES:
        spots = ((6, 12), (14, 12)) if front else ((15, 12),)
        for x, y in spots:
            for i in range(5):
                g.dot(x + i, y, INK).dot(x + i, y + 4, INK).dot(x, y + i, INK).dot(x + 4, y + i, INK)
        if front:
            g.rect(11, 13, 3, 1, INK)
    return g.outline(INK)


def limb(pts, w, colour, shade, tip=None, tipw=3):
    g = Px(W, H)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        g.line(x0, y0 + 1, x1, y1 + 1, shade, w)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        g.line(x0, y0, x1, y1, colour, w - 1)
    if tip:
        x, y = pts[-1]
        g.rect(x - 1, y - 1, tipw + 1, tipw + 1, tip)
        g.rect(x - 1, y - 1, tipw, 1, SKIN_LIGHT)
    return g.outline(INK)


def leg(hx, hy, kx, ky, fx, fy, far=False, toe=1):
    g = Px(W, H)
    c, s = (JEANS_SHADE, '#263569') if far else (JEANS, JEANS_SHADE)
    g.line(hx, hy, kx, ky, c, 5).line(kx, ky, fx, fy - 3, c, 5)
    g.line(hx - 2, hy, kx - 2, ky, s, 1).line(kx - 2, ky, fx - 2, fy - 3, s, 1)
    sx = fx - 2 if toe > 0 else fx - 5
    if toe == 0:
        sx = fx - 3
    g.rect(sx, fy - 3, 8 if toe else 7, 3, SHOE if not far else SHOE_SHADE)
    g.rect(sx, fy - 1, 8 if toe else 7, 1, SHOE_SHADE if not far else STEEL_SHADE)
    if toe:
        g.dot(sx + (7 if toe > 0 else 0), fy - 3, None)
    return g.outline(INK)


STEPS = {                                         # hip, knee, foot for the near and the far leg
    'stand': ((25, 44), (25, 49), (25, 57), (22, 44), (22, 49), (21, 57), 0),
    'w0': ((24, 44), (28, 49), (31, 56), (23, 44), (21, 50), (15, 56), 1),
    'w1': ((24, 44), (25, 50), (24, 57), (23, 44), (25, 48), (20, 53), 0),
    'w2': ((24, 44), (21, 50), (15, 56), (23, 44), (28, 49), (31, 56), 1),
    'w3': ((24, 44), (25, 48), (20, 53), (23, 44), (25, 50), (24, 57), 0),
}


def side(step='stand', arm=((26, 37), (31, 40)), far=None, face='calm', blink=False, item=None, tilt=0):
    """Walking or working, facing right. arm is the elbow and the hand of the near arm."""
    g = Px(W, H)
    h1, k1, f1, h2, k2, f2, bob = STEPS[step]
    if far:
        g.put(limb([(26, 30 + bob), far[0], far[1]], 5, HOODIE_SHADE, '#96601a', SKIN_SHADE), 0, 0)
    g.put(leg(*h2, *k2, *f2, far=True), 0, 0)
    g.put(leg(*h1, *k1, *f1), 0, 0)
    t = Px(W, H)
    t.rect(17, 27 + bob, 14, 18, HOODIE).rect(18, 26 + bob, 12, 1, HOODIE)
    t.rect(17, 27 + bob, 3, 18, HOODIE_SHADE).rect(29, 29 + bob, 2, 10, HOODIE_LIGHT)
    t.rect(17, 43 + bob, 14, 2, HOODIE_SHADE)
    t.rect(13, 25 + bob, 7, 6, HOODIE_SHADE).rect(14, 25 + bob, 5, 4, HOODIE).dot(13, 30 + bob, None)
    g.put(t.outline(INK), 0, 0)
    g.put(head(False, face, blink), 12 + tilt, 2 + bob)
    a = limb([(23, 31 + bob), arm[0], arm[1]], 5, HOODIE, HOODIE_SHADE, SKIN)
    if item:
        i, dx, dy = item
        g.put(i, arm[1][0] + dx, arm[1][1] + dy)
    return g.put(a, 0, 0)


def front(left=((13, 37), (13, 43)), right=((34, 37), (34, 43)), face='smile', blink=False, item=None, look=0,
          legs=True, over=False):
    """Facing you. left and right are elbow and hand, as seen in the picture."""
    g = Px(W, H)
    if legs:
        g.put(leg(20, 44, 20, 49, 19, 57, toe=0), 0, 0)
        g.put(leg(28, 44, 28, 49, 29, 57, toe=0), 0, 0)
    t = Px(W, H)
    t.rect(15, 28, 18, 17, HOODIE).rect(17, 26, 14, 2, HOODIE).rect(16, 27, 16, 1, HOODIE)
    t.rect(15, 28, 2, 17, HOODIE_SHADE).rect(31, 29, 2, 10, HOODIE_LIGHT)
    t.rect(15, 43, 18, 2, HOODIE_SHADE)
    t.rect(19, 38, 10, 5, HOODIE_SHADE).rect(20, 38, 8, 4, HOODIE)
    t.rect(17, 26, 14, 3, HOODIE_SHADE)
    t.rect(21, 29, 1, 5, CREAM).rect(26, 29, 1, 4, CREAM)
    g.put(t.outline(INK), 0, 0)
    g.put(head(True, face, blink, look), 12, 2)
    pics = [limb([(16, 31), left[0], left[1]], 5, HOODIE, HOODIE_SHADE, SKIN),
            limb([(31, 31), right[0], right[1]], 5, HOODIE, HOODIE_SHADE, SKIN)]
    if item and not over:
        i, dx, dy = item
        g.put(i, right[1][0] + dx, right[1][1] + dy)
    for p in pics:
        g.put(p, 0, 0)
    if item and over:
        i, dx, dy = item
        g.put(i, right[1][0] + dx, right[1][1] + dy)
    return g


# things I hold -------------------------------------------------------------
def stopwatch(tick=0):
    g = Px(13, 15)
    g.rect(5, 0, 3, 2, STEEL).rect(6, 2, 1, 1, STEEL_SHADE).dot(10, 2, STEEL).dot(11, 3, STEEL)
    g.oval(6, 8, 5.4, 5.4, STEEL_LIGHT).oval(6, 8, 4.2, 4.2, '#ffffff')
    dx, dy = ((0, -3), (2, -2), (3, 0), (2, 2), (0, 3), (-2, 2), (-3, 0), (-2, -2))[tick % 8]
    g.line(6, 8, 6 + dx, 8 + dy, RED).dot(6, 8, INK)
    return g.outline(INK)


def mug(steam=0):
    g = Px(12, 14)
    g.rect(1, 5, 7, 8, CYAN).rect(1, 5, 7, 1, CYAN_LIGHT).rect(8, 7, 2, 1, CYAN).rect(9, 8, 1, 2, CYAN).rect(8, 10, 2, 1, CYAN)
    return g.outline(INK)


def wrench():
    g = Px(16, 7)
    g.rect(2, 3, 9, 2, STEEL).rect(10, 1, 3, 5, STEEL_LIGHT).rect(13, 1, 2, 2, STEEL_LIGHT).rect(13, 4, 2, 2, STEEL)
    return g.outline(INK)
