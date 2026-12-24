"""One clock per picture. Say what happens at which second, get plain CSS keyframes (no scripts)."""
import math
import re

from font import text_width, write
from px import Px


def n3(v):
    return f'{round(v, 3):g}'


class Scene:
    """seconds: length of one loop. still: the moment shown when somebody turned motion off."""

    def __init__(self, w, h, seconds, still, label):
        self.w, self.h, self.T, self.still, self.label = w, h, seconds, still, label
        self.body, self.css, self.defs, self.k = [], [], [], 0

    def add(self, *parts):
        self.body += [p.svg() if isinstance(p, Px) else p for p in parts]
        return self

    # tracks -----------------------------------------------------------------
    def _track(self, prop, stops, how):
        """stops: [(second, css value)], the first one at 0."""
        self.k += 1
        name = f'k{self.k}'
        frames, last = [], None
        for t, v in stops:
            if how == 'step-end' and v == last:
                continue
            frames.append(f'{n3(t / self.T * 100)}%{{{prop}:{v}}}')
            last = v
        rest = stops[0][1]
        for t, v in stops:
            if t <= self.still:
                rest = v
        self.css.append(f'@keyframes {name}{{{"".join(frames)}}}'
                        f'.{name}{{{prop}:{rest};animation:{name} {self.T}s {how} infinite}}')
        return name

    def when(self, *spans):
        """Visible only inside the given (from, to) spans."""
        ev = [(0, 1 if any(a <= 0 for a, _ in spans) else 0)]
        for a, b in sorted(spans):
            if a > 0:
                ev.append((a, 1))
            if b < self.T:
                ev.append((b, 0))
        return self._track('opacity', ev, 'step-end')

    def level(self, *stops):
        return self._track('opacity', list(stops), 'step-end')

    def go(self, *stops, step=False):
        """[(second, x, y)]: glide between the points, or jump with step."""
        return self._track('transform', [(t, f'translate({n3(x)}px,{n3(y)}px)') for t, x, y in stops],
                           'step-end' if step else 'linear')

    def film(self, x, y, frames, cues):
        """Flip-book: [(second, frame number)]. Same drawings are stored once."""
        seen, where, keep = {}, [], []
        for f in frames:
            b = f.a.tobytes()
            if b not in seen:
                seen[b] = len(keep)
                keep.append(f)
            where.append(seen[b])
        w, h = keep[0].w, keep[0].h
        sheet = Px(w * len(keep), h)
        for i, f in enumerate(keep):
            sheet.a[:, i * w:(i + 1) * w] = f.a
        c = self._track('transform', [(t, f'translateX({-where[i] * w}px)') for t, i in cues], 'step-end')
        return self.window(x, y, w, h, f'<g class="{c}">{sheet.svg()}</g>')

    def spin(self, x, y, frames, seconds, rest=0):
        """A small endless loop with its own speed."""
        self.k += 1
        name, w, h, n = f'k{self.k}', frames[0].w, frames[0].h, len(frames)
        sheet = Px(w * n, h)
        for i, f in enumerate(frames):
            sheet.a[:, i * w:(i + 1) * w] = f.a
        self.css.append(f'@keyframes {name}{{0%{{transform:translateX(0)}}to{{transform:translateX(-{w * n}px)}}}}'
                        f'.{name}{{transform:translateX(-{rest * w}px);animation:{name} {seconds}s steps({n}) infinite}}')
        return self.window(x, y, w, h, f'<g class="{name}">{sheet.svg()}</g>')

    def slide(self, dx, dy, seconds, steps=None):
        """Endless drift by (dx, dy), for belts, pipes and clouds."""
        self.k += 1
        name = f'k{self.k}'
        how = f'steps({steps})' if steps else 'linear'
        self.css.append(f'@keyframes {name}{{0%{{transform:translate(0,0)}}to{{transform:translate({dx}px,{dy}px)}}}}'
                        f'.{name}{{animation:{name} {seconds}s {how} infinite}}')
        return name

    @staticmethod
    def window(x, y, w, h, inner):
        return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'

    @staticmethod
    def group(cls, *inner):
        c = f' class="{cls}"' if cls else ''
        return f'<g{c}>' + ''.join(p.svg() if isinstance(p, Px) else p for p in inner) + '</g>'

    @staticmethod
    def at(x, y, *inner):
        return f'<g transform="translate({x} {y})">' + ''.join(p.svg() if isinstance(p, Px) else p for p in inner) + '</g>'

    # captions ---------------------------------------------------------------
    def say(self, x, y, lines, t0, t1, ink, paper, caret, pace=.045):
        """Type the lines one letter at a time from t0, wipe them away at t1."""
        out, t = [], t0
        for i, line in enumerate(lines):
            w, n = text_width(line), len(line)
            g = Px(w + 1, 14)
            write(g, 0, 11, line, ink)
            end = t + n * pace
            self.k += 1
            name = f'k{self.k}'
            far = w + 6
            self.css.append(
                f'@keyframes {name}{{0%,{n3(t / self.T * 100)}%{{transform:translateX(0);animation-timing-function:steps({n})}}'
                f'{n3(end / self.T * 100)}%,to{{transform:translateX({far}px)}}}}'
                f'.{name}{{transform:translateX({far}px);animation:{name} {self.T}s linear infinite}}')
            cover = (f'<g class="{name}"><path fill="{paper}" d="M0 0h{w + 6}v14h-{w + 6}z"/>'
                     f'<path fill="{caret}" d="M0 1h4v10h-4z"/></g>')
            show = self.when((t if i else t0, t1))
            out.append(self.group(show, self.window(x, y + i * 14 - 11, w + 5, 14, g.svg() + cover)))
            t = end + .1
        return ''.join(out)

    # output -----------------------------------------------------------------
    def save(self, path, corner=5):
        w, h = self.w, self.h
        steps = {5: [5, 3, 2, 1, 1], 0: []}[corner]
        pts = [(steps[0], 0)] if steps else [(0, 0)]
        clip = ''
        if steps:
            left = [(s, i) for i, s in enumerate(steps)]
            d = f'M0 {len(steps)}h{w}v{h - 2 * len(steps)}h-{w}z'
            for s, i in left:
                d += f'M{s} {i}h{w - 2 * s}v1h-{w - 2 * s}zM{s} {h - 1 - i}h{w - 2 * s}v1h-{w - 2 * s}z'
            clip = f'<clipPath id="c"><path d="{d}"/></clipPath>'
        css = 'g,svg,path{transform-box:view-box}' + ''.join(self.css)
        css += '#still:target~*,#still:target~* *{animation:none!important}'
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * 3}" height="{h * 3}" '
             f'shape-rendering="crispEdges" role="img" aria-labelledby="t"><title id="t">{self.label}</title>'
             f'<style>{css}</style><g id="still"/><defs>{clip}{"".join(self.defs)}</defs>'
             f'<g{" clip-path=%surl(#c)%s" % (chr(34), chr(34)) if clip else ""}>{"".join(self.body)}</g></svg>')
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(s)
        return len(s)


def every(a, b, gap, seq):
    """Cues that repeat seq from second a until second b."""
    return [(round(a + i * gap, 3), seq[i % len(seq)]) for i in range(math.ceil((b - a) / gap - 1e-6))]
