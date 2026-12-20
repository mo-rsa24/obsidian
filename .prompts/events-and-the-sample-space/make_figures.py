"""Draws the three pictures for the vault note Events And The Sample Space, from the prompts in
../Events And The Sample Space.md. Every cell, coin and count comes from the 36 dice pairs listed here,
and the run pane prints what the note's events.py script prints when it is run.

Run:  python3 make_figures.py
Writes SVG and PNG attempts to ~/.cache/codex-drop/obsidian/events-and-sample-space/ and the WebP
(quality 90) to the note's assets/ folder. Each figure is laid out in 800-unit coordinates
(the reading width) and rasterised at 2x. Needs cairosvg, Pillow, DejaVu Sans and Ubuntu Mono.
"""
import os
import re
import subprocess
import sys
import tempfile
from itertools import product
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, '..', '..', 'Mathematics', 'Statistics', 'Probability'))
NOTE = os.path.join(NOTES, 'Events And The Sample Space.md')
ASSETS = os.path.join(NOTES, 'assets')
DROP = os.path.expanduser('~/.cache/codex-drop/obsidian/events-and-sample-space')
SCALE = 2

INK, MUTE, CARD, LINE, TINT = '#1e293b', '#5b6675', '#ffffff', '#cbd5e1', '#f6f8fb'
GREY, GREY_T = '#9aa3b0', '#f4f5f7'
BLUE, BLUE_T = '#2563eb', '#cfe0ff'
GREEN, GREEN_T = '#15803d', '#cdeed8'                # the second event, sum is 12
ORANGE, ORANGE_T, ORANGE_D = '#d9690a', '#fdd9ae', '#7c3a03'
RED = '#b91c1c'
SANS, MONO = 'DejaVu Sans', 'Ubuntu Mono'

OMEGA = list(product(range(1, 7), repeat=2))        # (first die, second die)
SEVEN = {w for w in OMEGA if sum(w) == 7}
TWELVE = {w for w in OMEGA if sum(w) == 12}
assert len(OMEGA) == 36 and len(SEVEN) == 6 and TWELVE == {(6, 6)}

_fonts = {}


def width(t, size, bold=False, mono=False):
    from PIL import ImageFont
    spec = (MONO if mono else SANS) + (':bold' if bold else '')
    if spec not in _fonts:
        path = subprocess.check_output(['fc-match', '-f', '%{file}', spec]).decode()
        _fonts[spec] = ImageFont.truetype(path, 200)
    return _fonts[spec].getlength(t) * size / 200


