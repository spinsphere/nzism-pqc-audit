#!/usr/bin/env python3
"""December 2026 update: the paper's title read one phrase at a time, plus the telephone game,
the two knobs, the galactic scale and a revised timeline.

    python3 generate_update.py     # writes the new SVG files next to this script

Uses the drawing helpers in generate.py; no existing file is overwritten. The phrase-by-phrase
structure follows Anastasia Marchenkova's video "The Truth About Anthropic 'Breaking Encryption'"
(https://www.youtube.com/watch?v=kWq9EZRaYmE); the drawings and numbers are ours.
"""
import math, os, random, re
from generate import (T, C, L, R, arrow, Anim, escape, OUT, FONT,
                      BG, PANEL, GRID, CYAN, SILVER, WHITE, GREEN, RED, AMBER, DIM)

VIOLET = "#B48CFF"
CELL = [CYAN, "#4FB3D9", "#2A7FA8", "#1F5F80"]  # shades for "numbers" in a block


def static(name, title, desc, body, h, sub=None):
    head = [R(0, 0, 720, h, BG, 10), T(30, 44, title, 25, CYAN, "start", 700)]
    if sub:
        head.append(T(30, 70, sub, 16, SILVER, "start"))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}" '
           f'font-family="{FONT}" role="img" aria-labelledby="t d">\n<title id="t">{escape(title)}</title>\n'
           f'<desc id="d">{escape(desc)}</desc>\n' + "\n".join(head + body) + "\n</svg>\n")
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)


def draw(A, path_d, colour, a, b, w=5, extra=""):
    """A path that draws itself between second a and second b, then stays until the loop ends."""
    n = A._name()
    A.css.append(f"@keyframes {n}{{0%,{A.pc(a)}{{stroke-dashoffset:1}}{A.pc(b)},100%{{stroke-dashoffset:0}}}}"
                 f" .{n}{{stroke-dasharray:1;animation:{n} {A.s}s linear infinite}}")
    return (f'<path class="{n}" d="{path_d}" pathLength="1" fill="none" stroke="{colour}" stroke-width="{w}" '
            f'stroke-linecap="round" {extra}/>')


def rich(x, y, s, size=16, fill=WHITE, anchor="middle", weight=400):
    """Text in which every 2^N is drawn with a raised exponent."""
    out = ""
    for p in re.split(r"(2\^\d+)", s):
        if p.startswith("2^"):
            out += (f'2<tspan dy="{-size * 0.4:.1f}" font-size="{size * 0.66:.1f}">{p[2:]}</tspan>'
                    f'<tspan dy="{size * 0.4:.1f}"> </tspan>')
        else:
            out += escape(p)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{out}</text>')


