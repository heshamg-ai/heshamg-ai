"""Picture 3: my tools as chips on one board. Every few seconds other parts get wired together."""
import me
from font import SMALL, text_width, write
from look import *
from px import Px
from scene import Scene, every

GROUPS = {
    'DATA': ['Oracle', 'SQL Server', 'PostgreSQL', 'MongoDB', 'Redis'],
    'MOVE': ['KNIME', 'Airflow', 'Informatica', 'Denodo'],
    'CODE': ['Python', 'SQL', 'pandas', 'Java', 'C#'],
    'MODELS': ['LangChain', 'Chroma', 'Ollama', 'PyTorch', 'scikit-learn'],
    'RUN': ['Docker', 'Google Cloud', 'NVIDIA NIM', 'Git'],
}
BUILDS = [                                        # what gets wired, and what I call it
    (['Oracle', 'KNIME', 'Python', 'Docker'], ['A pipeline that', 'moves the data.']),
    (['PostgreSQL', 'Python', 'LangChain', 'Chroma', 'Ollama'], ['A bot that', 'reads your docs.']),
    (['Git', 'pandas', 'Python', 'NVIDIA NIM'], ['A fair test', 'for an LLM.']),
]
FIRST, EACH = 3.4, 6.2
T = FIRST + EACH * len(BUILDS) + .4
STILL = FIRST + EACH + 5
PCB, PCB2, PCB3, SILK = '#125a4d', '#0f4c43', '#1a6e5c', '#8fd6b4'
COPPER, COPPER_HOT = '#2c8a70', AMBER_LIGHT
CW, CH = 48, 15