class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.parts, self.labels = [], []

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, t, size=18, fill=INK, bold=False, mono=False, anchor='start'):
        assert size >= 18, t
        w = width(t, size, bold, mono)
        x0 = {'start': x, 'middle': x - w / 2, 'end': x - w}[anchor]
        self.add(f'<text x="{x0:.1f}" y="{y:.1f}" font-family="{MONO if mono else SANS}" font-size="{size}" '
                 f'font-weight="{700 if bold else 400}" fill="{fill}" xml:space="preserve">{escape(t)}</text>')
        self.labels.append((x0, y - size * 0.76, x0 + w, y + size * 0.22, t))

    def output(self, x, y, t, size=21, fill=INK, squeeze=0.9):
        """One line of program output in the monospace face, narrowed so the longest line fits."""
        w = width(t, size, mono=True) * squeeze
        self.add(f'<text transform="translate({x:.1f},{y:.1f}) scale({squeeze},1)" font-family="{MONO}" '
                 f'font-size="{size}" fill="{fill}" xml:space="preserve">{escape(t)}</text>')
        self.labels.append((x, y - size * 0.76, x + w, y + size * 0.22, t))

    def vtext(self, x, y, t, size=18, fill=MUTE):
        """Text read bottom to top, centred on (x, y)."""
        w = width(t, size)
        self.add(f'<text transform="translate({x:.1f},{y:.1f}) rotate(-90)" x="{-w / 2:.1f}" y="{size * .35:.1f}" '
                 f'font-family="{SANS}" font-size="{size}" fill="{fill}">{escape(t)}</text>')
        self.labels.append((x - size * .5, y - w / 2, x + size * .5, y + w / 2, t))

    def rect(self, x, y, w, h, fill='none', stroke='none', sw=1.0, rx=0):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{sw}"/>')

    def card(self, x, y, w, h, fill=TINT, stroke=LINE):
        self.add(f'<rect x="{x + 1.5:.1f}" y="{y + 3:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" fill="#0f172a" fill-opacity="0.07"/>')
        self.rect(x, y, w, h, fill, stroke, 1.3, 12)

    def arrow(self, x1, y1, x2, y2, col=INK, w=2.2, head=10):
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}"/>')
        lx, ly = bx + head * .45 * math.sin(a), by - head * .45 * math.cos(a)
        rx, ry = bx - head * .45 * math.sin(a), by + head * .45 * math.cos(a)
        self.add(f'<polygon points="{x2:.1f},{y2:.1f} {lx:.1f},{ly:.1f} {rx:.1f},{ry:.1f}" fill="{col}"/>')

    def check(self, name):
        bad = [f'{name}: off canvas: {t}' for x0, y0, x1, y1, t in self.labels
               if x0 < 0 or y0 < 0 or x1 > self.w or y1 > self.h]
        for i, a in enumerate(self.labels):
            for b in self.labels[i + 1:]:
                if a[0] < b[2] - 1 and b[0] < a[2] - 1 and a[1] < b[3] - 1 and b[1] < a[3] - 1:
                    bad.append(f'{name}: overlap: {a[4]!r} and {b[4]!r}')
        if bad:
            sys.exit('\n'.join(bad))

    def save(self, name):
        import io
        import cairosvg
        from PIL import Image
        self.check(name)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
               f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>' + ''.join(self.parts) + '</svg>')
        os.makedirs(DROP, exist_ok=True)
        open(os.path.join(DROP, name + '.svg'), 'w').write(svg)
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=self.w * SCALE, output_height=self.h * SCALE)
        open(os.path.join(DROP, name + '.png'), 'wb').write(png)
        Image.open(io.BytesIO(png)).convert('RGB').save(os.path.join(ASSETS, name + '.webp'), 'WEBP', quality=90, method=6)
        print(name, f'{self.w * SCALE}x{self.h * SCALE}', len(self.labels), 'labels')


# ---- drawn objects -------------------------------------------------------------------------
PIPS = {3: [(.26, .26), (.5, .5), (.74, .74)], 4: [(.27, .27), (.73, .27), (.27, .73), (.73, .73)]}


def die(c, x, y, s, face):
    """A white cube with rounded corners: front face of side s at (x, y), top and right side behind it."""
    d = s * .24
    c.add(f'<polygon points="{x + 3},{y + 1} {x + d},{y - d} {x + s + d},{y - d} {x + s - 2},{y + 2}" fill="#eef0f4" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>')
    c.add(f'<polygon points="{x + s - 2},{y + 2} {x + s + d},{y - d} {x + s + d},{y + s - d} {x + s - 1},{y + s - 3}" fill="#d9dde5" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>')
    c.rect(x, y, s, s, '#ffffff', INK, 1.6, s * .18)
    for u, v in PIPS[face]:
        c.add(f'<circle cx="{x + u * s:.1f}" cy="{y + v * s:.1f}" r="{s * .085:.1f}" fill="#000000"/>')


