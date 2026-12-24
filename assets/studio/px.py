"""Pixel canvas: draw with small shapes, get compact SVG paths back."""
import math

import numpy as np

CLEAR = 0


def rgb(hexa):
    return int(hexa.lstrip('#'), 16) + 1          # +1 keeps 0 free for "transparent"


def hexa(v):
    s = f'{v - 1:06x}'
    return '#' + (s[0] + s[2] + s[4] if s[0] == s[1] and s[2] == s[3] and s[4] == s[5] else s)


def mix(a, b, t):
    pa, pb = (tuple(int(c.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)) for c in (a, b))
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(pa, pb))


class Px:
    def __init__(self, w, h, fill=None):
        self.w, self.h = w, h
        self.a = np.zeros((h, w), dtype=np.int64)
        if fill:
            self.a[:] = rgb(fill)

    # shapes -----------------------------------------------------------------
    def rect(self, x, y, w, h, c):
        x0, y0, x1, y1 = max(0, x), max(0, y), min(self.w, x + w), min(self.h, y + h)
        if x1 > x0 and y1 > y0:
            self.a[y0:y1, x0:x1] = rgb(c) if c else CLEAR
        return self

    def dot(self, x, y, c):
        return self.rect(x, y, 1, 1, c)

    def box(self, x, y, w, h, c, edge, r=1):
        """Filled box with an outline and stepped corners."""
        self.rect(x + r, y, w - 2 * r, h, edge).rect(x, y + r, w, h - 2 * r, edge)
        self.rect(x + 1, y + 1, w - 2, h - 2, c)
        if r > 1:
            for cx, cy in ((x + 1, y + 1), (x + w - 2, y + 1), (x + 1, y + h - 2), (x + w - 2, y + h - 2)):
                self.dot(cx, cy, edge)
        return self

    def oval(self, cx, cy, rx, ry, c):
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    self.dot(x, y, c)
        return self

    def line(self, x0, y0, x1, y1, c, w=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1) * 2
        o = (w - 1) // 2
        for i in range(int(n) + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            self.rect(math.floor(x + .5) - o, math.floor(y + .5) - o, w, w, c)
        return self

    def poly(self, pts, c):
        ys = [p[1] for p in pts]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
                if (y0 <= y + .5) != (y1 <= y + .5):
                    xs.append(x0 + (y + .5 - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                self.rect(round(a), y, round(b) - round(a), 1, c)
        return self

    # stamps -----------------------------------------------------------------
    def art(self, x, y, rows, key):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch in key:
                    self.dot(x + i, y + j, key[ch])
        return self

    def put(self, o, x, y):
        for j in range(o.h):
            for i in range(o.w):
                v = o.a[j, i]
                if v and 0 <= y + j < self.h and 0 <= x + i < self.w:
                    self.a[y + j, x + i] = v
        return self

    def flip(self):
        o = Px(self.w, self.h)
        o.a = self.a[:, ::-1].copy()
        return o

    def copy(self):
        o = Px(self.w, self.h)
        o.a = self.a.copy()
        return o

    def outline(self, c):
        """One pixel of ink around everything drawn so far."""
        s = self.a != 0
        near = np.zeros_like(s)
        near[1:] |= s[:-1]
        near[:-1] |= s[1:]
        near[:, 1:] |= s[:, :-1]
        near[:, :-1] |= s[:, 1:]
        self.a[near & ~s] = rgb(c)
        return self

    def recolour(self, table):
        t = {rgb(k): rgb(v) for k, v in table.items()}
        o = self.copy()
        for k, v in t.items():
            o.a[self.a == k] = v
        return o

    # output -----------------------------------------------------------------
    def svg(self):
        """One path per colour. Runs that repeat on the next row become taller boxes."""
        paths = {}
        open_runs = {}
        for y in range(self.h + 1):
            runs = {}
            if y < self.h:
                row = self.a[y]
                x = 0
                while x < self.w:
                    v = row[x]
                    if v:
                        e = x
                        while e < self.w and row[e] == v:
                            e += 1
                        runs[(x, e, int(v))] = y
                        x = e
                    else:
                        x += 1
            for k, y0 in list(open_runs.items()):
                if k in runs:
                    runs[k] = y0
                else:
                    paths.setdefault(k[2], []).append((k[0], y0, k[1] - k[0], y - y0))
            open_runs = runs
        out = []
        for v, boxes in paths.items():
            d = ''.join(f'M{x} {y}h{w}v{h}h-{w}z' for x, y, w, h in boxes)
            out.append(f'<path fill="{hexa(v)}" d="{d}"/>')
        return ''.join(out)
