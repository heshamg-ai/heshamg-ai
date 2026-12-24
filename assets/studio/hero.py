"""Picture 1: a forward deployed engineer at work. Ask, measure, find the slow step, add a small agent, test it, ship it."""
import math

import me
from font import SMALL, centre, text_width, write
from look import *
from px import Px, mix
from scene import Scene, every

T, STILL = 28, 21.4
MEASURE, FOUND, FIX, TEST, FAST, NEXT, OUT = 4, 8.2, 12.2, 14.7, 17.8, 22.8, 26.4
WALL, WALL2, SEAM = '#3a3a86', '#45469a', '#30306f'
RAW = ((AMBER, AMBER_LIGHT, AMBER_SHADE), (RED, RED_LIGHT, RED_SHADE), (VIOLET, VIOLET_LIGHT, '#5a3fae'),
       (AMBER, AMBER_LIGHT, AMBER_SHADE), (VIOLET, VIOLET_LIGHT, '#5a3fae'))


def cube(c, x=0, y=0, g=None):
    g = g or Px(9, 9)
    base, light, shade = c
    return g.rect(x, y, 8, 8, base).rect(x, y, 8, 2, light).rect(x, y, 2, 8, light).rect(x + 6, y + 2, 2, 6, shade) \
        .rect(x + 2, y + 6, 6, 2, shade)


def chiplet(x, y, g):
    for i in (1, 4):
        g.rect(x, y + i + 1, 8, 1, AMBER_LIGHT).rect(x + i + 1, y, 1, 8, AMBER_LIGHT)
    return g.rect(x + 1, y + 1, 6, 6, CYAN).rect(x + 1, y + 1, 6, 1, CYAN_LIGHT).rect(x + 3, y + 3, 2, 2, INK)