def cells(c, x0, y0, cs, event=(), labels=False, other=()):
    """The 6 by 6 grid: first die down, second die across. Event cells are blue, a second event's green."""
    for i, j in OMEGA:
        hit = (i, j) in event
        c.rect(x0 + (j - 1) * cs, y0 + (i - 1) * cs, cs, cs, BLUE_T if hit else GREEN_T if (i, j) in other else CARD, GREY, .9)
    for i, j in sorted(event):
        c.rect(x0 + (j - 1) * cs, y0 + (i - 1) * cs, cs, cs, 'none', BLUE, 3 if cs > 25 else 2)
    for i, j in sorted(other):
        c.rect(x0 + (j - 1) * cs, y0 + (i - 1) * cs, cs, cs, 'none', GREEN, 3 if cs > 25 else 2)
    if labels:
        for i, j in OMEGA:
            hit = (i, j) in event
            c.text(x0 + (j - .5) * cs, y0 + (i - .5) * cs + 6.5, f'{i},{j}', 18, INK if hit else MUTE, hit, anchor='middle')


def ring(c, x0, y0, cs, cell):
    i, j = cell
    c.rect(x0 + (j - 1) * cs - 1, y0 + (i - 1) * cs - 1, cs + 2, cs + 2, 'none', INK, 3.4 if cs > 25 else 2.4, 7 if cs > 25 else 4)


def disc(c, cx, top, w, t, ry):
    """One coin seen slightly from above, as part of a stack: width w, thickness t."""
    r = w / 2
    c.add(f'<path d="M{cx - r:.1f},{top:.1f} v{t} a{r},{ry} 0 0 0 {w},0 v{-t}" fill="{ORANGE}" stroke="{ORANGE_D}" stroke-width="1.3"/>')
    c.add(f'<ellipse cx="{cx:.1f}" cy="{top:.1f}" rx="{r}" ry="{ry}" fill="{ORANGE_T}" stroke="{ORANGE_D}" stroke-width="1.3"/>')


def stack(c, cx, bottom, n, w, t, ry, gap):
    """n coins whose lowest one has its lowest point at bottom. Returns the y of the top face."""
    top = bottom - ry - t
    for k in range(n):
        disc(c, cx, top - k * (t + gap), w, t, ry)
    return top - (n - 1) * (t + gap)


# ---- picture 1: the form -------------------------------------------------------------------
def the_form():
    cs, y0 = 38, 92
    xa, xb = 136, 564
    c = Canvas(800, 382)
    for x0, title, event in ((xa, 'Ω: 36 outcomes', ()), (xb, 'A: sum is 7', SEVEN)):
        mid = x0 + 3 * cs
        c.text(mid, 28, title, 21, BLUE if event else INK, True, anchor='middle')
        c.text(mid, 58, 'second die', 18, MUTE, anchor='middle')
        for k in range(1, 7):
            c.text(x0 + (k - .5) * cs, y0 - 9, str(k), 18, MUTE, anchor='middle')
            c.text(x0 - 12, y0 + (k - .5) * cs + 6.5, str(k), 18, MUTE, anchor='middle')
        cells(c, x0, y0, cs, event, labels=True)
        c.vtext(x0 - 32, y0 + 4 * cs, 'first die')
    ring(c, xa, y0, cs, (3, 4))
    # one roll: the arrow runs along the line between rows 2 and 3, so it covers no cell label
    yb = y0 + 2 * cs
    die(c, 6, yb - 15, 34, 3)
    die(c, 54, yb - 15, 34, 4)
    c.text(50, yb + 48, 'one roll', 18, INK, True, anchor='middle')
    c.arrow(100, yb, xa + 3 * cs - 2, yb)
    # left grid to right grid
    y_mid = y0 + 3 * cs
    c.arrow(xa + 6 * cs + 9, y_mid, xb - 44, y_mid, w=2.6, head=12)
    c.text((xa + 6 * cs + 9 + xb - 44) / 2, y_mid - 13, 'is the sum 7?', 18, INK, True, anchor='middle')
    # one tag on the outline of the coloured set
    bottom = y0 + 6 * cs
    c.add(f'<line x1="{xb + cs / 2}" y1="{bottom}" x2="{xb + cs / 2}" y2="{bottom + 17}" stroke="{BLUE}" stroke-width="3"/>')
    c.rect(xb, bottom + 16, width('P(A) = 6/36', 20, True) + 26, 38, BLUE_T, BLUE, 2, 19)
    c.text(xb + 13, bottom + 42, 'P(A) = 6/36', 20, '#163f9e', True)
    c.save('events-and-sample-space-the-form')