def sup(x, y, base, exp, size, colour, anchor="start", weight=700):
    """'2^64' drawn with a raised exponent."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{colour}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{escape(base)}<tspan dy="{-size * 0.42:.1f}" font-size="{size * 0.62:.1f}">'
            f'{escape(exp)}</tspan></text>')


# ---------------------------------------------------------------- the telephone game (static)
def telephone():
    rows = [("23 Nov", "“AI proved P = NP”",
             ["Labs proved VP ≠ VNP, a cousin of P vs NP.", "It says some problems are hard: the", "opposite of a shortcut."]),
            ("28-29 Nov", "“A lab cracked RSA”",
             ["No evidence, then or since. The paper", "that came out on 30 November was about", "lattices, and impractical."]),
            ("3 Dec", "“P-256 was broken”",
             ["A source told Bruce Schneier so. To", "cryptographers, “broken” can mean weaker", "than thought. Unconfirmed."]),
            ("4 Dec", "“OpenAI proved P = BQP”",
             ["OpenAI denied it. No paper existed.", "Bitcoin still fell by up to 20%", "within a day."])]
    h, top, step = 640, 92, 126
    body = [T(30, 72, "What spread, and what was actually there", 16, SILVER, "start")]
    for i, (date, rumour, lines) in enumerate(rows):
        y = top + i * step
        body += [R(30, y, 660, step - 12, PANEL, 8),
                 T(48, y + 34, date, 15, SILVER, "start", 700),
                 T(48, y + 66, rumour, 19, RED, "start", 700),
                 T(48, y + 92, "what spread", 13, SILVER, "start"),
                 L(340, y + 16, 340, y + step - 28, GRID, 2),
                 T(356, y + 28, "what was there", 13, GREEN, "start", 700)]
        body += [T(356, y + 52 + 22 * k, t, 14.5, WHITE, "start") for k, t in enumerate(lines)]
    body.append(T(360, h - 20, "After Anastasia Marchenkova's account of the fortnight", 14, SILVER))
    static("telephone-game", "The telephone game",
           "Four claims that spread between 23 November and 4 December 2026, each set against what was actually "
           "published or confirmed.", body, h)


# ---------------------------------------------------------------- 2. quasi-polynomial: three growth curves
def quasi_polynomial():
    A = Anim(30, 21)
    x0, x1, y0, y1 = 110, 680, 496, 110       # plot box: n from 0 to 1024; work from 2^0 to 2^320
    X = lambda n: x0 + (x1 - x0) * n / 1024
    Y = lambda bits: y0 - (y0 - y1) * min(bits, 330) / 320
    lg = lambda n: math.log2(n)

    def path(f, n_from=2, n_to=1024, step=4):
        pts = [(X(n), Y(f(n))) for n in range(n_from, n_to + 1, step) if f(n) <= 330]
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

    body = [R(20, 82, 680, 476, PANEL, 8), L(x0, y0, x1, y0, SILVER, 2), L(x0, y0, x0, y1 - 6, SILVER, 2)]
    for bits in (100, 200, 300):
        body += [L(x0, Y(bits), x1, Y(bits), GRID, 1), sup(x0 - 12, Y(bits) + 6, "2", str(bits), 16, SILVER, "end", 400)]
    body += [T(x0 - 12, y0 + 6, "1", 16, SILVER, "end"),
             T((x0 + x1) / 2, y0 + 50, "size of the problem, n →", 15, SILVER),
             T(x0 + 10, y1 + 2, "steps needed", 15, SILVER, "start")]
    for n in (256, 512, 1024):
        body.append(T(X(n), y0 + 26, str(n), 14, SILVER))
    expo = lambda n: 0.292 * n            # lattice sieving, ordinary computers: about 2^(0.292 n)
    quasi = lambda n: lg(n) ** 2          # one example of quasi-polynomial: 2^((log n)^2)
    poly = lambda n: 3 * lg(n)            # n^3, the shape of Shor's algorithm against RSA
    big = lambda n: 4 * lg(n) ** 2        # the same shape with a larger constant
    body += [draw(A, path(expo), GREEN, 0.5, 4.5, 5),
             A.show(T(X(760) - 14, Y(expo(760)) - 8, "exponential", 18, GREEN, "end", 700), 3.5, 30),
             draw(A, path(poly), RED, 6.5, 9.5, 5),
             A.show(T(X(1024) - 4, Y(poly(1024)) - 12, "polynomial (Shor vs RSA)", 18, RED, "end", 700), 8.5, 30),
             draw(A, path(quasi), AMBER, 12.5, 16, 6),
             A.show(T(X(1024) - 4, Y(quasi(1024)) - 14, "quasi-polynomial", 18, AMBER, "end", 700), 15, 30)]
    # where the example curves cross (about n = 200)
    cross = next(n for n in range(64, 1024) if quasi(n) < expo(n))
    body.append(A.show(C(X(cross), Y(quasi(cross)), 13, "none", f'stroke="{WHITE}" stroke-width="3"') +
                       T(X(cross) - 18, Y(quasi(cross)) - 20, "they cross", 15, WHITE, "end", 700), 18, 23))
    body.append(A.show(draw(A, path(big), AMBER, 23.5, 25.5, 4, 'stroke-dasharray="1" opacity="0.8"') +
                       T(X(560), Y(300) + 4, "same shape, bigger constant", 15, AMBER, "start", 700), 23, 30))
    body += [A.caption(["Today's best attacks on lattices grow exponentially:", "each step up in size multiplies the work."], 0, 6),
             A.caption(["Shor's algorithm breaks RSA because its work grows", "only polynomially. A big quantum computer copes."], 6, 12),
             A.caption(["Quasi-polynomial sits in between. Steeper than", "polynomial, but it flattens out against exponential."], 12, 18),
             A.caption(["At small sizes it can even be worse than exponential.", "Where the curves cross depends on hidden constants."], 18, 23),
             A.caption(["Raise the constants and the crossing moves off the", "chart. The paper's real constants: “galactic”."], 23, 30)]
    A.save("title-2-quasi-polynomial", "Quasi-polynomial: between the two",
           "Work needed against problem size for three kinds of algorithm: exponential (today's lattice attacks), "
           "polynomial (Shor's algorithm against RSA) and quasi-polynomial, which lies between them for large sizes. "
           "Illustrative curves: 2 to the 0.292n, n cubed, and 2 to the (log n) squared.", body)


# ---------------------------------------------------------------- 3. integral lattices and the two hard questions
def integral():
    A = Anim(27, 6)
    u = 34
    ox, oy = 250, 330
    b1, b2 = (3, 1), (-1, 2)                       # whole-number coordinates
    P = lambda i, j, cx=ox, cy=oy: (cx + u * (i * b1[0] + j * b2[0]), cy - u * (i * b1[1] + j * b2[1]))
    inside = lambda x, y: 34 < x < 686 and 92 < y < 548
    body = ['<defs><clipPath id="ic"><rect x="20" y="82" width="680" height="476" rx="8"/></clipPath></defs>',
            R(20, 82, 680, 476, PANEL, 8)]
    grid = "".join(C(*P(i, j), 5, SILVER) for i in range(-6, 7) for j in range(-8, 9) if inside(*P(i, j)))
    # scene 1: two arrows, and every dot product is a whole number
    s1 = (grid + arrow(ox, oy, *P(1, 0), CYAN, 5) + arrow(ox, oy, *P(0, 1), AMBER, 5) + C(ox, oy, 7, WHITE) +
          T(P(1, 0)[0] + 14, P(1, 0)[1] + 6, "a = (3, 1)", 17, CYAN, "start", 700) +
          T(P(0, 1)[0] - 10, P(0, 1)[1] - 10, "b = (−1, 2)", 17, AMBER, "end", 700) +
          R(470, 110, 210, 120, BG, 8, f'stroke="{GREEN}" stroke-width="2"') +
          T(575, 142, "a · a = 10", 18, WHITE, weight=700) + T(575, 170, "a · b = −1", 18, WHITE, weight=700) +
          T(575, 198, "b · b = 5", 18, WHITE, weight=700) + T(575, 222, "always whole numbers", 14, GREEN, weight=700))
    body.append(A.show(s1, 0, 9))
    # scene 2: shortest vector
    rnd = random.Random(3)
    cands = [(i, j) for i in range(-3, 4) for j in range(-3, 4) if (i, j) != (0, 0) and inside(*P(i, j))]
    rnd.shuffle(cands)
    faint = "".join(L(ox, oy, *P(i, j), AMBER, 2, 'opacity="0.35"') for i, j in cands[:22])
    s2 = grid + faint + arrow(ox, oy, *P(0, 1), AMBER, 6) + C(ox, oy, 8, WHITE)
    body.append(f'<g clip-path="url(#ic)">{A.show(s2, 9, 18)}</g>')
    body.append(A.show(T(P(0, 1)[0] - 12, P(0, 1)[1] - 12, "shortest", 17, AMBER, "end", 700), 12, 18))
    # scene 3: same grid, turned?
    lx, rx, cy, u3 = 190, 530, 315, 17
    Q = lambda i, j: (u3 * (i * b1[0] + j * b2[0]), -u3 * (i * b1[1] + j * b2[1]))
    left = "".join(C(lx + Q(i, j)[0], cy + Q(i, j)[1], 4, CYAN) for i in range(-8, 9) for j in range(-9, 10)
                   if math.hypot(*Q(i, j)) < 150)
    th = math.radians(38)
    def turned(i, j):
        x, y = Q(i, j)
        return rx + x * math.cos(th) - y * math.sin(th), cy + x * math.sin(th) + y * math.cos(th)
    right = "".join(C(*turned(i, j), 4, AMBER) for i in range(-8, 9) for j in range(-9, 10)
                    if math.dist(turned(i, j), (rx, cy)) < 150)
    s3 = left + right + T(360, cy + 12, "= ?", 40, WHITE, weight=700)
    body.append(A.show(s3, 18, 27))
    body += [A.caption(["An integral lattice: measure any two arrows against", "each other and you always get a whole number."], 0, 9),
             A.caption(["Hard question 1: which jump to another point is", "shortest? Easy to see in 2-D; not in 500-D."], 9, 18),
             A.caption(["Hard question 2: are these the same grid, turned?", "Also hard, in high dimensions."], 18, 27)]
    A.save("title-3-integral-lattices", "Integral lattices, and two hard questions",
           "A grid generated by the arrows (3,1) and (-1,2), whose dot products are whole numbers; then the "
           "shortest-vector question; then the question of whether two grids are rotated copies of each other.", body)


# ---------------------------------------------------------------- 4. module lattices: one big random grid, or a few blocks
def module():
    A = Anim(20, 15)
    rnd = random.Random(11)
    body = [R(20, 82, 680, 476, PANEL, 8)]
    n, s, x0, y0 = 22, 15, 60, 120
    big = "".join(R(x0 + c * s, y0 + r * s, s - 2, s - 2, rnd.choice(CELL), 2) for r in range(n) for c in range(n))
    big += (T(x0 + n * s / 2, y0 + n * s + 34, "one big random grid", 18, WHITE, weight=700) +
            T(520, 220, "Unstructured", 22, SILVER, weight=700) + T(520, 262, "10-22 KB", 40, AMBER, weight=700) +
            T(520, 292, "public keys (FrodoKEM)", 16, SILVER) + T(520, 318, "not chosen by NIST", 16, SILVER))
    body.append(A.show(big, 0, 8))
    # module: 2 x 2 blocks, each block one random row plus rows generated from it
    def block(bx, by, size=8, cs=17, seed=0):
        r2 = random.Random(seed)
        row = [r2.choice(CELL) for _ in range(size)]
        out = ""
        for r in range(size):
            shifted = row[-r:] + row[:-r] if r else row
            for c in range(size):
                out += R(bx + c * cs, by + r * cs, cs - 2, cs - 2, shifted[c], 2, "" if r == 0 else 'opacity="0.45"')
        return out + R(bx - 3, by - 3, size * cs + 4, cs + 4, "none", 3, f'stroke="{WHITE}" stroke-width="2"')
    blocks = "".join(block(70 + c * 160, 130 + r * 160, seed=3 * r + c) for r in range(2) for c in range(2))
    blocks += (T(215, 470, "a 2 × 2 grid of blocks", 18, WHITE, weight=700) +
               T(520, 220, "Module lattice", 22, SILVER, weight=700) + T(520, 262, "800 bytes", 40, GREEN, weight=700) +
               T(520, 292, "public key (ML-KEM-512)", 16, SILVER) +
               T(520, 330, "outlined row: stored", 15, WHITE) + T(520, 352, "faded rows: generated", 15, SILVER))
    body.append(A.show(blocks, 8, 20))
    body += [A.caption(["Without structure, a lattice scheme works with one", "large random grid of numbers, and keys get big."], 0, 8),
             A.caption(["A module lattice uses a small grid of blocks. Each", "block is one stored row that generates the rest."], 8, 14),
             A.caption(["ML-KEM and ML-DSA are both module lattices:", "the “ML” in their names."], 14, 20)]
    A.save("title-4-module-lattices", "Module lattices: blocks, not one big grid",
           "On the left, an unstructured random grid with public keys of 10 to 22 kilobytes (FrodoKEM). On the right, "
           "a two-by-two grid of blocks, each generated from one stored row, as in ML-KEM-512 with an 800-byte "
           "public key.", body)


# ---------------------------------------------------------------- 5. small rank (static)
def small_rank():
    h = 610
    body = [R(20, 82, 680, 330, PANEL, 8)]
    def grid(cx, base, rows, cols, colour, cs):
        x = cx - cols * cs / 2
        return "".join(R(x + c * cs, base - (rows - r) * cs, cs - 2, cs - 2, colour, 2, 'opacity="0.9"')
                       for r in range(rows) for c in range(cols))
    base = 300
    body.append(T(55, 116, "ML-KEM (agreeing keys)", 18, CYAN, "start", 700))
    for i, (lvl, k, pk) in enumerate((("512", 2, "800 B"), ("768", 3, "1,184 B"), ("1024", 4, "1,568 B"))):
        cx = 95 + i * 92
        body += [grid(cx, base, k, k, CYAN, 14), T(cx, base + 26, f"{k} × {k}", 17, WHITE, weight=700),
                 T(cx, base + 48, lvl, 15, SILVER), T(cx, base + 70, pk, 15, SILVER)]
    body.append(T(340, 116, "ML-DSA (signatures)", 18, AMBER, "start", 700))
    for i, (lvl, k, l, pk) in enumerate((("44", 4, 4, "1,312 B"), ("65", 6, 5, "1,952 B"), ("87", 8, 7, "2,592 B"))):
        cx = 375 + i * 80
        body += [grid(cx, base, k, l, AMBER, 10), T(cx, base + 26, f"{k} × {l}", 17, WHITE, weight=700),
                 T(cx, base + 48, lvl, 15, SILVER), T(cx, base + 70, pk, 15, SILVER)]
    fx = 640
    body += [T(fx, 116, "Falcon", 18, VIOLET, weight=700), grid(fx, base, 2, 1, VIOLET, 20),
             T(fx, base + 26, "rank 2", 17, WHITE, weight=700), T(fx, base + 48, "NTRU", 15, SILVER),
             T(fx, base + 70, "897 B", 15, SILVER)]
    body += [T(360, 440, "Each square is one block of 256 numbers (Falcon: 512). B = public-key size in bytes.", 14.5, SILVER),
             T(360, 478, "Rank counts the blocks. ML-KEM gets stronger by adding blocks", 17, WHITE),
             T(360, 503, "of a fixed size. The November attack does better as the blocks", 17, WHITE),
             T(360, 528, "themselves grow. That mismatch is one reason it does not", 17, WHITE),
             T(360, 553, "threaten the standards in practice.", 17, GREEN, weight=700),
             T(360, 592, "Falcon is being standardised as FN-DSA. ML-DSA's grid is k × l.", 14, SILVER)]
    static("title-5-small-rank", "Small rank: how many blocks",
           "Block grids used by ML-KEM (2x2, 3x3, 4x4), ML-DSA (4x4, 6x5, 8x7) and Falcon (rank 2), with public-key "
           "sizes. ML-KEM adds security by adding blocks; the November attack scales with block size.", body, h)


# ---------------------------------------------------------------- 6. power of two: halve, and halve again
def power_of_two():
    A = Anim(20, 14)
    body = [R(20, 82, 680, 476, PANEL, 8)]
    x0, w, y, rh = 44, 500, 110, 47
    levels = [256, 128, 64, 32, 16, 8, 4, 2, 1]
    for k, size in enumerate(levels):
        parts = 2 ** k
        pw = w / parts
        gap = 2 if pw > 6 else 0.6
        row = "".join(R(x0 + p * pw + gap / 2, y + k * rh, pw - gap, rh - 9, "#1F5F80" if size > 1 else CYAN, 4 if pw > 8 else 0.5)
                      for p in range(parts))
        if pw > 30:
            row += "".join(T(x0 + p * pw + pw / 2, y + k * rh + 25, str(size), 16, WHITE, weight=700) for p in range(parts))
        label = {0: "256 numbers", 7: "split 7 (ML-KEM)", 8: "split 8 (ML-DSA)"}.get(k, f"split {k}: {parts} × {size}")
        row += T(x0 + w + 12, y + k * rh + 25, label, 13.5, AMBER if k == 7 else SILVER, "start", 700 if k == 7 else 400)
        body.append(A.show(row, 0.8 + k * 0.9 if k else 0, 20))
    body.append(A.show(L(x0, y + 8 * rh - 5, x0 + w + 140, y + 8 * rh - 5, AMBER, 2, 'stroke-dasharray="6 5"'), 10, 20))
    body += [A.caption(["Each block holds n = 256 numbers. 256 is a power of", "two, so the work can be split in half, again and again."], 0, 9),
             A.caption(["Eight splits take 256 down to single numbers.", "(ML-KEM stops one split early, at pairs.)"], 9, 14),
             A.caption(["About a thousand small steps instead of 65,536", "multiplications. That is why ML-KEM is fast."], 14, 20)]
    A.save("title-6-power-of-two", "Power of two: halve, and halve again",
           "A block of 256 numbers split in half eight times down to single numbers, the basis of the "
           "number-theoretic transform; ML-KEM stops one split early, at pairs.", body)


# ---------------------------------------------------------------- 7. cyclotomic rings: one row, wrapped
def cyclotomic():
    A = Anim(30, 27)
    row = [3, -1, 4, 1, -5, 2, 6, -2]
    n, cs, rs, x0, y0 = 8, 56, 50, 150, 136
    body = [R(20, 82, 680, 476, PANEL, 8)]
    fmt = lambda v: ("−" + str(-v)) if v < 0 else str(v)
    rows, cur = [], row[:]
    for r in range(n):
        rows.append(cur[:])
        cur = [-cur[-1]] + cur[:-1]           # multiply by x in Z[x]/(x^8 + 1)
    t0, dt = 1.0, 1.7
    for r, vals in enumerate(rows):
        y = y0 + r * rs
        g = ""
        for c, v in enumerate(vals):
            wrapped = r > 0 and c == 0
            g += R(x0 + c * cs, y, cs - 6, rs - 6, "#173a52" if r else "#1F5F80", 6,
                   f'stroke="{AMBER}" stroke-width="3"' if wrapped else "")
            g += T(x0 + c * cs + (cs - 6) / 2, y + 29, fmt(v), 19, AMBER if wrapped else (WHITE if r == 0 else SILVER), weight=700)
        body.append(A.show(g, t0 + r * dt if r else 0, 30, 0.3))
    # the wrap arrow for the first shift: out of the last cell, over the top, down the left into row 2
    ex, ey = x0 + n * cs - 6, y0 + 22
    top, lx = y0 - 22, x0 - 30
    wrap = (f'<path d="M{ex:.0f},{ey} C{ex + 28},{ey} {ex + 28},{top} {ex - 4},{top} L{lx + 10},{top} '
            f'Q{lx},{top} {lx},{top + 12} L{lx},{y0 + rs + 10} Q{lx},{y0 + rs + 22} {lx + 12},{y0 + rs + 22} L{x0 - 10},{y0 + rs + 22}" '
            f'fill="none" stroke="{AMBER}" stroke-width="3" stroke-dasharray="7 5"/>'
            f'<polygon points="{x0 - 2},{y0 + rs + 22} {x0 - 14},{y0 + rs + 15} {x0 - 14},{y0 + rs + 29}" fill="{AMBER}"/>'
            + T((x0 + ex) / 2, top - 8, "wraps to the front, × −1", 15, AMBER, weight=700))
    body.append(A.show(wrap, 2.0, 9))
    body.append(A.show(R(x0 - 8, y0 - 8, n * cs + 10, n * rs + 10, "none", 8, f'stroke="{GREEN}" stroke-width="3"'), 16, 30))
    body += [A.caption(["Send just one row. Here it has 8 numbers;", "in ML-KEM it has 256."], 0, 2.5),
             A.caption(["Each next row: shift right one place. The number that", "falls off the end comes back at the front, sign flipped."], 2.5, 9),
             A.caption(["Repeat, and one row rebuilds the whole block.", "That is the ring: polynomials modulo xⁿ + 1."], 9, 16),
             A.caption(["256 numbers stand in for 256 × 256 = 65,536.", "That saving is why keys are so small."], 16, 22),
             A.caption(["The price: the rows are not independent. That", "repeating pattern is structure an attacker can hunt for,"], 22, 26),
             A.caption(["and finding hidden patterns is what quantum", "algorithms are good at."], 26, 30)]
    A.save("title-7-cyclotomic-rings", "Cyclotomic rings: one row, wrapped",
           "A row of eight numbers generates a whole eight-by-eight block: each row is the previous one shifted right, "
           "with the number that wraps round to the front changing sign. This is multiplication by x modulo x^8 + 1.", body)


# ---------------------------------------------------------------- the two knobs (static)
def knobs():
    h = 560
    body = [R(20, 82, 335, 400, PANEL, 8), R(365, 82, 335, 400, PANEL, 8),
            T(187, 116, "ML-KEM turns this knob", 19, GREEN, weight=700),
            T(532, 116, "The attack likes this one", 19, AMBER, weight=700)]
    def sq(x, y, s, colour):
        return R(x, y, s - 3, s - 3, colour, 3, 'opacity="0.9"')
    for i, k in enumerate((2, 3, 4)):
        y = 150 + i * 104
        s = 22
        body += ["".join(sq(60 + c * s, y + (r * s) * 0.9, s, GREEN) for r in range(k) for c in range(k))]
        body += [T(220, y + 30, f"{k} × {k} blocks", 17, WHITE, "start", 700), T(220, y + 54, "n = 256 each", 15, SILVER, "start")]
    for i, (nn, s) in enumerate(((256, 18), (512, 26), (1024, 36))):
        y = 150 + i * 104
        body += ["".join(sq(395 + c * s, y + r * s * 0.9 - (s - 18), s, AMBER) for r in range(2) for c in range(2))]
        body += [T(560, y + 30, "2 × 2 blocks", 17, WHITE, "start", 700), T(560, y + 54, f"n = {nn} each", 15, SILVER, "start")]
    body += [T(187, 462, "more blocks, same size", 15, SILVER), T(532, 462, "same few blocks, each bigger", 15, SILVER),
             T(360, 512, "The quasi-polynomial speed-up shows as the blocks grow. ML-KEM never grows them.", 16, WHITE),
             T(360, 538, "Source: CIRG assessment, 30 November 2026", 14, SILVER)]
    static("attack-knobs", "Two different knobs",
           "ML-KEM adds security by using more blocks of 256 numbers. The November quantum attack gains as the blocks "
           "themselves get bigger, with only a few of them.", body, h)


# ---------------------------------------------------------------- galactic: how big is 2^1000? (static, doubling scale)
def galactic():
    h = 660
    ax, yb, yt = 110, 520, 160
    Y = lambda bits: yb - (yb - yt) * bits / 1000
    marks = [(63, "2^63", "the 2017 SHA-1 collision", SILVER),
             (95, "2^95", "roughly all Bitcoin mining in a year", SILVER),
             (118, "2^118", "best known attack on ML-KEM-512 today", GREEN),
             (266, "2^266", "atoms in the observable universe (about)", SILVER),
             (300, "2^300", "top of the quasi-polynomial range at n = 256", AMBER),
             (1000, "2^1000", "November attack on ML-KEM-512: far more", RED)]
    body = [R(20, 82, 680, 470, PANEL, 8), T(360, 112, "Each step up the scale doubles the number. Equal spacing hides vast gaps.", 15, SILVER),
            R(ax - 9, yt, 18, yb - yt, GRID, 9)]
    for b in (0, 250, 500, 750, 1000):
        body += [L(ax - 20, Y(b), ax - 12, Y(b), SILVER, 1), rich(ax - 26, Y(b) + 5, f"2^{b}", 14, SILVER, "end")]
    label_y = [505, 452, 399, 322, 269, 185]
    for (bits, num, text, colour), ly in zip(marks, label_y):
        body += [C(ax, Y(bits), 7, colour),
                 f'<path d="M{ax + 8},{Y(bits):.1f} L{ax + 40},{Y(bits):.1f} L{ax + 70},{ly - 5} L{ax + 84},{ly - 5}" '
                 f'fill="none" stroke="{colour}" stroke-width="1.5" opacity="0.7"/>',
                 rich(ax + 92, ly, num, 18, colour if colour != SILVER else WHITE, "start", 700),
                 rich(ax + 178, ly, text, 14.5, SILVER, "start")]
    body += [rich(360, 590, "Quasi-polynomial at n = 256 can mean anything from about 2^64 to past 2^300,", 16, WHITE),
             rich(360, 614, "depending on hidden constants. Against ML-KEM-512 the review group puts this", 16, WHITE),
             rich(360, 638, "attack far beyond 2^1000 quantum operations. Hence “galactic”.", 16, WHITE)]
    static("galactic-scale", "Galactic: how big is too big?",
           "A doubling scale from 2^0 to 2^1000 marking the 2017 SHA-1 collision (about 2^63), a year of Bitcoin "
           "mining (about 2^95), today's best attack on ML-KEM-512 (about 2^118), atoms in the observable universe "
           "(about 2^266), 2^300, and the November quantum attack on ML-KEM-512, beyond 2^1000.", body, h)


# ---------------------------------------------------------------- revised timeline
def timeline_r2():
    rows = [
        ("c. 50 BCE", "Caesar shifts the alphabet", "Both sides need the same secret.", SILVER),
        ("800s", "Al-Kindi breaks letter-swap ciphers", "Counting how often letters appear.", SILVER),
        ("1930s-40s", "Enigma is broken", "Polish, then British, codebreakers. It changes a war.", SILVER),
        ("1976-77", "Public-key cryptography: Diffie-Hellman, RSA", "Strangers can now agree on secrets.", CYAN),
        ("1985", "Elliptic-curve cryptography", "Same job, much smaller keys.", CYAN),
        ("1994", "Shor's algorithm", "A large quantum computer would break RSA and elliptic curves.", AMBER),
        ("1996-2005", "Lattice cryptography takes shape", "Built on puzzles thought hard even for quantum computers.", GREEN),
        ("2016", "NIST opens its post-quantum competition", "The world starts looking for replacements.", GREEN),
        ("2016", "Quantum attack on ideal lattices", "Real, but too weak to touch the schemes NIST later chose.", AMBER),
        ("2022", "A late-stage candidate falls", "SIKE is broken on an ordinary computer.", AMBER),
        ("Apr 2024", "A quantum attack on all lattices is claimed", "A bug is found within days; the claim is withdrawn.", SILVER),
        ("Aug 2024", "First post-quantum standards", "ML-KEM, ML-DSA and SLH-DSA.", GREEN),
        ("Jul 2026", "AI helps find a flaw in a candidate", "HAWK, a lattice signature scheme, is withdrawn.", AMBER),
        ("20 Nov 2026", "A claimed proof of the Riemann Hypothesis", "Found with AI and machine-checked. About primes; breaks no code.", WHITE),
        ("23 Nov 2026", "AI labs post proofs that VP is not VNP", "Big pure mathematics. Not P vs NP, and not a code break.", WHITE),
        ("30 Nov 2026", "Theoretical quantum attack on structured lattices", "Not practical against ML-KEM or ML-DSA.", RED),
        ("2 Dec 2026", "US agencies warn of new discoveries", "Some cryptography in use is affected. No immediate, widespread threat.", RED),
        ("3 Dec 2026", "Bitcoin developers make post-quantum a priority", "Draft proposals targeted for the end of January 2027.", CYAN),
        ("4 Dec 2026", "A false rumour moves markets", "“P = BQP”: denied by OpenAI; Bitcoin falls up to 20%.", SILVER),
        ("5 Dec 2026", "OpenAI and Anthropic confirm weaknesses", "Not named. NIST's post-quantum standards are not affected.", RED),
        ("Mar 2027", "Chrome stops trusting some certificate chains", "Those with a P-256 certificate-authority key.", SILVER),
        ("2030 / 2035", "NIST retirement dates for RSA and elliptic curves", "Deprecated after 2030, disallowed after 2035 (US standards).", SILVER),
    ]
    W, step, top = 720, 78, 92
    H = top + step * len(rows) + 20
    body = [R(0, 0, W, H, BG, 10), T(30, 44, "Two thousand years of secrets", 25, CYAN, "start", 700),
            T(30, 70, "A simplified timeline of cryptography (updated December 2026)", 16, SILVER, "start"),
            L(168, top + 10, 168, top + step * (len(rows) - 1) + 10, GRID, 4)]
    for i, (date, head, detail, colour) in enumerate(rows):
        y = top + i * step + 10
        future = date in ("Mar 2027", "2030 / 2035")
        body += [C(168, y, 9, BG if future else colour, f'stroke="{colour}" stroke-width="3"'),
                 T(148, y + 6, date, 16, colour, "end", 700),
                 T(192, y + 3, head, 17, WHITE, "start", 700), T(192, y + 27, detail, 14, SILVER, "start")]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="{FONT}" role="img">\n<title>A simplified timeline of cryptography</title>\n'
           + "\n".join(body) + "\n</svg>\n")
    open(os.path.join(OUT, "cryptography-timeline-r2.svg"), "w").write(svg)


if __name__ == "__main__":
    for f in (telephone, quasi_polynomial, integral, module, small_rank, power_of_two, cyclotomic, knobs,
              galactic, timeline_r2):
        f()
