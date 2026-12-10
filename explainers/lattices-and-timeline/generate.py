#!/usr/bin/env python3
"""Draw the lattice animations and the cryptography timeline as self-contained SVG files.

    python3 generate.py            # writes the SVG files next to this script

No JavaScript and no dependencies. Each animation runs on one shared loop (CSS keyframes
with no delays), so any frame can be frozen by setting a negative animation-delay. The same
trick gives a still frame to readers who ask their system to reduce motion.
"""
import math, os, random
from xml.sax.saxutils import escape

OUT = os.path.dirname(os.path.abspath(__file__))
BG, PANEL, GRID = "#0B1218", "#0d1a26", "#1c3350"
CYAN, SILVER, WHITE = "#00E5FF", "#9EADBD", "#E8EEF5"
GREEN, RED, AMBER, DIM = "#4CAF7E", "#FF6B6B", "#FFB84D", "#5b6b7d"
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

def T(x, y, s, size=18, fill=WHITE, anchor="middle", weight=400, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{escape(s)}</text>')

def C(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" {extra}/>'

def L(x1, y1, x2, y2, stroke, w=2, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}" {extra}/>'

def R(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" rx="{rx}" {extra}/>'

def arrow(x1, y1, x2, y2, colour, w=4):
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2, y2)] + [(x2 - 14 * math.cos(a + d), y2 - 14 * math.sin(a + d)) for d in (0.45, -0.45)]
    return (L(x1, y1, x2 - 9 * math.cos(a), y2 - 9 * math.sin(a), colour, w) +
            f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{colour}"/>')

class Anim:
    """One looping animation. Times are in seconds on a shared loop."""
    def __init__(self, seconds, still):
        self.s, self.still, self.css, self.n = seconds, still, [], 0

    def pc(self, t):
        return f"{max(0.0, min(100.0, 100 * t / self.s)):.2f}%"

    def _name(self):
        self.n += 1
        return f"k{self.n}"

    def show(self, body, a, b, fade=0.4):
        """body is visible from second a to second b."""
        n = self._name()
        frames = []
        if a > 0:
            frames += [f"0%,{self.pc(a)}{{opacity:0}}", f"{self.pc(a + fade)}{{opacity:1}}"]
        else:
            frames += ["0%{opacity:1}"]
        if b < self.s:
            frames += [f"{self.pc(b - fade)}{{opacity:1}}", f"{self.pc(b)},100%{{opacity:0}}"]
        else:
            frames += ["100%{opacity:1}"]
        self.css.append(f"@keyframes {n}{{{''.join(frames)}}} .{n}{{animation:{n} {self.s}s linear infinite}}")
        return f'<g class="{n}">{body}</g>'

    def move(self, body, steps, origin=None):
        """steps = [(second, css transform), ...]; eased between consecutive steps."""
        n = self._name()
        frames = "".join(f"{self.pc(t)}{{transform:{tr}}}" for t, tr in steps)
        org = f"transform-origin:{origin[0]}px {origin[1]}px;" if origin else ""
        self.css.append(f"@keyframes {n}{{{frames}}} .{n}{{{org}animation:{n} {self.s}s ease-in-out infinite}}")
        return f'<g class="{n}">{body}</g>'

    def caption(self, lines, a, b, y=588):
        body = "".join(T(360, y + 30 * i, s, 21, WHITE) for i, s in enumerate(lines))
        return self.show(body, a, b, 0.3)

    def save(self, name, title, desc, body, h=660):
        still = (f"@media (prefers-reduced-motion: reduce){{*{{animation-delay:-{self.still}s!important;"
                 "animation-play-state:paused!important}}")
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="720" height="{h}" viewBox="0 0 720 {h}" '
               f'font-family="{FONT}" role="img" aria-labelledby="t d">\n<title id="t">{escape(title)}</title>\n'
               f'<desc id="d">{escape(desc)}</desc>\n<style>\n' + "\n".join(self.css) + "\n" + still + "\n</style>\n"
               + R(0, 0, 720, h, BG, 10) + "\n" + T(30, 44, title, 25, CYAN, "start", 700) + "\n"
               + "\n".join(body) + "\n</svg>\n")
        open(os.path.join(OUT, name + ".svg"), "w").write(svg)

# ---------------------------------------------------------------- 1. lattice, good and bad arrows
def lattice_basics():
    A = Anim(24, 21)
    ox, oy = 250, 430
    g1, g2 = (80, 0), (20, -70)                       # short, helpful arrows
    b1 = (3 * g1[0] + 2 * g2[0], 3 * g1[1] + 2 * g2[1])   # (3,2) and (4,3): determinant 1,
    b2 = (4 * g1[0] + 3 * g2[0], 4 * g1[1] + 3 * g2[1])   # so they generate exactly the same points
    pt = lambda i, j: (ox + i * g1[0] + j * g2[0], oy + i * g1[1] + j * g2[1])
    body = ['<defs><clipPath id="v"><rect x="20" y="70" width="680" height="480"/></clipPath></defs>',
            R(20, 70, 680, 480, PANEL, 8)]
    dots = [C(*pt(i, j), 5, SILVER) for i in range(-8, 12) for j in range(-3, 8)
            if 30 < pt(i, j)[0] < 690 and 80 < pt(i, j)[1] < 540]
    body += dots
    good = (arrow(ox, oy, ox + g1[0], oy + g1[1], GREEN) + arrow(ox, oy, ox + g2[0], oy + g2[1], GREEN)
            + C(ox, oy, 7, WHITE))
    bad = (arrow(ox, oy, ox + b1[0], oy + b1[1], AMBER) + arrow(ox, oy, ox + b2[0], oy + b2[1], AMBER)
           + C(ox, oy, 7, WHITE))
    body += [A.show(good, 0, 6), A.show(bad, 6, 12), A.show(good, 12, 17.5), A.show(bad, 17.5, 24)]
    # target point, nudged off a lattice point
    near = pt(1, 3)
    tx, ty = near[0] + 22, near[1] + 17
    body.append(A.show(C(tx, ty, 9, RED) + C(tx, ty, 16, "none", f'stroke="{RED}" stroke-width="2"'), 12, 24))
    # rounding with each pair of arrows (what you get by taking whole steps "towards" the target)
    def rounded(u, v):
        dx, dy = tx - ox, ty - oy
        det = u[0] * v[1] - v[0] * u[1]
        a = round((dx * v[1] - v[0] * dy) / det)
        b = round((u[0] * dy - dx * u[1]) / det)
        return a, b, (ox + a * u[0] + b * v[0], oy + a * u[1] + b * v[1])
    for (u, v, colour, t0, t1) in ((g1, g2, GREEN, 14, 17.5), (b1, b2, AMBER, 19.5, 24)):
        a, b, end = rounded(u, v)
        path, x, y = [], ox, oy
        for n, vec in ((a, u), (b, v)):
            for _ in range(abs(n)):
                nx, ny = x + math.copysign(1, n) * vec[0], y + math.copysign(1, n) * vec[1]
                path.append(arrow(x, y, nx, ny, colour, 3))
                x, y = nx, ny
        mark = C(*end, 13, "none", f'stroke="{colour}" stroke-width="5"')
        body.append(f'<g clip-path="url(#v)">{A.show("".join(path) + mark, t0, t1)}</g>')
        print("rounding", colour, a, b, [round(c) for c in end], "target", round(tx), round(ty), "nearest", near)
    body += [A.caption(["A lattice: every point you can reach by taking", "whole steps along two arrows."], 0, 6),
             A.caption(["Swap in long, skewed arrows: they reach", "exactly the same points."], 6, 12),
             A.caption(["Puzzle: which point is closest to the red one?", "With short arrows, just step and round."], 12, 17.5),
             A.caption(["With only the skewed arrows, the same method", "lands far away. That gap is the secret."], 17.5, 24)]
    A.save("lattice-1-closest-point", "The puzzle underneath",
           "Two different pairs of arrows generate the same grid of points. Finding the grid point closest "
           "to a target is easy with the short pair and misleading with the long skewed pair.", body)

# ---------------------------------------------------------------- 2. ML-KEM: noise on a number dial
def mlkem():
    A = Anim(26, 20)
    cx, cy, r = 360, 318, 190
    on = lambda deg, rr=r: (cx + rr * math.sin(math.radians(deg)), cy - rr * math.cos(math.radians(deg)))
    def arc(d0, d1, colour):
        (x0, y0), (x1, y1) = on(d0), on(d1)
        return (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" '
                f'stroke="{colour}" stroke-width="22" opacity="0.35"/>')
    body = [C(cx, cy, r, "none", f'stroke="{GRID}" stroke-width="22"'), arc(-90, 90, GREEN), arc(90, 270, AMBER),
            L(*on(0, r - 20), *on(0, r + 20), WHITE, 3), L(*on(180, r - 20), *on(180, r + 20), WHITE, 3),
            T(cx, cy - r - 26, "0", 20, WHITE), T(cx, cy + r + 40, "1665  (halfway)", 20, WHITE),
            T(cx + r + 60, cy + 6, "numbers", 16, SILVER), T(cx + r + 60, cy + 26, "wrap at 3329", 16, SILVER),
            T(cx, cy - 92, "reads as 0", 18, GREEN, weight=700), T(cx, cy + 106, "reads as 1", 18, AMBER, weight=700)]
    # one bead, rotating around the dial: bit 1 first, then bit 0
    bead = C(cx, cy - r, 17, CYAN, f'stroke="{WHITE}" stroke-width="3"')
    deg = lambda d: f"rotate({d}deg)"
    steps = [(0, deg(180)), (4, deg(180)), (6, deg(1027)), (9.5, deg(1027)), (11.5, deg(1621)), (13, deg(1621)),
             (13.01, deg(1440)), (16, deg(1440)), (18, deg(2000)), (20.5, deg(2000)), (22.5, deg(2866)), (26, deg(2866))]
    body.append(A.move(bead, steps, origin=(cx, cy)))
    label = lambda s, c: T(cx, cy + 8, s, 28, c, weight=700)
    body += [A.show(label("sending a 1", AMBER), 0, 4), A.show(label("masked", SILVER), 4.5, 9.5),
             A.show(label("unmasked: 1", AMBER), 11.5, 13), A.show(label("sending a 0", GREEN), 13, 16),
             A.show(label("masked", SILVER), 16.5, 20.5), A.show(label("unmasked: 0", GREEN), 22.5, 26)]
    body += [A.caption(["The sender places one bit on the dial:", "0 at the top, 1 halfway round."], 0, 4),
             A.caption(["They bury it under a large mask built from your public", "key, plus a little noise. It could now be anything."], 4, 9.5),
             A.caption(["Your private key strips the mask. A little noise is left,", "but the bead is clearly nearer 1."], 9.5, 13),
             A.caption(["Same again for a 0."], 13, 16),
             A.caption(["Without the private key, the masked position", "tells an eavesdropper nothing useful."], 16, 20.5),
             A.caption(["ML-KEM does this 256 times at once, and both sides", "turn those bits into a shared secret key."], 20.5, 26)]
    A.save("lattice-2-ml-kem", "ML-KEM: a message hidden in noise",
           "A bit is placed at the top or bottom of a circular number line, masked using the public key so it "
           "lands anywhere, then unmasked with the private key to land near where it started.", body)

# ---------------------------------------------------------------- 3. ML-DSA: rejection sampling
def mldsa():
    A = Anim(26, 15)
    cx, cy, h, n = 360, 308, 170, 62          # half-width of the mask square, size of the secret nudge
    inner = h - 75                            # accepted square sits inside every possible shifted square
    rnd = random.Random(7)
    box = lambda x, y, half, colour, extra="": R(x - half, y - half, 2 * half, 2 * half, "none", 4,
                                                f'stroke="{colour}" stroke-width="3" {extra}')
    body = [R(20, 70, 680, 480, PANEL, 8)]
    base = [(rnd.uniform(-h, h), rnd.uniform(-h, h)) for _ in range(90)]
    plain = box(cx, cy, h, SILVER) + "".join(C(cx + x, cy + y, 5, SILVER) for x, y in base)
    body.append(A.show(plain, 0, 5))
    def secret(dx, dy, t0, t1, t2):
        pts = [(x + dx, y + dy) for x, y in base]
        shifted = (box(cx + dx, cy + dy, h, RED, 'stroke-dasharray="9 7"') +
                   "".join(C(cx + x, cy + y, 5, RED) for x, y in pts) + arrow(cx, cy, cx + dx, cy + dy, WHITE, 6))
        kept = box(cx, cy, inner, GREEN)
        for x, y in pts:
            if max(abs(x), abs(y)) <= inner:
                kept += C(cx + x, cy + y, 6, GREEN)
            else:
                kept += C(cx + x, cy + y, 4, DIM)
        return [A.show(shifted, t0, t1), A.show(kept, t1, t2)]
    body += secret(n, -n * 0.7, 5, 11, 18)
    body += secret(-n, n * 0.7, 18, 22, 26)
    body += [A.caption(["To sign, start with a random mask:", "a point anywhere in this square."], 0, 5),
             A.caption(["Add a nudge that depends on your secret key.", "Publish all of these and the lean gives it away."], 5, 11),
             A.caption(["So only publish points inside the green box.", "Anything outside is thrown away; try again."], 11, 18),
             A.caption(["A different secret leans the other way..."], 18, 22),
             A.caption(["...but what gets published looks the same.", "Signatures do not leak the key."], 22, 26)]
    A.save("lattice-3-ml-dsa", "ML-DSA: sign without leaking the key",
           "Random points are shifted by a secret amount. Only points inside a fixed central box are published, "
           "so published signatures look the same whatever the secret is. Simplified illustration.", body)

# ---------------------------------------------------------------- 4. the structure
def structure():
    A = Anim(22, 12)
    cx, cy = 360, 308
    a = (96, -32)                         # one arrow
    xa = (-32, -96)                       # the same arrow times x, where x*x = -1: a quarter turn
    pts = [(cx + i * a[0] + j * xa[0], cy + i * a[1] + j * xa[1]) for i in range(-6, 7) for j in range(-6, 7)]
    body = ['<defs><clipPath id="w"><circle cx="360" cy="308" r="236"/></clipPath></defs>', C(cx, cy, 238, PANEL)]
    one = arrow(cx, cy, cx + a[0], cy + a[1], CYAN, 6) + C(cx, cy, 8, WHITE)
    body.append(A.show(one, 0, 22))
    turned = arrow(cx, cy, cx + a[0], cy + a[1], AMBER, 6)
    body.append(A.show(A.move(turned, [(0, "rotate(0deg)"), (4.5, "rotate(0deg)"), (7, "rotate(-90deg)"),
                                       (22, "rotate(-90deg)")], origin=(cx, cy)), 4, 22))
    grid = "".join(C(x, y, 6, SILVER) for x, y in pts)
    body.append(f'<g clip-path="url(#w)">{A.show(grid, 9, 22, 1.0)}</g>')
    spin = "".join(C(x, y, 10, "none", f'stroke="{GREEN}" stroke-width="3"') for x, y in pts)
    spin = A.move(spin, [(0, "rotate(0deg)"), (13.5, "rotate(0deg)"), (16.5, "rotate(-90deg)"), (22, "rotate(-90deg)")],
                  origin=(cx, cy))
    body.append(f'<g clip-path="url(#w)">{A.show(spin, 12.5, 22)}</g>')
    body += [A.caption(["ML-KEM and ML-DSA do not store every arrow.", "They store a few, then generate the rest."], 0, 4),
             A.caption(["The rule here is a quarter turn: one arrow", "gives you a second one for free."], 4, 9),
             A.caption(["Together they build the whole grid.", "(Real blocks: 256 coordinates, not 2.)"], 9, 12.5),
             A.caption(["Turn the grid and it lands exactly on itself.", "That symmetry keeps keys small and fast."], 12.5, 17),
             A.caption(["It is also extra structure to attack. The November", "algorithms are written for this family of lattices."], 17, 22)]
    A.save("lattice-4-structure", "The shortcut that keeps keys small",
           "One arrow rotated a quarter turn gives a second arrow; together they generate a grid which maps onto "
           "itself when rotated.", body)

# ---------------------------------------------------------------- timeline (static)
def timeline():
    rows = [  # (date, headline, detail, colour)
        ("c. 50 BCE", "Caesar shifts the alphabet", "Both sides need the same secret.", SILVER),
        ("800s", "Al-Kindi breaks letter-swap ciphers", "Counting how often letters appear.", SILVER),
        ("1930s-40s", "Enigma is broken", "Polish, then British, codebreakers. It changes a war.", SILVER),
        ("1976-77", "Public-key cryptography: Diffie-Hellman, RSA", "Strangers can now agree on secrets.", CYAN),
        ("1985", "Elliptic-curve cryptography", "Same job, much smaller keys.", CYAN),
        ("1994", "Shor's algorithm", "A large quantum computer would break RSA and elliptic curves.", AMBER),
        ("1996-2005", "Lattice cryptography takes shape", "Built on puzzles thought hard even for quantum computers.", GREEN),
        ("2016", "NIST opens its post-quantum competition", "The world starts looking for replacements.", GREEN),
        ("2022", "A late-stage candidate falls", "SIKE is broken on an ordinary computer.", AMBER),
        ("Aug 2024", "First post-quantum standards", "ML-KEM, ML-DSA and SLH-DSA.", GREEN),
        ("Jul 2026", "AI helps find a flaw in a candidate", "HAWK, a lattice signature scheme, is withdrawn.", AMBER),
        ("20 Nov 2026", "A claimed proof of the Riemann Hypothesis", "Found with AI and machine-checked. About primes; breaks no code.", WHITE),
        ("23 Nov 2026", "AI labs post proofs that VP is not VNP", "Big pure mathematics. Not P vs NP, and not a code break.", WHITE),
        ("30 Nov 2026", "Theoretical quantum attack on structured lattices", "Not practical against ML-KEM or ML-DSA.", RED),
        ("2 Dec 2026", "US agencies warn of new discoveries", "Some cryptography in use is affected. No immediate, widespread threat.", RED),
        ("5 Dec 2026", "OpenAI and Anthropic confirm weaknesses", "Not named. NIST's post-quantum standards are not affected.", RED),
        ("Mar 2027", "Chrome stops trusting some certificate chains", "Those with a P-256 certificate-authority key.", SILVER),
        ("2030 / 2035", "NIST retirement dates for RSA and elliptic curves", "Deprecated after 2030, disallowed after 2035 (US standards).", SILVER),
    ]
    W, step, top = 720, 78, 92
    H = top + step * len(rows) + 20
    body = [R(0, 0, W, H, BG, 10), T(30, 44, "Two thousand years of secrets", 25, CYAN, "start", 700),
            T(30, 70, "A simplified timeline of cryptography", 16, SILVER, "start"),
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
    open(os.path.join(OUT, "cryptography-timeline.svg"), "w").write(svg)

# ---------------------------------------------------------------- global scan, July against December (static)
def global_share():
    rows = [("All domains measured", "", 61.6, 73.6),
            ("Same domains, both runs", "74,819 domains", 61.9, 74.4),
            ("Measured directly", "mostly excludes Cloudflare-fronted", 35.4, 55.7),
            ("Measured directly, same domains", "43,024 domains", 36.1, 56.1)]
    W, H, x0, unit = 720, 520, 40, 7.2
    body = [R(0, 0, W, H, BG, 10), T(30, 42, "Hybrid post-quantum key exchange", 25, CYAN, "start", 700),
            T(30, 70, "Share of TLS 1.3 endpoints, July and December 2026", 17, SILVER, "start")]
    for i, (name, note, jul, dec) in enumerate(rows):
        y = 100 + i * 98
        body.append(T(x0, y + 8, name, 18, WHITE, "start", 700))
        if note:
            body.append(T(W - 30, y + 8, note, 15, SILVER, "end"))
        for k, (label, value, colour) in enumerate((("Jul", jul, DIM), ("Dec", dec, CYAN))):
            yy = y + 18 + k * 30
            body += [R(x0, yy, value * unit, 26, colour, 3),
                     T(x0 + value * unit + 10, yy + 19, f"{label}  {value}%", 17, WHITE if k else SILVER, "start", 700)]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="{FONT}" role="img">\n<title>Hybrid post-quantum key exchange, July and December 2026</title>\n'
           + "\n".join(body) + T(30, 502, "116,589-domain list, scanned from Cloudflare's network with a local fill for the rest.", 14, SILVER, "start")
           + "\n</svg>\n")
    open(os.path.join(OUT, "global-hybrid-share.svg"), "w").write(svg)

# ---------------------------------------------------------------- five gates for harvest now, decrypt later (static)
def five_gates():
    gates = [("1. Can they get at it?", "Needs a tap or a court order."),
             ("2. Can they afford to keep it?", "The volumes force them to choose."),
             ("3. Will it actually decrypt?", "Modern sessions: one quantum job each."),
             ("4. Is it still worth anything?", "Most of the crop rots."),
             ("5. Would anyone bother?", "Only where the value lasts.")]
    W, H = 720, 560
    body = [R(0, 0, W, H, BG, 10), T(30, 42, "Five gates every harvested byte must pass", 25, CYAN, "start", 700),
            R(30, 66, 660, 40, GRID, 6), T(360, 92, "Encrypted traffic", 18, WHITE, weight=700)]
    for i, (q, note) in enumerate(gates):
        w, y = 620 - i * 52, 120 + i * 74
        body += [R(360 - w / 2, y, w, 62, PANEL, 6, f'stroke="{AMBER if i < 4 else GREEN}" stroke-width="2"'),
                 T(360, y + 26, q, 19, WHITE, weight=700), T(360, y + 49, note, 15, SILVER)]
    body += [T(360, 512, "What is left: small piles that still matter decades later", 17, GREEN, weight=700),
             T(360, 540, "From Kaysec, Quantum Springtime (August 2026)", 14, SILVER)]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="{FONT}" role="img">\n<title>Five gates for harvest now, decrypt later</title>\n'
           + "\n".join(body) + "\n</svg>\n")
    open(os.path.join(OUT, "hndl-five-gates.svg"), "w").write(svg)

if __name__ == "__main__":
    for f in (lattice_basics, mlkem, mldsa, structure, timeline, global_share, five_gates):
        f()