# ---- picture 2: the mechanism --------------------------------------------------------------
def the_mechanism():
    cs, x0, y0, d = 50, 40, 68, 47
    c = Canvas(800, 432)
    c.card(8, 8, 366, 412)
    c.card(388, 8, 402, 412)
    c.text(191, 43, 'every outcome: the same share', 18, INK, True, anchor='middle')
    c.text(589, 43, 'an event: add its members', 18, INK, True, anchor='middle')
    cells(c, x0, y0, cs, SEVEN, other=TWELVE)
    for i, j in OMEGA:
        cx, cy = x0 + (j - .5) * cs, y0 + (i - .5) * cs
        c.add(f'<circle cx="{cx}" cy="{cy}" r="{d / 2}" fill="{ORANGE_T}" stroke="{ORANGE}" stroke-width="1.8"/>')
        c.text(cx, cy + 6.5, '1/36', 18, ORANGE_D, anchor='middle')
    c.text(x0 + 3 * cs, y0 + 6 * cs + 36, '36 × 1/36 = 1', 22, INK, True, anchor='middle')
    sx, right = 468, x0 + 6 * cs
    # sum is 7: six coins, the arrow leaves the top end of the blue diagonal
    y7 = y0 + cs / 2
    c.arrow(right + 2, y7, sx - d / 2 - 8, y7, BLUE, 2.8, 12)
    base = y0 + 3 * cs + 4
    top = stack(c, sx, base, 6, d, 15, 8, 5)
    c.text(sx + d / 2 + 18, (top + base) / 2 + 2, 'sum is 7: 6/36', 20, BLUE, True)
    # sum is 12: one coin, taken from cell 6,6
    y12 = y0 + 5.5 * cs
    c.arrow(right + 2, y12, sx - d / 2 - 8, y12, GREEN, 2.8, 12)
    stack(c, sx, y12 + 15, 1, d, 15, 8, 5)
    c.text(sx + d / 2 + 18, y12 + 7, 'sum is 12: 1/36', 20, GREEN, True)
    c.save('events-and-sample-space-the-mechanism')


# ---- picture 3: the deep-dive sheet --------------------------------------------------------
def captured_run():
    """The lines events.py prints, by running the script exactly as the note gives it."""
    blocks = re.findall(r'```python\n(.*?)```', open(NOTE, encoding='utf-8').read(), re.S)
    script = next(b for b in blocks if b.startswith('# An event is a set'))
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'events.py')
        open(path, 'w', encoding='utf-8').write(script)
        out = subprocess.check_output([sys.executable, '-I', path], cwd=tmp, text=True)
    return out.rstrip('\n').split('\n')


