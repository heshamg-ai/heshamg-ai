"""Picture 2: the paper as a race. The track is a real scale: a runner stops at the share of the 102 tasks it solved."""
import math

import me
from font import BIG, SMALL, centre, text_width, write
from look import *
from px import Px
from scene import Scene, every

T, STILL = 23, 17
GO1, END1, BACK, GO2, END2, LAST, OUT = 2.8, 5.8, 9, 11.8, 15, 19, 22.4
TESTS, AGENT, EXPERT = .941, .176, .931           # SWE-Opt, arXiv 2606.25530: best agent, and the human fixes


# the runners ----------------------------------------------------------------
def bot(roll=0, mood='go', lean=0, arm=0):
    g = Px(40, 44)
    x = 9 + lean
    a, b, c = VIOLET, VIOLET_LIGHT, '#5a3fae'
    g.line(20, 26, 20, 32, STEEL_SHADE, 3)
    g.oval(20, 36, 5.6, 5.6, '#2b2a55').oval(20, 36, 2.6, 2.6, STEEL)
    k = roll * math.pi / 4
    g.line(20 - 4 * math.cos(k), 36 - 4 * math.sin(k), 20 + 4 * math.cos(k), 36 + 4 * math.sin(k), STEEL_LIGHT)
    g.rect(x + 1, 12, 20, 16, a).rect(x + 2, 11, 18, 18, a).rect(x + 4, 10, 14, 1, a)
    g.rect(x + 2, 11, 16, 2, b).rect(x + 1, 13, 2, 12, b).rect(x + 19, 14, 2, 13, c).rect(x + 3, 27, 17, 2, c)
    g.rect(x + 11, 5, 1, 5, STEEL).rect(x + 10, 2, 3, 3, RED if mood == 'stuck' else AMBER)
    g.outline(INK)
    g.rect(x + 6, 14, 14, 9, '#17153a')
    e = {'go': GREEN_LIGHT, 'joy': GREEN_LIGHT, 'stuck': RED_LIGHT}[mood]
    if mood == 'go':
        g.rect(x + 10, 16, 2, 4, e).rect(x + 16, 16, 2, 4, e)
    elif mood == 'joy':
        for ex in (x + 9, x + 15):
            g.dot(ex, 18, e).dot(ex + 1, 17, e).dot(ex + 2, 18, e)
        g.rect(x + 11, 20, 5, 1, e)
    else:
        for ex in (x + 9, x + 15):
            g.dot(ex, 16, e).dot(ex + 2, 16, e).dot(ex + 1, 17, e).dot(ex, 18, e).dot(ex + 2, 18, e)
        g.rect(x + 11, 21, 5, 1, e)
    h = Px(40, 44)
    y1 = {0: 27, 1: 23, 2: 12}[arm]
    h.line(x + 5, 21, x + 1, (21 + y1) // 2 + 1, STEEL, 2).line(x + 1, (21 + y1) // 2 + 1, x - 2 + 2 * arm, y1, STEEL, 2)
    h.rect(x - 3 + 2 * arm, y1 - 1, 3, 3, AMBER)
    return g.put(h.outline(INK), 0, 0)


SHIRT, SHIRT_LIGHT, SHIRT_SHADE = '#ef6a4a', '#ff9f7d', '#b23f3f'
HAIR2, HAIR2_LIGHT = '#8a4630', '#b86a45'


def expert(step, arm, face='calm', blink=False, tail=0):
    """The human side: somebody who really works on that library."""
    keep = {}
    for k, v in {'HOODIE': SHIRT, 'HOODIE_LIGHT': SHIRT_LIGHT, 'HOODIE_SHADE': SHIRT_SHADE}.items():
        keep[k] = getattr(me, k)
        setattr(me, k, v)
    old, me.KEY = me.KEY, {**me.KEY, 'h': HAIR2, 'H': HAIR2_LIGHT, 'p': HAIR2, 'P': HAIR2, 'q': HAIR2, 'b': SKIN_LIGHT,
                           'B': SKIN, 'l': '#f7cfa6', 's': '#e8b587', 'S': '#c98d62'}
    body = me.side(step, arm=arm, face=face, blink=blink)
    me.KEY = old
    for k, v in keep.items():
        setattr(me, k, v)
    g = Px(me.W, me.H)
    bob = me.STEPS[step][6]
    g.oval(10, 13 + bob + tail, 4, 3, HAIR2).oval(7, 17 + bob + tail * 2, 3, 4, HAIR2).rect(6, 14 + bob + tail, 2, 4, HAIR2_LIGHT)
    g.outline(INK)
    body.rect(14, 12 + bob, 2, 4, CYAN)
    return g.put(body, 0, 0)


def crowd(w, k):
    g = Px(w, 26)
    tones = ['#6a5fb5', '#7d72c8', '#5b7fc0', '#8c6ab8', '#5f69b8']
    for row in range(3):
        for i in range(-1, w // 9 + 1):
            n = (i * 7 + row * 5) % 11
            x = i * 9 + (row % 2) * 4 + 2
            y = 4 + row * 8 - (1 if (n + k) % 3 == 0 else 0)
            c = tones[n % 5]
            g.rect(x, y, 5, 5, c).rect(x - 1, y + 5, 7, 4, tones[(n + 2) % 5])
            if (n + k) % 4 == 0:
                g.rect(x - 1, y - 2, 1, 7, c).rect(x + 5, y - 2, 1, 7, c)
    return g


def confetti(k):
    g = Px(40, 34)
    for i in range(16):
        x = (i * 13 + 5) % 38
        y = (i * 7 + k * 4) % 34
        g.rect(x, y, 2, 1 + (i + k) % 2, (AMBER, CYAN, GREEN, RED, VIOLET_LIGHT)[i % 5])
    return g


def smoke(k):
    g = Px(16, 18)
    g.oval(8, 14 - k * 4, 1.6 + k * .9, 1.6 + k * .9, (STEEL_LIGHT, STEEL, STEEL_SHADE)[k])
    return g


def build(path, tall=False):
    w = 180 if tall else 282
    x0, x1 = (20, 172) if tall else (54, 272)
    L = x1 - x0
    G1, G2, H = 84, 136, 150                      # ground of both lanes, height without the caption
    bar = 36 if tall else 22
    s = Scene(w, H + bar, T, STILL,
              'A race on a track that is a scale from 0 to 100 percent of 102 real tasks. Round 1, does the new code work: '
              'the best AI agent reaches 94 percent. Round 2, is it really faster: the same agent stops at 18 percent, '
              'human experts reach 93 percent.')
    A = s.at
    sky = Px(w, H, '#4a4aa0')
    sky.rect(0, 0, w, 10, '#40408f').rect(0, 34, w, 20, '#34336f').rect(0, 32, w, 2, '#6a6dc0').rect(0, 60, w, H, '#2c2b62')
    sky.rect(0, 58, w, 3, '#6a6dc0').rect(0, 61, w, 1, INK)
    s.add(sky)
    s.add(s.spin(0, 33, [crowd(w, 0), crowd(w, 1)], .9))
    s.add(A(0, 58, Px(w, 4).rect(0, 0, w, 2, '#8386d6').rect(0, 2, w, 1, INK)))

    # lanes
    track = Px(w, H)
    for g0 in (G1, G2):
        track.rect(0, g0 - 14, w, 25, '#b4535f' if g0 == G1 else '#bf5c62')
        track.rect(0, g0 - 14, w, 1, '#e9a99b').rect(0, g0 + 10, w, 1, INK)
        track.rect(0, g0 + 11, w, 1, '#8b3b55')
    track.rect(0, G1 + 11, w, G2 - 14 - G1 - 11, '#2f7f68')
    for x in range(0, w, 7):
        track.rect(x + 2, G1 + 14 + x % 5, 1, 2, '#48a07c').rect(x + 5, G1 + 27 + x % 3, 1, 2, '#276a5c')
    track.rect(0, G2 + 12, w, H - G2 - 12, '#2f7f68')
    s.add(track)
    for g0 in (G1, G2):
        lane = Px(L + 12, 9)
        lane.rect(0, 0, L + 1, 9, INK).rect(1, 1, L - 1, 7, '#4b2548')
        for i in range(1, 4):
            lane.rect(round(L * i / 4), 1, 1, 7, '#8b4a68')
        s.add(A(x0, g0 + 1, lane))
    fin = Px(9, 24)                                                       # finish line
    for j in range(0, fin.h, 3):
        for i in range(3):
            fin.rect(i * 3, j, 3, 3, CREAM if (i + j // 3) % 2 else INK)
    for g0 in (G1, G2):
        s.add(s.window(x1 - 1, g0 - 14, 9, 24, fin.svg()))

    # painted trails: the chart itself
    def px(v):
        return round(L * v)

    def trail(ground, colour, light, stops):
        g = Px(L, 7)
        g.rect(0, 0, L, 7, colour).rect(0, 0, L, 1, light)
        c = s.go(*[(t, v - L, 0) for t, v in stops])
        return s.window(x0 + 1, ground + 2, L - 1, 7, s.group(c, g))

    a1, a2, e2 = px(TESTS), px(AGENT), px(EXPERT)
    s.add(trail(G1, VIOLET, VIOLET_LIGHT, [(0, 0), (GO1, 0), (END1, a1), (BACK, a1), (BACK + 1, 0), (GO2, 0), (GO2 + .7, a2),
                                           (GO2 + 1.6, a2 - 0), (T, a2)]))
    s.add(trail(G2, AMBER, AMBER_LIGHT, [(0, 0), (GO2, 0), (END2 - .4, e2), (T, e2)]))
    for g0, name in ((G1, 'AI agent'), (G2, 'Human experts')):
        t = Px(70, 7)
        write(t, 0, 6, name, CREAM, SMALL)
        s.add(A(x0 + (13 if g0 == G1 else 4), g0 + 2, t))

    # results at the end of each trail
    def result(v, ground, span, text, colour, right=False):
        n = text_width(text) + 7
        g = Px(n, 15)
        g.box(0, 0, n, 15, INK, INK, 2).rect(1, 1, n - 2, 13, colour)
        write(g, 4, 12, text, INK)
        x = x0 + v - n - 16 if right else x0 + v + 17
        return A(x, ground - 26, s.group(s.when(span), g))

    s.add(result(a1, G1, (END1, BACK), '94%', GREEN, True))
    s.add(result(a2, G1, (GO2 + 1.7, OUT), '18%', RED_LIGHT))
    s.add(result(e2, G2, (END2 - .2, OUT), '93%', GREEN, True))

    # scoreboard
    bw = 146
    b = [Px(bw, 26) for _ in range(2)]
    for g, r, q in zip(b, ('ROUND 1', 'ROUND 2'), ('Does the code work?', 'Is it really faster?')):
        g.box(0, 0, bw, 26, '#17153a', INK, 2).rect(2, 1, bw - 4, 1, '#4d4a86')
        centre(g, 0, bw, 9, r + '  /  102 REAL TASKS', AMBER_LIGHT, SMALL)
        centre(g, 0, bw, 22, q, CREAM)
    bx = (w - bw) // 2
    legs = Px(bw, 10)
    legs.rect(18, 0, 4, 10, STEEL_SHADE).rect(bw - 22, 0, 4, 10, STEEL_SHADE)
    s.add(A(bx, 29, legs), s.film(bx, 4, b, [(0, 0), (BACK + .5, 1)]))

    # robot
    run = [bot(i, 'go', 1, i % 2) for i in range(4)]
    joy = [bot(0, 'joy', 0, 2), bot(0, 'joy', 0, 1)]
    stuck = [bot(0, 'stuck', 2, 0), bot(1, 'stuck', 1, 0)]
    wait = [bot(0, 'go', 0, 0), bot(0, 'joy', 0, 0)]
    fr = run + joy + stuck + wait
    cues = every(0, GO1, .7, [8, 9]) + every(GO1, END1, .08, [0, 1, 2, 3]) + every(END1, BACK, .22, [4, 5]) + \
        every(BACK, BACK + 1, .08, [3, 2, 1, 0]) + every(BACK + 1, GO2, .6, [8, 9]) + \
        every(GO2, GO2 + .7, .08, [0, 1, 2, 3]) + every(GO2 + .7, OUT, .35, [6, 7]) + [(OUT, 6)]
    path1 = s.go((0, 0, 0), (GO1, 0, 0), (END1, a1, 0), (BACK, a1, 0), (BACK + 1, 0, 0), (GO2, 0, 0), (GO2 + .7, a2, 0), (T, a2, 0))
    s.add(s.group(path1, s.film(x0 - 20, G1 - 40, fr, cues),
                  A(x0 - 8, G1 - 54, s.group(s.when((GO2 + 1, OUT)), s.spin(0, 0, [smoke(i) for i in range(3)], .9)))))
    s.add(A(x0 + a1 - 20, G1 - 62, s.group(s.when((END1, BACK)), s.spin(0, 0, [confetti(i) for i in range(8)], 1.1))))

    # expert
    pump = [((28, 37), (34, 33)), ((25, 38), (28, 40)), ((19, 37), (17, 42)), ((25, 38), (28, 40))]
    run = [expert(f'w{i}', pump[i], tail=-(i % 2)) for i in range(4)]
    hands = ((24, 37), (27, 42))
    fr = run + [expert('stand', hands), expert('stand', hands, blink=True), expert('stand', ((29, 33), (33, 24)), 'smile'),
                expert('stand', ((29, 34), (35, 27)), 'smile'), expert('stand', ((27, 36), (30, 32)), 'smile'),
                expert('stand', ((26, 36), (28, 33)), 'smile')]
    cues = every(0, END1, 1.1, [4, 4, 5]) + every(END1, BACK, .25, [8, 9]) + every(BACK, GO2, .9, [4, 5]) + \
        every(GO2, END2 - .4, .08, [0, 1, 2, 3]) + every(END2 - .4, T, .25, [6, 7])
    path2 = s.go((0, 0, 0), (GO2, 0, 0), (END2 - .4, e2, 0), (T, e2, 0))
    s.add(s.group(path2, s.film(x0 - 24, G2 - me.FLOOR + 1, fr, cues)))
    s.add(A(x0 + e2 - 22, G2 - 78, s.group(s.when((END2 - .2, LAST)), s.spin(0, 0, [confetti(i) for i in range(8)], 1.1))))

    # me with the stopwatch (there is no room for me on a phone)
    if not tall:
        up = ((36, 37), (36, 30))
        fr = [me.front(right=up, item=(me.stopwatch(i), -5, -13), face='calm', look=1) for i in range(8)] + \
             [me.front(right=((37, 34), (39, 25)), left=((11, 34), (9, 25)), face='smile'),
              me.front(right=up, item=(me.stopwatch(0), -5, -13), face='wow'),
              me.front(right=up, item=(me.stopwatch(0), -5, -13), face='smile'),
              me.front(right=up, item=(me.stopwatch(0), -5, -13), face='smile', blink=True)]
        cues = [(0, 10), (1.6, 11), (1.75, 10)] + every(GO1, END1, .15, list(range(8))) + [(END1, 8), (BACK, 10)] + \
            every(GO2, END2, .15, list(range(8))) + [(END2, 9), (17, 10), (LAST, 11), (LAST + .15, 10), (21, 11), (21.15, 10)]
        s.add(s.film(-3, H - me.FLOOR - 1, fr, cues))

    fade = s.level((0, .75), (.15, .5), (.3, .25), (.45, 0), (T - .45, .25), (T - .3, .5), (T - .15, .75))
    s.add(f'<path class="{fade}" fill="{INK}" d="M0 0h{w}v{H}h-{w}z"/>')

    y = H
    s.add(A(0, y, Px(w, bar, INK).rect(0, 0, w, 1, NIGHT4)))
    s.add(A(5, y + 4, me.stopwatch(1)))
    two = lambda a, b: [a, b] if tall else [a + ' ' + b]
    for a, b, text in [(.5, END1, two('102 real speed fixes.', 'Can AI do them?')),
                       (END1 + .1, BACK, two('The new code works.', 'Good job, robot.')),
                       (BACK + .2, GO2 + .9, two('But wait.', 'Is it faster?')),
                       (GO2 + 1.8, LAST, two('Mostly no.', 'Experts still win.')),
                       (LAST + .1, OUT, two('So I measure', 'everything.'))]:
        s.add(s.say(24, y + 16, text, a, b, CREAM, INK, AMBER))
    return s.save(path)


if __name__ == '__main__':
    print(build('../race.svg'), build('../race-small.svg', True))