def part(name, hot=False):
    g = Px(CW + 2, CH + 6)
    for x in range(5, CW - 3, 6):
        g.rect(x, 0, 3, 3, STEEL_LIGHT if hot else STEEL).rect(x, CH + 3, 3, 3, STEEL if hot else STEEL_SHADE)
    g.box(0, 2, CW, CH + 2, '#3a2a4a' if hot else '#1d1b36', AMBER if hot else INK, 1)
    g.rect(1, 3, CW - 2, 1, AMBER_LIGHT if hot else '#3b3862')
    g.dot(3, 6, AMBER_LIGHT if hot else '#5a5690')
    write(g, (CW - text_width(name, SMALL) + 1) // 2, 13, name, '#ffffff' if hot else '#c9c6e8', SMALL)
    return g


def layout(tall):
    """Where every chip and every group name goes."""
    spot, names = {}, []
    if tall:
        cols, xs, pitch = [['DATA'], ['MOVE', 'CODE'], ['MODELS', 'RUN']], [6, 66, 126], 21
    else:
        cols, xs, pitch = [[k] for k in GROUPS], [7, 62, 117, 172, 227], 24
    end = 0
    for x, col in zip(xs, cols):
        y = 9
        for k in col:
            names.append((k, x, y + 5))
            y += 9
            for n in GROUPS[k]:
                spot[n] = (x, y)
                y += pitch
            y += 5
        end = max(end, y)
    return spot, names, end


def route(a, b, spot):
    """Right-angled copper between two chips."""
    (ax, ay), (bx, by) = spot[a], spot[b]
    ma, mb = ay + 10, by + 10
    if ax == bx:
        if 0 < by - ay < 26:
            x = ax + CW // 2
            return [(x, ay + 20), (x, by)]
        x = ax + CW + 3
        return [(ax + CW, ma), (x, ma), (x, mb), (bx + CW, mb)]
    if bx > ax:
        x1, x2 = ax + CW + 3, bx - 4
        pa, pb = (ax + CW, ma), (bx - 1, mb)
    else:
        x1, x2 = ax - 4, bx + CW + 3
        pa, pb = (ax - 1, ma), (bx + CW, mb)
    if abs(x1 - x2) < 8:
        x = (x1 + x2) // 2
        return [pa, (x, ma), (x, mb), pb]
    y = max(ay, by) + 21                          # jump over a column between two rows
    return [pa, (x1, ma), (x1, y), (x2, y), (x2, mb), pb]


def length(p):
    return sum(abs(x1 - x0) + abs(y1 - y0) for (x0, y0), (x1, y1) in zip(p, p[1:]))


def build(path, tall=False):
    w = 180 if tall else 282
    spot, names, H = layout(tall)
    H -= 3
    bar = 36 if tall else 22
    tools = [t for g in GROUPS.values() for t in g]
    s = Scene(w, H + bar, T, STILL, 'A circuit board where every chip is a tool I use: ' + ', '.join(tools) +
              '. Different chips light up and get wired together for a data pipeline, a bot that reads documents, and a fair test for an LLM.')
    A = s.at
    g = Px(w, H, PCB)
    for y in range(4, H, 8):
        for x in range(4 + (y // 8 % 2) * 4, w, 8):
            g.dot(x, y, PCB2)
    # sleeping copper: every wire that will ever light up, and a few that never do
    wires = [[route(a, b, spot) for a, b in zip(p, p[1:])] for p, _ in BUILDS]
    idle = [('SQL Server', 'Airflow'), ('MongoDB', 'Informatica'), ('Informatica', 'pandas'), ('Java', 'PyTorch'),
            ('Denodo', 'Java'), ('PyTorch', 'NVIDIA NIM'), ('SQL', 'Chroma')] if not tall else \
        [('SQL Server', 'Airflow'), ('Redis', 'Denodo'), ('Airflow', 'Chroma'), ('Java', 'scikit-learn')]
    for p in [route(a, b, spot) for a, b in idle] + [q for b in wires for q in b]:
        for (ax, ay), (bx, by) in zip(p, p[1:]):
            g.line(ax, ay, bx, by, COPPER)
        for x, y in p[1:-1]:
            g.rect(x - 1, y - 1, 3, 3, COPPER).dot(x, y, PCB2)
    for n, x, y in names:
        write(g, x + 1, y, n, SILK, SMALL)
        a = x + 3 + text_width(n, SMALL)
        g.rect(a, y - 3, x + CW - a, 1, PCB3)
    if not tall:                                                          # small parts in the free corners
        for x, y in ((62, 118), (227, 118)):
            write(g, x + 1, y + 11, 'HG-01' if x < 100 else 'MUC-CAI', SILK, SMALL)
            g.box(x + 38, y + 3, 9, 9, STEEL, INK, 2).rect(x + 40, y + 5, 2, 2, STEEL_LIGHT)
    s.add(g)

    for n in tools:
        s.add(A(*spot[n], part(n)))
    if tall:                                                              # room for me in the empty corner
        mat = Px(56, 80)
        mat.rect(4, 70, 46, 5, PCB2).rect(8, 69, 38, 7, PCB2)
        cup = ((37, 37), (37, 34))
        look = [me.front(right=cup, item=(me.mug(), -3, -9)), me.front(right=cup, item=(me.mug(), -3, -9), blink=True),
                me.front(right=((37, 35), (29, 25)), item=(me.mug(), -5, -8), blink=True, over=True)]
        s.add(A(4, H - 82, mat), s.film(6, H - 68, look, [(0, 0), (3, 1), (3.15, 0), (6, 2), (6.9, 0), (10, 1), (10.15, 0), (13, 2),
                                                         (13.9, 0), (17, 1), (17.15, 0)]))
    y = H
    for i, (chips, text) in enumerate(BUILDS):
        t0, t1 = FIRST + i * EACH, FIRST + (i + 1) * EACH - .2
        hop = .62
        for j, wire in enumerate(wires[i]):
            on = t0 + .3 + (j + 1) * hop
            box = Px(w, H)
            for (ax, ay), (bx, by) in zip(wire, wire[1:]):
                box.line(ax, ay, bx, by, COPPER_HOT)
            for x, yy in wire[1:-1]:
                box.rect(x - 1, yy - 1, 3, 3, COPPER_HOT).dot(x, yy, '#ffffff')
            s.add(s.group(s.when((on, t1)), box))
            # packets that run along the wire
            L = max(1, length(wire))
            pk = Px(5, 5).rect(0, 0, 5, 5, AMBER).rect(1, 1, 3, 3, '#ffffff')
            stops, shown = [(0, wire[0][0] - 2, wire[0][1] - 2)], []
            t = on - hop + .1
            while t + hop < t1:
                stops.append((round(t - .01, 3), wire[0][0] - 2, wire[0][1] - 2))
                d = 0
                for k, (x, yy) in enumerate(wire):
                    if k:
                        d += abs(x - wire[k - 1][0]) + abs(yy - wire[k - 1][1])
                    stops.append((round(t + (hop - .15) * d / L, 3), x - 2, yy - 2))
                shown.append((round(t, 3), round(t + hop - .13, 3)))
                t += 2 * hop
            s.add(s.group(s.when(*shown), s.group(s.go(*stops), pk)))
        for j, n in enumerate(chips):
            s.add(A(*spot[n], s.group(s.when((t0 + .3 + j * hop, t1)), part(n, True))))

    fade = s.level((0, .6), (.15, .4), (.3, .2), (.45, 0), (T - .35, .2), (T - .2, .4))
    s.add(f'<path class="{fade}" fill="{INK}" d="M0 0h{w}v{H}h-{w}z"/>')
    s.add(A(0, y, Px(w, bar, INK).rect(0, 0, w, 1, PCB3)))
    s.add(A(5, y + 4, me.stopwatch(1)))
    j = lambda x: x if tall else [' '.join(x)]
    s.add(s.say(24, y + 16, j(['Pick the parts.', 'Wire them up.']), .5, FIRST, CREAM, INK, AMBER))
    for i, (_, text) in enumerate(BUILDS):
        s.add(s.say(24, y + 16, j(text), FIRST + i * EACH + .3, FIRST + (i + 1) * EACH, CREAM, INK, AMBER))
    return s.save(path)


if __name__ == '__main__':
    print(build('../board.svg'), build('../board-small.svg', True))