def the_sheet():
    run = captured_run()
    assert len(run) == 14, run
    # markers 1 to 10 sit on the same lines as in events-and-sample-space-events-output.png
    marked = ['omega holds', 'slip:', 'outcomes per sum', 'sum is 7:', '  |A| = 6', '  p0 added',
              'sum is 12:', 'first die even', 'sum is 13', 'any outcome']
    markers = {next(k for k, line in enumerate(run) if line.startswith(start)): n for n, start in enumerate(marked, 1)}
    line_h, run_top = 29, 408
    run_h = 56 + line_h * (len(run) + 1) + 6
    cards_top = run_top + run_h + 16
    c = Canvas(800, cards_top + 226)

    def pane(y, h, title):
        c.card(8, y, 784, h)
        c.text(24, y + 31, title, 21, INK, True)

    # pane 1, a reminder of the form: one roll, one ringed cell, six blue cells
    pane(8, 176, 'The form')
    cs, y0, xa, xb = 20, 52, 250, 500
    cells(c, xa, y0, cs)
    ring(c, xa, y0, cs, (3, 4))
    cells(c, xb, y0, cs, SEVEN)
    yb = y0 + 2 * cs
    die(c, 118, yb - 13, 30, 3)
    die(c, 162, yb - 13, 30, 4)
    c.arrow(204, yb, xa + 3 * cs - 2, yb, head=9)
    c.arrow(xa + 6 * cs + 16, y0 + 3 * cs, xb - 16, y0 + 3 * cs, head=11)

    # pane 2, a reminder of the mechanism: 36 equal coins, the event's coins stacked
    pane(200, 192, 'The mechanism')
    cs, x0, y0 = 23, 250, 240
    cells(c, x0, y0, cs, SEVEN, other=TWELVE)
    for i, j in OMEGA:
        c.add(f'<circle cx="{x0 + (j - .5) * cs}" cy="{y0 + (i - .5) * cs}" r="8.5" fill="{ORANGE_T}" stroke="{ORANGE}" stroke-width="1.5"/>')
    sx, right = 500, x0 + 6 * cs
    c.arrow(right + 2, y0 + cs / 2, sx - 30, y0 + cs / 2, BLUE, 2.4, 10)
    stack(c, sx, y0 + 3 * cs + 8, 6, 36, 7, 5, 3)
    c.arrow(right + 2, y0 + 5.5 * cs, sx - 30, y0 + 5.5 * cs, GREEN, 2.4, 10)
    stack(c, sx, y0 + 5.5 * cs + 8, 1, 36, 7, 5, 3)

    # pane 3, the captured run
    pane(run_top, run_h, 'The run')
    y = run_top + 66
    c.rect(20, run_top + 44, 760, run_h - 56, '#ffffff', LINE, 1.2, 8)
    c.output(60, y, '$ python3 events.py', fill=MUTE)
    for k, line in enumerate(run):
        yy = y + (k + 1) * line_h
        c.output(60, yy, line)
        if k in markers:
            c.add(f'<circle cx="39" cy="{yy - 6.5}" r="13" fill="{RED}"/>')
            n = str(markers[k])
            c.add(f'<text x="{39 - width(n, 15, True) / 2:.1f}" y="{yy - 1:.1f}" font-family="{SANS}" font-size="15" font-weight="700" fill="#ffffff">{n}</text>')

    # pane 4, four readings, each beside a small drawing of what it says
    pane(cards_top, 212, 'Reading it')
    items = ['name the set first', 'count it over 36', '11 sums are not equally likely', 'empty set 0, whole space 1']
    for k, label in enumerate(items):
        x, yy = 20 + (k % 2) * 384, cards_top + 46 + (k // 2) * 80
        c.card(x, yy, 376, 70, '#ffffff')
        gx, gy = x + 12, yy + 14
        if k == 0:
            cells(c, gx + 8, gy, 7, SEVEN)
        elif k == 1:
            cells(c, gx + 8, gy, 7, {(i, j) for i, j in OMEGA if i % 2 == 0})
        elif k == 2:
            for s in range(2, 13):
                n = sum(1 for w in OMEGA if sum(w) == s)
                c.rect(gx + (s - 2) * 5.4, gy + 42 - 7 * n, 4.2, 7 * n, MUTE)
        else:
            cells(c, gx, gy + 8, 4.6)
            cells(c, gx + 34, gy + 8, 4.6, set(OMEGA))
        tx = x + 82
        if width(label, 18, True) <= 376 - 90:
            c.text(tx, yy + 42, label, 18, INK, True)
        else:
            head, tail = label.rsplit(' ', 2)[0], ' '.join(label.rsplit(' ', 2)[1:])
            c.text(tx, yy + 31, head, 18, INK, True)
            c.text(tx, yy + 56, tail, 18, INK, True)
    c.save('events-and-sample-space-deep-dive-sheet')


if __name__ == '__main__':
    the_form()
    the_mechanism()
    the_sheet()
