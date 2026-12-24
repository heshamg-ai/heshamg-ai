"""Picture 4: a roof between my two cities. Munich on the left, Cairo on the right, and mail from both sides."""
import math

import me
from look import *
from px import Px, mix
from scene import Scene, every

T, STILL = 20, 15
WEST = ['#1d1f52', '#252a68', '#2f3a80', '#3d5099', '#5470b4', '#7793c9', '#9fb6d9']
EAST = ['#43266a', '#6d3177', '#a03f78', '#d05a68', '#ee8258', '#f9ab5c', '#ffd27e']
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def sky(w, h, tall):
    """Night over Munich melts into sunset over Cairo, one dithered pixel at a time."""
    g = Px(w, h)
    band = h / len(WEST)
    for y in range(h):
        k = min(len(WEST) - 1, int(y / band))
        for x in range(w):
            t = (x - w * .36) / (w * .28)
            row = EAST if t * 16 > BAYER[y % 4][x % 4] + .5 else WEST
            g.dot(x, y, row[k])
    return g


def alps(w, h, base):
    g = Px(w, h)
    peaks = [(-6, 30), (16, 12), (30, 24), (47, 6), (64, 22), (80, 13), (100, 34), (118, 44)]
    edge = []
    for (x0, y0), (x1, y1) in zip(peaks, peaks[1:]):
        for x in range(x0, x1):
            edge.append((x, y0 + (y1 - y0) * (x - x0) / (x1 - x0)))
    for x, y in edge:
        y = int(y + (x * 7 % 5) / 3)
        g.rect(x, y, 1, base - y, '#5663a8')
        d = max(0, 11 - y // 3) + (x * 5 % 4)
        g.rect(x, y, 1, d, '#eef2ff' if (x * 3) % 7 else '#c5d0f0')
        if x % 9 < 4:
            g.rect(x, y + d, 1, base - y - d, '#4b5799')
    return g


def lit(g, x, y, w, h, c, step=4, n=3):
    for j in range(y, y + h, step + 1):
        for i in range(x, x + w, step):
            if (i * 7 + j * 3) % n == 0:
                g.rect(i, j, 2, 2, c)


def munich(h):
    g = Px(112, h)
    a, b, c = '#27265c', '#33336f', '#1f1e4b'
    for x, w, t in ((0, 20, 26), (17, 16, 32), (74, 22, 28), (93, 19, 20)):                 # gabled houses
        g.rect(x, h - t, w, t, b if x % 2 else a)
        g.poly([(x - 1, h - t), (x + w / 2, h - t - 9), (x + w + 1, h - t)], c)
        lit(g, x + 3, h - t + 4, w - 5, t - 6, AMBER_LIGHT, 4, 2)
    # two towers with round green caps
    for x in (37, 56):
        g.rect(x, h - 58, 12, 58, '#8a4a4e').rect(x, h - 58, 3, 58, '#a85f58').rect(x + 10, h - 58, 2, 58, '#6b3647')
        for j in (h - 52, h - 38, h - 24):
            g.rect(x + 5, j, 3, 7, INK).rect(x, j + 10, 12, 1, '#6b3647')
        g.rect(x + 4, h - 58, 4, 3, CREAM)
        g.oval(x + 5.5, h - 62, 6, 5, '#3f9c86').rect(x + 2, h - 65, 3, 3, '#7fd0b4').rect(x - 1, h - 59, 14, 1, '#2c6f66')
        g.rect(x + 4, h - 69, 4, 3, '#3f9c86').rect(x + 5, h - 73, 2, 4, AMBER)
    g.rect(47, h - 34, 11, 34, '#7a4149').poly([(46, h - 34), (52.5, h - 46), (59, h - 34)], '#5a2f45')
    g.rect(51, h - 28, 3, 9, AMBER_LIGHT)
    return g


def cairo(h):
    g = Px(124, h)
    far, near, dark = '#c26a55', '#9c4a55', '#7c3a55'
    for x, r in ((8, 30), (44, 40)):                                                     # pyramids
        g.poly([(x, h - 12), (x + r, h - 12 - r), (x + 2 * r, h - 12)], far)
        g.poly([(x + r, h - 12 - r), (x + 2 * r, h - 12), (x + r + 5, h - 12)], '#a4525a')
        for k in range(4, r, 5):
            g.rect(x + r - k, h - 12 - r + k, k, 1, '#d98263')
    g.rect(0, h - 13, 124, 13, '#d48a5c')
    # a minaret, flat roofs, the tower
    g.rect(16, h - 50, 7, 50, dark).rect(14, h - 40, 11, 2, near).rect(14, h - 26, 11, 2, near).rect(17, h - 56, 5, 6, near)
    g.oval(19, h - 58, 2.6, 3, dark).rect(19, h - 65, 1, 5, AMBER_LIGHT).rect(16, h - 50, 2, 50, near)
    g.rect(18, h - 48, 3, 5, AMBER_LIGHT)
    for x, w, t in ((0, 15, 18), (24, 18, 24), (42, 14, 15), (92, 18, 22), (108, 16, 15)):
        g.rect(x, h - t, w, t, dark if x % 4 else near)
        lit(g, x + 3, h - t + 4, w - 5, t - 6, AMBER_LIGHT, 4, 2)
    g.rect(28, h - 28, 4, 4, dark).rect(98, h - 26, 1, 4, dark).rect(96, h - 27, 5, 1, dark)
    x = 80
    g.rect(x, h - 62, 5, 62, near).rect(x, h - 62, 2, 62, '#b85c58')
    for j in range(h - 58, h, 4):
        g.rect(x + 1, j, 3, 1, dark)
    g.poly([(x - 3, h - 72), (x + 8, h - 72), (x + 5, h - 62), (x, h - 62)], near)
    g.rect(x - 3, h - 72, 11, 1, AMBER_LIGHT).rect(x + 2, h - 82, 1, 10, dark)
    return g


def palm(sway=0):
    g = Px(38, 60)
    for i in range(44):
        x = 18 + round(3 * math.sin(i / 16))
        g.rect(x, 58 - i, 3, 1, '#6b3a3f' if i % 4 else '#8a4f48')
    for a, l in ((-2.9, 15), (-2.4, 16), (-1.9, 13), (-1.2, 13), (-.7, 16), (-.2, 15), (.35, 11), (2.8, 11)):
        x0, y0 = 20, 15
        for i in range(l * 2):
            t = i / (l * 2)
            x = x0 + math.cos(a) * l * t
            y = y0 + math.sin(a) * l * t * .8 + t * t * (9 + sway * (1 if x > x0 else -1))
            g.rect(round(x), round(y), 2, 2, '#2f8f63' if i % 3 else '#4fcf7c')
            if i % 2:
                g.dot(round(x), round(y) + 2, '#1f6b55')
    return g


def plane(up=0):
    g = Px(17, 12)
    g.poly([(1, 4 - up), (15, 6), (5, 7)], '#ffffff')
    g.poly([(5, 7), (15, 6), (7, 11)], '#b9c2e8').poly([(3, 8), (6, 7), (6, 10)], '#8d93c4')
    return g.outline(INK)


def laptop(k=0):
    g = Px(26, 17)
    g.box(1, 0, 24, 14, STEEL, INK, 2).rect(3, 1, 20, 1, STEEL_LIGHT)
    g.box(9, 4, 8, 7, INK, INK).rect(11, 6, 4, 3, (CYAN, CYAN_LIGHT)[k])
    for i in (10, 13, 15):
        g.dot(i, 3, AMBER).dot(i, 11, AMBER)
    g.box(0, 13, 26, 4, STEEL_SHADE, INK)
    return g


def sit(face='calm', blink=False, look=0, wave=0, hold=False, typing=0):
    """On the edge of the roof, laptop on the knees, feet in the air."""
    if hold:
        r = ((37, 33), (36, 22))
    elif wave:
        r = ((38, 34), (41, 24)) if wave == 1 else ((38, 34), (38, 23))
    else:
        r = ((36, 38), (31, 42 + typing))
    g = Px(48, 78)
    b = me.front(left=((12, 38), (17, 42 + (1 - typing if not hold and not wave else 0))), right=r, face=face, blink=blink, look=look,
                 legs=False)
    legs = Px(48, 78)
    for x, d in ((15, 0), (26, 1)):
        legs.rect(x, 43, 8, 8, JEANS).rect(x + 1, 50, 6, 12 + d, JEANS).rect(x + 1, 50, 1, 12 + d, JEANS_SHADE)
        legs.rect(x, 50, 8, 1, JEANS_SHADE)
        legs.rect(x, 62 + d, 8, 4, SHOE).rect(x, 65 + d, 8, 1, SHOE_SHADE)
    legs.outline(INK)
    o = Px(48, 78)
    o.put(b, 0, 0).put(legs, 0, 0)
    o.put(laptop(typing), 11, 33)
    if hold:
        o.put(plane(), 30, 10)
    return o


def mailbox(flag):
    g = Px(26, 34)
    g.rect(10, 16, 4, 18, STEEL_SHADE).rect(10, 16, 1, 18, STEEL)
    g.rect(2, 6, 20, 12, CYAN).rect(4, 4, 16, 2, CYAN).rect(3, 5, 18, 1, CYAN).rect(3, 5, 17, 2, CYAN_LIGHT)
    g.rect(2, 16, 20, 2, CYAN_SHADE).rect(5, 9, 8, 2, INK)
    if flag:
        g.rect(18, 0, 1, 9, STEEL_LIGHT).rect(19, 0, 5, 4, RED)
    else:
        g.rect(14, 12, 6, 1, STEEL_LIGHT).rect(14, 13, 3, 2, RED)
    return g.outline(INK)


def ball():
    g = Px(15, 15)
    g.oval(7, 7, 5.6, 5.6, '#ffffff').rect(6, 6, 3, 3, INK).rect(2, 5, 2, 3, INK).rect(11, 4, 2, 3, INK).rect(6, 11, 3, 2, INK)
    g.rect(10, 10, 2, 1, STEEL).rect(5, 2, 3, 1, INK)
    return g.outline(INK)


def build(path, tall=False):
    w = 180 if tall else 282
    H, wall = 134, 100
    bar = 36 if tall else 22
    cx = w // 2
    s = Scene(w, H + bar, T, STILL,
              'I sit on a roof with my laptop. On the left Munich with the Frauenkirche and the Alps at night, on the right Cairo '
              'with the pyramids and palm trees at sunset. Paper planes with messages fly in from both sides.')
    A = s.at
    s.add(sky(w, wall, tall))
    tw = [Px(w, 40), Px(w, 40)]
    for i in range(16 if tall else 24):
        x, y = round(i * 61.8 + 9) % int(w * .5), 3 + round((i * .618 % 1) ** 1.4 * 36)
        tw[i % 2].dot(x, y, '#ffffff')
        if i % 6 == 0:
            tw[i % 2].dot(x - 1, y, '#8d9be0').dot(x + 1, y, '#8d9be0').dot(x, y - 1, '#8d9be0').dot(x, y + 1, '#8d9be0')
    s.add(tw[0], s.group(s.level(*[(i * 1.25, .25 if i % 2 else 1) for i in range(16)]), tw[1]))
    mx = 14 if tall else 26
    moon = Px(20, 20)
    moon.oval(9, 9, 7, 7, CREAM).oval(12, 7, 6, 6, None)
    s.add(A(mx, 5, moon))
    sx = w - (46 if tall else 62)
    sun = Px(44, 44)
    sun.oval(21, 21, 20, 20, '#ffc56b').oval(21, 21, 16, 16, '#ffe3a1').oval(21, 21, 13, 13, '#fff4cf')
    s.add(s.window(0, 0, w, wall, A(sx, 34, sun)))
    cl = Px(46, 10)
    cl.rect(4, 4, 34, 3, '#ff9f7d').rect(12, 1, 16, 3, '#ff9f7d').rect(0, 7, 44, 2, '#ffbf8f')
    drift = s.go((0, 0, 0), (T / 2, -9, 0), (T, 0, 0))
    s.add(s.group(drift, A(w - 78, 16, cl)))
    s.add(A(-22 if tall else 0, wall - 72, alps(120, 72, 72)))
    s.add(A(-38 if tall else 0, wall - 78, munich(78)))
    s.add(A(w - (92 if tall else 124), wall - 86, cairo(86)))
    s.add(s.film(w - (30 if tall else 40), wall - 57, [palm(0), palm(2)], every(0, T, 1.25, [0, 1])))

    # the roof
    g = Px(w, H - wall + 2)
    g.rect(0, 0, w, 7, '#8e7fc0').rect(0, 0, w, 2, '#b9abe0').rect(0, 6, w, 1, INK).rect(0, 7, w, H, '#574a92')
    for j in range(0, 5):
        for i in range(-1, w // 18 + 1):
            x = i * 18 + (j % 2) * 9
            g.rect(x, 8 + j * 6, 17, 5, ('#6457a3', '#6b5dab', '#5e5199')[(i * 5 + j * 3) % 3])
    g.rect(0, 7, w, 2, '#473b7d')
    s.add(A(0, wall - 1, g))
    s.add(A(cx - 66 if not tall else cx - 50, wall - 13, ball()))

    # me
    pose = [sit(typing=0), sit(typing=1), sit(typing=0, blink=True), sit('wow', look=-1), sit('smile', hold=True), sit('smile', wave=1),
            sit('smile', wave=2), sit('smile'), sit('wow', look=1)]
    c1, c2 = 6.4, 13.2                                                    # mail arrives
    cues = every(0, 4.2, .22, [0, 1, 1, 0, 1, 0, 0, 1]) + [(4.2, 3), (c1, 4), (8.2, 7)] + every(8.8, 11.2, .22, [0, 1, 0, 0, 1]) + \
        [(11.2, 8), (c2, 7)] + every(c2 + .8, 16, .28, [5, 6]) + [(16, 7), (17.4, 2), (17.6, 7)]
    s.add(s.film(cx - 24, wall - 48, pose, cues))
    bx = cx + (26 if tall else 38)
    s.add(s.film(bx, wall - 33, [mailbox(False), mailbox(True)], [(0, 0), (c2, 1)]))

    # two paper planes
    p1 = [(0, -20, 30), (2.6, -20, 30), (3.6, cx * .28, 14), (4.6, cx * .55, 26), (5.4, cx * .72, 34), (c1, cx + 6, wall - 38), (T, cx + 6, wall - 38)]
    s.add(s.group(s.when((2.6, c1)), s.group(s.go(*p1), s.film(0, 0, [plane(0), plane(1)], every(0, T, .3, [0, 1])))))
    e = w + 4
    p2 = [(0, e, 20), (9.6, e, 20), (10.6, e - 40, 34), (11.6, e - (e - bx) * .6, 22), (12.5, bx + 16, 40), (c2, bx + 8, wall - 28), (T, bx + 8, wall - 28)]
    s.add(s.group(s.when((9.6, c2)), s.group(s.go(*p2), s.film(0, 0, [plane(0).flip(), plane(1).flip()], every(0, T, .3, [0, 1])))))

    fade = s.level((0, .6), (.15, .4), (.3, .2), (.45, 0), (T - .35, .2), (T - .2, .4))
    s.add(f'<path class="{fade}" fill="{INK}" d="M0 0h{w}v{H}h-{w}z"/>')
    s.add(A(0, H, Px(w, bar, INK).rect(0, 0, w, 1, NIGHT4)))
    s.add(A(5, H + 4, me.stopwatch(1)))
    j = lambda *x: list(x) if tall else [' '.join(x)]
    for a, b, text in [(.6, 6.6, j('Munich most days.', 'Cairo at heart.')), (6.8, 13, j('What is slow', 'on your side?')),
                       (13.3, T - .5, j('Send it over.', 'I love this stuff.'))]:
        s.add(s.say(24, H + 16, text, a, b, CREAM, INK, AMBER))
    return s.save(path)


if __name__ == '__main__':
    print(build('../roof.svg'), build('../roof-small.svg', True))