# the name plate: a chip with its lid open, and me on the die -----------------
def chip(w, h, tall):
    g = Px(w + 12, h + 2)
    body, edge, lit = '#1f1d38', INK, '#3b3862'
    for y in range(10, h - 8, 12):
        for x, d in ((0, 0), (w + 5, 1)):
            g.rect(x, y, 7, 6, STEEL).rect(x, y, 7, 2, STEEL_LIGHT).rect(x, y + 5, 7, 1, STEEL_SHADE)
            g.rect(x if not d else x + 6, y, 1, 6, STEEL_SHADE)
    g.box(6, 0, w, h, body, edge, 2).rect(8, 1, w - 4, 1, lit).rect(7, 2, 1, h - 4, lit)
    g.rect(8, h - 3, w - 4, 2, '#15132a')
    g.oval(13, 7, 2, 2, lit)
    dx, dy = (6 + w // 2 - 20, 8) if not tall else (13, 15)
    dw, dh = 40, 34
    for i in range(6):                                                    # bond wires
        x = dx + 3 + i * 7
        g.dot(x, dy - 3, AMBER_LIGHT).dot(x, dy - 2, AMBER).dot(x, dy - 1, AMBER)
        g.dot(x, dy + dh + 2, AMBER_LIGHT).dot(x, dy + dh + 1, AMBER).dot(x, dy + dh, AMBER)
    for i in range(4):
        y = dy + 4 + i * 8
        g.rect(dx - 3, y, 3, 1, AMBER).dot(dx - 3, y, AMBER_LIGHT).rect(dx + dw, y, 3, 1, AMBER).dot(dx + dw + 2, y, AMBER_LIGHT)
    die = Px(dw - 2, dh - 2, '#1f7f9e')
    for y in range(0, dh, 4):
        for x in range(0, dw, 4):
            die.rect(x, y, 3, 3, (CYAN_SHADE, '#2390ab', '#1b6f92')[(x * 7 + y * 3 + x * y) % 3])
    me_ = me.front(face='smile')
    die.put(me_, (dw - 2) // 2 - 24, 4)
    g.rect(dx, dy, dw, dh, INK).put(die, dx + 1, dy + 1)
    title, small = ('AI Forward Deployed', 'Engineer'), ('Infineon', 'MSc @ TU Munich')
    if tall:
        x = dx + dw + 7
        write(g, x, 22, 'Hesham Ghonim', CREAM)
        for t, y in zip(title + small, (33, 41, 51, 60)):
            write(g, x + 1, y, t, AMBER_LIGHT if t in title else '#a9a6d6', SMALL)
        return g
    centre(g, 6, w + 6, 58, 'Hesham', CREAM)
    centre(g, 6, w + 6, 70, 'Ghonim', CREAM)
    for t, y in zip(title + small, (81, 89, 100, 109)):
        centre(g, 6, w + 6, y, t, AMBER_LIGHT if t in title else '#a9a6d6', SMALL)
    g.rect(16, 113, w - 20, 1, lit)
    centre(g, 6, w + 6, 121, 'LOT  MUC-CAI', '#6e6ba3', SMALL)
    return g


# the room --------------------------------------------------------------------
RW, RH, FLOOR = 178, 146, 138
PIPE = 60                                         # top of the glass pipe
MX = 104                                          # the machine


def room(w, x0):
    """Wall and floor over the full picture; x0 is where the room starts."""
    g = Px(w, RH, WALL)
    for x in range(x0 % 36 - 36, w, 36):
        g.rect(x, 0, 1, FLOOR - 6, SEAM)
        g.rect(x + 1, 0, 1, FLOOR - 6, WALL2)
        for y in (5, 50, 100):
            g.dot(x + 4, y, '#6a6dc0').dot(x + 32, y, '#6a6dc0')
    g.rect(0, 46, w, 1, SEAM).rect(0, 47, w, 1, WALL2)
    g.rect(0, FLOOR - 14, w, 6, SEAM)
    for x in range(-8, w, 12):                                            # hazard stripe
        g.poly([(x, FLOOR - 9), (x + 5, FLOOR - 14), (x + 10, FLOOR - 14), (x + 5, FLOOR - 9)], '#5b5cb0')
    g.rect(0, FLOOR - 8, w, RH - FLOOR + 8, '#232252').rect(0, FLOOR - 8, w, 1, INK)
    for x in range(x0 % 24 - 24, w, 24):
        g.rect(x, FLOOR - 7, 1, 20, '#2f2e68')
    g.rect(0, FLOOR - 1, w, 1, '#2f2e68')
    return g


def pipe_back():
    g = Px(RW, 14)
    g.rect(0, 0, MX + 2, 14, '#15304f').rect(0, 0, MX + 2, 1, INK).rect(0, 13, MX + 2, 1, INK)
    return g


def pipe_front():
    g = Px(RW, 18)
    g.rect(0, 4, MX, 1, '#7fd0df')
    for x in (4, 42, 80):
        g.box(x, 0, 7, 18, STEEL, INK).rect(x + 1, 1, 2, 16, STEEL_LIGHT).rect(x + 5, 1, 1, 16, STEEL_SHADE)
    return g


def machine(mode, turn=0):
    g = Px(48, 88)
    a, b, c = {'slow': ('#b9415d', '#e4687a', '#7c2850'), 'test': ('#c98330', '#f0b45c', '#8a5226'),
               'live': (GREEN_SHADE, '#3fae7b', '#18604f')}[mode]
    g.rect(8, 74, 5, 11, STEEL_SHADE).rect(30, 74, 5, 11, STEEL_SHADE).rect(5, 83, 11, 3, STEEL).rect(27, 83, 11, 3, STEEL)
    g.rect(2, 14, 38, 62, a).rect(2, 14, 38, 3, b).rect(2, 14, 3, 62, b).rect(36, 17, 4, 59, c).rect(2, 72, 38, 4, c)
    g.rect(12, 6, 8, 8, STEEL).rect(12, 6, 2, 8, STEEL_LIGHT).rect(11, 4, 10, 3, STEEL_LIGHT)
    g.outline(INK)
    g.box(9, 21, 25, 15, '#1a1836', INK)
    if mode == 'slow':                                                    # a sleepy face for the slow step
        o = turn % 2
        g.rect(14, 27 + o, 5, 1, AMBER_LIGHT).rect(24, 27 + o, 5, 1, AMBER_LIGHT).rect(19, 31, 5, 1, AMBER_LIGHT)
    elif mode == 'test':                                                  # the agent moved in, it still has to prove itself
        g.rect(15 + turn % 2 * 2, 25, 3, 4, AMBER_LIGHT).rect(23 + turn % 2 * 2, 25, 3, 4, AMBER_LIGHT).rect(19, 32, 5, 1, AMBER_LIGHT)
    else:
        g.rect(15, 25, 3, 4, GREEN_LIGHT).rect(25, 25, 3, 4, GREEN_LIGHT)
        g.dot(17, 31, GREEN_LIGHT).rect(18, 32, 7, 1, GREEN_LIGHT).dot(25, 31, GREEN_LIGHT)
    for i in range(3):
        g.rect(22, 60 + i * 4, 13, 2, c)
    return g


def wheel(turn):
    g = Px(17, 17)
    g.oval(8, 8, 7, 7, AMBER).oval(8, 8, 4.6, 4.6, None)
    for k in range(3):
        a = math.pi * k / 3 + turn * math.pi / 12
        g.line(8 - 5 * math.cos(a), 8 - 5 * math.sin(a), 8 + 5 * math.cos(a), 8 + 5 * math.sin(a), AMBER, 1)
    a = turn * math.pi / 6
    g.rect(round(8 + 6 * math.cos(a)) - 1, round(8 + 6 * math.sin(a)) - 1, 2, 2, AMBER_LIGHT)
    g.rect(7, 7, 3, 3, AMBER_SHADE)
    return g.outline(INK)


SCREEN = (66, 40)
FLAME = [[(0, 60, 0)], [(0, 9, 1), (10, 44, 2), (55, 5, 1)], [(0, 6, 3), (10, 40, 2), (51, 3, 3)],
         [(1, 4, 1), (10, 38, 2)], [(10, 5, 3), (16, 32, 4)]]
AFTER = [[(0, 24, 0)], [(0, 9, 1), (10, 7, 5), (18, 6, 1)], [(0, 6, 3), (10, 5, 5), (18, 4, 3)], [(1, 4, 1), (10, 4, 5)],
         [(10, 2, 3)]]


def screen(mode, k=0):
    g = Px(*SCREEN)
    g.box(0, 0, 66, 40, '#101a38', INK, 2)
    cols = [NIGHT4, AMBER, '#f0713f', AMBER_LIGHT, RED, GREEN]
    if mode == 'wait':
        centre(g, 0, 66, 20, 'running' + '.' * (k % 4), STEEL, SMALL)
        g.rect(12, 26, 42, 4, NIGHT2).rect(12, 26, 3 + k % 4, 4, RED)
        return g
    if mode == 'test':                                                    # ten checks, one fails first and gets fixed
        centre(g, 0, 66, 10, f'TESTS {k - (6 < k < 10)}/10', GREEN_LIGHT if k == 10 else CREAM, SMALL)
        for i in range(10):
            x, y = 7 + i % 5 * 11, 14 + i // 5 * 11
            ok = i < k and not (i == 6 and k < 10)
            bad = i == 6 and 6 < k < 10
            g.box(x, y, 9, 9, GREEN if ok else RED if bad else NIGHT2, INK, 1)
            if ok:
                g.line(x + 2, y + 4, x + 3, y + 5, INK).line(x + 3, y + 5, x + 6, y + 2, INK)
            if bad:
                g.line(x + 2, y + 2, x + 6, y + 6, INK).line(x + 6, y + 2, x + 2, y + 6, INK)
        return g
    data = AFTER if mode == 'after' else FLAME
    rows = len(data) if mode != 'grow' else k
    for i, r in enumerate(data[:rows]):
        for x, w, c in r:
            col = cols[c]
            if mode == 'flash' and c == 4 and k % 2:
                col = '#ffffff'
            g.rect(3 + x, 32 - i * 6, w, 5, col)
            g.rect(3 + x, 32 - i * 6, w, 1, mix(col, '#ffffff', .35))
    if mode == 'after':
        g.line(43, 17, 47, 21, GREEN, 3).line(47, 21, 56, 10, GREEN, 3)
    if mode == 'flash' and k % 2 == 0:
        g.rect(18, 7, 34, 1, CREAM).rect(18, 13, 34, 1, CREAM).rect(18, 7, 1, 7, CREAM).rect(51, 7, 1, 7, CREAM)
    return g


def gauge(k):
    """k from 0 (slow) to 12 (fast)."""
    g = Px(38, 30)
    g.oval(18, 18, 17.5, 17.5, INK).oval(18, 18, 16, 16, CREAM)
    for i in range(49):
        a = math.pi * (1 + i / 48)
        c = RED if i < 17 else AMBER if i < 32 else GREEN
        for r in (12, 13, 14):
            g.dot(round(18 + r * math.cos(a)), round(18 + r * math.sin(a)), c)
    a = math.pi * (1.06 + .88 * k / 12)
    g.line(18, 18, 18 + 11 * math.cos(a), 18 + 11 * math.sin(a), INK, 1)
    g.oval(18, 18, 2, 2, INK)
    g.rect(0, 21, 38, 9, None)
    g.box(4, 20, 29, 9, INK, INK)
    centre(g, 4, 33, 27, 'SLOW' if k < 6 else 'FAST', RED_LIGHT if k < 6 else GREEN_LIGHT, SMALL)
    return g


def tank(level):
    g = Px(36, 62)
    g.box(3, 4, 30, 56, '#15304f', INK)
    n = 0
    for j in range(5):
        for i in range(3):
            if n < level:
                chiplet(5 + i * 9, 49 - j * 9, g)
            n += 1
    g.rect(5, 6, 1, 52, '#7fd0df').rect(30, 6, 1, 52, '#2c5a7c')
    g.box(0, 0, 36, 6, STEEL, INK).rect(1, 1, 34, 1, STEEL_LIGHT)
    g.box(0, 57, 36, 5, STEEL_SHADE, INK)
    return g


def lamp(on, c=RED, light='#ffd0c0', dark=RED_SHADE):
    g = Px(16, 12)
    g.rect(5, 0, 6, 3, STEEL).rect(3, 3, 10, 6, c if on else dark).rect(5, 9, 6, 1, c if on else dark)
    g.rect(4, 4, 2, 4, light if on else c)
    return g.outline(INK)


def puff(k):
    g = Px(16, 16)
    r = (2, 3, 4, 3)[k]
    y = (13, 10, 6, 3)[k]
    g.oval(8, y, r, r, (CREAM, STEEL_LIGHT, STEEL, STEEL_SHADE)[k])
    return g


def spark(k):
    g = Px(20, 20)
    for i in range(6):
        a = i * math.pi / 3 + k * .5
        r0, r1 = (3, 6) if k % 2 else (6, 9)
        g.line(10 + r0 * math.cos(a), 10 + r0 * math.sin(a), 10 + r1 * math.cos(a), 10 + r1 * math.sin(a),
               AMBER_LIGHT if i % 2 else '#ffffff')
    return g


def minibot(eyes=0):
    g = Px(17, 18)
    g.rect(8, 1, 1, 3, STEEL).rect(7, 0, 3, 2, AMBER)
    g.rect(2, 5, 13, 10, VIOLET).rect(3, 4, 11, 12, VIOLET).rect(3, 4, 11, 1, VIOLET_LIGHT).rect(13, 6, 2, 9, '#5a3fae')
    g.outline(INK).rect(4, 7, 9, 6, '#17153a')
    return g.rect(6, 8 + eyes, 1, 3 - eyes, GREEN_LIGHT).rect(10, 8 + eyes, 1, 3 - eyes, GREEN_LIGHT)


def designer(left, right, face='flat', blink=False, look=0):
    """The person who has the problem: a chip designer in a white coat."""
    rows = []
    for y, r in enumerate(me.FRONT):
        r = list(r)
        for x, c in enumerate(r):
            if c in 'pPq':
                r[x] = 'h' if y < 9 else '.' if x in (0, 1, 20, 21) else 'S' if y > 10 else 'h'
            elif c == 'b':
                r[x] = 's' if y > 18 or x < 5 or x > 16 else 'l'
        rows.append(''.join(r))
    rows[0] = '....hh.hhhh.hhh.hh....'
    rows[1] = '...hHHhhHHhhhHHhhhh...'
    new = {'FRONT': rows, 'GLASSES': True, 'HOODIE': '#eceffb', 'HOODIE_LIGHT': '#ffffff', 'HOODIE_SHADE': '#aab2d8',
           'JEANS': '#4a4668', 'JEANS_SHADE': '#34314e', 'CREAM': '#5b8fd6',
           'KEY': {**me.KEY, 'h': '#d08f3a', 'H': '#f2bd62', 'b': '#e9b48c', 's': '#e9b48c', 'l': '#f8d3ac', 'S': '#c98a66'}}
    old = {k: getattr(me, k) for k in new}
    for k, v in new.items():
        setattr(me, k, v)
    g = me.front(left=left, right=right, face=face, blink=blink, look=look)
    for k, v in old.items():
        setattr(me, k, v)
    return g


def bubble(k):
    g = Px(21, 14)
    g.box(0, 0, 21, 11, CREAM, INK, 2).rect(4, 10, 4, 1, CREAM).rect(4, 11, 3, 1, CREAM).rect(3, 11, 1, 2, INK).rect(4, 12, 2, 1, INK).rect(6, 11, 1, 1, INK)
    for i in range(3):
        g.rect(5 + i * 4, 5 - (1 if i == k else 0), 2, 2, RED if i == k else STEEL_SHADE)
    return g


def client(s):
    """He is stuck first and happy later."""
    down = ((13, 37), (13, 43)), ((34, 37), (34, 43))
    worry = [designer(((9, 30), (13, 20)), ((38, 30), (34, 20)), 'flat'), designer(((9, 29), (13, 19)), ((38, 29), (34, 19)), 'flat')]
    show = [designer(down[0], ((38, 32), (44, 27)), 'wow', look=1), designer(down[0], ((38, 32), (44, 26)), 'flat', look=1)]
    wait = [designer(*down, 'flat', look=1), designer(*down, 'flat', blink=True)]
    joy = [designer(((10, 33), (8, 23)), ((37, 33), (39, 23)), 'smile'), designer(((10, 34), (7, 26)), ((37, 34), (40, 26)), 'smile')]
    calm = [designer(*down, 'smile', look=1), designer(*down, 'smile', blink=True)]
    frames = worry + show + wait + joy + calm
    cues = every(0, 1.6, .3, [0, 1]) + every(1.6, MEASURE, .35, [2, 3])
    for a, b, f in ((MEASURE, FAST, 4), (FAST + 2.6, T, 8)):
        t = a
        while t < b:
            cues += [(t, f), (round(t + 2.1, 2), f + 1), (round(t + 2.25, 2), f)]
            t = round(t + 2.6, 2)
    cues = [c for c in cues if c[0] < FAST or c[0] >= FAST + 2.6] + every(FAST, FAST + 2.6, .22, [6, 7])
    return s.film(-1, FLOOR - me.FLOOR + 1, frames, sorted(cues))


def act(s):
    """Everything I do, as one flip-book with a path."""
    walk = [me.side(f'w{i}', arm=a, face='calm') for i, a in
            enumerate((((26, 37), (30, 39)), ((24, 37), (27, 41)), ((21, 37), (22, 42)), ((24, 37), (27, 41))))]
    idle = [me.side('stand', arm=((24, 37), (27, 42)), face='wow'), me.side('stand', arm=((24, 37), (27, 42)), blink=True)]
    clock = [me.side('stand', arm=((28, 36), (34, 32)), item=(me.stopwatch(i), -2, -13), face='flat') for i in range(8)]
    point = [me.side('stand', arm=((30, 31), (37, 25 + i)), far=((26, 38), (28, 42)), face='wow') for i in (0, 1)]
    turn = [me.side('stand', arm=((30, 36), (38, 33)), far=((30, 40), (38, 40)), face='flat'),
            me.side('stand', arm=((30, 38), (38, 40)), far=((30, 35), (38, 33)), face='flat', tilt=1)]
    cheer = [me.front(left=((10, 33), (9, 24)), right=((37, 33), (38, 24))),
             me.front(left=((10, 34), (8, 26)), right=((37, 34), (39, 26)))]
    drink = [me.front(right=((37, 37), (37, 34)), item=(me.mug(), -3, -9)),
             me.front(right=((37, 37), (37, 34)), item=(me.mug(), -3, -9), blink=True),
             me.front(right=((37, 35), (29, 25)), item=(me.mug(), -5, -8), blink=True, over=True)]
    back = [f.flip() for f in walk]
    bot = [me.side('stand', arm=((29, 36), (34, 35)), item=(minibot(i), -7, -17), face='smile') for i in (0, 2)]
    open_ = [me.side('stand', arm=((30, 32), (37, 27)), face='smile')]
    frames = walk + idle + clock + point + turn + cheer + drink + back + bot + open_
    W, I, C, P, U, H, D, B, R, O = 0, 4, 6, 14, 16, 18, 20, 23, 27, 29
    cues = every(0, 3.1, .13, [W, W + 1, W + 2, W + 3]) + [(3.1, I), (3.7, I + 1), (3.85, I)]
    cues += every(MEASURE, FOUND, .25, [C + i for i in range(8)]) + every(FOUND, FIX, .4, [P, P + 1])
    cues += [(FIX, R), (FIX + .8, R + 1), (FIX + .95, R), (FIX + 1.4, O)] + every(FIX + 1.8, TEST - .1, .2, [U, U + 1])
    cues += every(TEST - .1, FAST, .25, [C + i for i in range(8)]) + every(FAST, FAST + 2, .22, [H, H + 1])
    t = FAST + 2
    cues += [(t, D), (t + .9, D + 1), (t + 1.05, D), (t + 1.8, D + 2), (NEXT, D), (NEXT + 1, D + 1), (NEXT + 1.15, D),
             (NEXT + 1.9, D + 2), (NEXT + 2.6, D)]
    cues += every(OUT, T, .13, [B, B + 1, B + 2, B + 3])
    path = s.go((0, -52, 0), (.2, -52, 0), (3.1, 62, 0), (FAST, 62, 0), (FAST + .3, 52, 0), (OUT, 52, 0), (T, -40, 0))
    y = FLOOR - me.FLOOR + 1
    fly = s.go((0, 89, 98), (FIX + 1.4, 89, 98), (FIX + 1.8, 117, 73), (T, 117, 73))
    return s.group(path, s.film(0, y, frames, cues)) + s.group(s.when((FIX + 1.4, FIX + 1.8)), s.group(fly, minibot()))


def build(path, tall=False):
    w = 180 if tall else 282
    ox, oy = (1, 74) if tall else (104, 0)
    bar = 36 if tall else 22
    s = Scene(w, oy + RH + bar, T, STILL,
              'Hesham Ghonim, AI Forward Deployed Engineer at Infineon. A chip designer is stuck with a slow machine. I ask what slows '
              'him down, measure it, find the one step that eats all the time, put a small AI agent there, test it, and ship it. '
              'The chips start to flow.')
    A = s.at
    if tall:
        s.add(Px(w, oy, NIGHT))
    s.add(A(0, oy, room(w, ox)))
    inside = []

    # behind the glass: a jam first, a stream later
    jam = Px(140, 9)
    for i in range(14):
        cube(RAW[i % 5], i * 10, 0, jam)
    fast = Px(200, 9)
    for i in range(10):
        cube(RAW[i % 5], i * 20, 0, fast)
        fast.rect(i * 20 - 9, 2, 7, 1, '#5fa8c4').rect(i * 20 - 7, 5, 5, 1, '#5fa8c4')
    slow, quick = s.when((0, FAST)), s.when((FAST, T))
    inside.append(A(0, PIPE, pipe_back()))
    inside.append(s.window(0, PIPE + 3, MX + 2, 9, A(-50, 0, s.group(slow, s.group(s.slide(50, 0, 12, 25), jam)))
                           + A(-100, 0, s.group(quick, s.group(s.slide(100, 0, 1.1), fast)))))
    inside.append(A(0, PIPE - 2, pipe_front()))

    # wall: screen, gauge, lamp
    fr = [screen('wait', i) for i in range(4)] + [screen('grow', i) for i in range(1, 6)] + \
         [screen('flash', 0), screen('flash', 1), screen('after')] + [screen('test', i) for i in range(11)]
    cues = every(0, MEASURE + .6, .4, [0, 1, 2, 3]) + [(MEASURE + .6 + i * .55, 4 + i) for i in range(5)] + \
        every(FOUND, FOUND + 2.4, .24, [9, 10]) + [(FOUND + 2.4, 9)] + \
        [(TEST - .3 + i * .26, 12 + i) for i in range(11)] + [(FAST + .3, 11)]
    inside.append(s.at(33, 8, s.film(0, 0, fr, cues)))
    needle = [gauge(i) for i in range(13)]
    cues = every(0, FAST, .5, [1, 0, 1, 2]) + [(FAST + .1 * i, i) for i in range(2, 12)] + \
        every(FAST + 1.2, T, .3, [11, 12, 11, 10])
    inside.append(s.film(122, 12, needle, cues))
    inside.append(s.film(9, 0, [lamp(0), lamp(1), lamp(1, GREEN, GREEN_LIGHT)], every(0, FAST, .5, [1, 0]) + [(FAST, 2)]))

    # out pipe and tank
    out = Px(24, 20)
    out.rect(0, 2, 19, 9, STEEL).rect(10, 2, 9, 17, STEEL).rect(0, 3, 17, 2, STEEL_LIGHT).rect(11, 5, 2, 14, STEEL_LIGHT)
    out.rect(17, 5, 2, 14, STEEL_SHADE).rect(0, 9, 10, 2, STEEL_SHADE).dot(18, 2, None)
    inside.append(A(MX + 39, 59, out.outline(INK)))
    levels = [tank(i) for i in range(16)]
    cues = [(0, 1), (6, 2), (13, 3)] + [(FAST + .4 + i * .36, 3 + i) for i in range(13)]
    inside.append(s.film(RW - 37, FLOOR - 61, levels, cues))

    # the machine
    faces = [machine('slow', 0), machine('slow', 1), machine('test', 0), machine('test', 1), machine('live')]
    inside.append(s.film(MX, PIPE - 7, faces, every(0, FIX + 1.8, .8, [0, 1]) + every(FIX + 1.8, FAST, .4, [2, 3]) + [(FAST, 4)]))
    inside.append(A(MX + 8, PIPE - 19, s.group(slow, s.spin(0, 0, [puff(i) for i in range(4)], 1.2))))
    turns = [wheel(i) for i in range(12)]
    inside.append(s.film(MX - 2, 104, turns, [(0, 0)] + every(FIX + 1.8, TEST - .1, .1, list(range(12))) + [(TEST - .1, 3)]))

    # light: red pulse while it is slow, dim edges, a wipe between the loops
    red = s.level(*[(t, .08 if t % 2 == 0 else .03) for t in range(int(FAST))], (FAST, 0))
    cover = lambda c, cls: f'<path class="{cls}" fill="{c}" d="M0 0h{w}v{RH}h-{w}z"/>'
    s.add(A(ox, oy, *inside))
    s.add(A(0, oy, cover(INK, s.level((0, .3), (FAST, .2), (FAST + .2, .1), (FAST + .4, 0)))))
    s.add(A(0, oy, cover('#ff2f4f', red)))
    s.add(A(ox, oy, client(s)))
    s.add(A(ox + 38, oy + 77, s.group(s.when((.4, 1.5), (2.7, 3.9)), s.spin(0, 0, [bubble(i) for i in range(3)], .9))))
    s.add(A(ox, oy, act(s)))
    s.add(A(ox + MX - 4, oy + 102, s.group(s.when((FIX + 1.8, TEST - .1), (FAST - .2, FAST + .3)),
                                          s.spin(0, 0, [spark(0), spark(1)], .2))))

    s.add(A(0, oy, cover(INK, s.level((0, .75), (.15, .5), (.3, .25), (.45, 0), (T - .6, .25), (T - .4, .5), (T - .2, .75)))))

    # the plate stands in front of the room
    if tall:
        s.add(A(3, 3, chip(162, 66, True)))
    else:
        s.add(A(2, 5, chip(92, 128, False)))

    # captions
    y = oy + RH
    s.add(A(0, y, Px(w, bar, INK).rect(0, 0, w, 1, NIGHT4)))
    s.add(A(5, y + 4, me.stopwatch(1)))
    two = lambda a, b, gap=' ': [a, b] if tall else [a + gap + b]
    lines = [(.6, MEASURE, two('What is', 'slowing you down?')), (MEASURE + .1, FOUND, two("Don't guess.", 'Measure it.')),
             (FOUND + .1, FIX, two('There. One step', 'eats all the time.')), (FIX + .1, TEST - .1, two('A small agent', 'can do this.')),
             (TEST, FAST + .2, two('Test it first.', 'Then ship it.')), (FAST + .4, NEXT, two('Same chip.', 'Less waiting.')),
             (NEXT + .1, T - .7, ["Okay. Who's next?"])]
    for a, b, text in lines:
        s.add(s.say(24, y + 16, text, a, b, CREAM, INK, AMBER))
    return s.save(path)


if __name__ == '__main__':
    print(build('../hero.svg'), build('../hero-small.svg', True))
