"""Draws the galaxy app icon in every size Windows uses.  python kit/icon.py kit/app/icon.ico"""
import math, random, struct, sys, zlib


def lerp(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def blobs(size):
    """Two spiral arms, a warm core, and one star each for a symptom, a cause and a fix: (x, y, width, strength, color)."""
    small, tilt, got = size <= 32, -0.42, []

    def at(arm, t, dx=0, dy=0):
        a, r = arm * math.pi + 0.15 + t * (3.6 if small else 4.6), 0.10 + 0.72 * t ** .9
        x, y = math.cos(a) * r + dx, (math.sin(a) * r + dy) * 0.76
        return x * math.cos(tilt) - y * math.sin(tilt), x * math.sin(tilt) + y * math.cos(tilt)
    for arm in (0, 1):
        for i in range(70):
            t = i / 69
            col = lerp((205, 150, 255), (105, 105, 255), t / .5) if t < .5 else lerp((105, 105, 255), (60, 165, 255), t * 2 - 1)
            got.append((*at(arm, t), (0.095 if small else 0.058) + 0.030 * t, (0.21 if small else 0.17) * (1 - t) ** .35 + .02, col))
            if not small:
                got.append((*at(arm, t), 0.020, 0.10 * (1 - t) ** .5, (235, 225, 255)))
    got += [(0, 0, 0.34, 0.34, (120, 90, 255)), (0, 0, 0.12 if small else 0.095, 1.0, (255, 214, 170))]
    if not small:
        got.append((0, 0, 0.045, .8, (255, 250, 240)))
        rnd = random.Random(7)
        for _ in range(90 if size > 64 else 24):
            t = rnd.random() ** .8
            got.append((*at(rnd.randrange(2), t, rnd.gauss(0, .09), rnd.gauss(0, .09)), .011 if size > 64 else .018, rnd.uniform(.3, .95), (225, 230, 255)))
    for t, arm, col in ((.80, 0, (255, 70, 104)), (.60, 1, (255, 170, 50)), (.90, 1, (40, 232, 170))):
        x, y = at(arm, t)
        got.append((x, y, 0.115 if small else 0.058, 1.5, col))
        if not small:
            got += [(x, y, 0.14, 0.30, col), (x, y, 0.022, .9, (255, 255, 255))]
    return got


def draw(size):
    px, bs = [], blobs(size)
    for j in range(size):
        for i in range(size):
            u, v = (i + .5) / size * 2 - 1, (j + .5) / size * 2 - 1
            qx, qy = abs(u) - .56, abs(v) - .56
            d = math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - .44  # distance to the rounded edge
            alpha = min(1, max(0, .5 - d * size / 2))
            if not alpha:
                px.append((0, 0, 0, 0))
                continue
            c, rim = list(lerp((25, 22, 62), (8, 9, 24), (v + 1) / 2)), max(0, 1 - abs(d + 1.2 / size) * size / 2.4) * .33
            for k in range(3):
                c[k] += (120, 130, 235)[k] * rim
            for x, y, s, amp, col in bs:
                q = ((u - x) ** 2 + (v - y) ** 2) / (2 * s * s)
                if q < 9:
                    e = 1 - math.exp(-amp * math.exp(-q) * 1.25)
                    for k in range(3):
                        c[k] = max(c[k] if amp < .25 else 0, c[k] + (col[k] - c[k]) * e)
            px.append(tuple(int(min(255, max(0, z))) for z in c) + (int(alpha * 255 + .5),))
    return px


def png(s, px):
    raw = b"".join(b"\0" + bytes(z for p in px[y * s:(y + 1) * s] for z in p) for y in range(s))
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", s, s, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


def bitmap(s, px):  # the older 32-bit format small sizes need: bottom row first, then an empty mask
    body = b"".join(bytes((b, g, r, a)) for y in range(s - 1, -1, -1) for r, g, b, a in px[y * s:(y + 1) * s])
    return struct.pack("<IiiHHIIiiII", 40, s, s * 2, 1, 32, 0, 0, 0, 0, 0, 0) + body + b"\0" * ((s + 31) // 32 * 4 * s)


sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
images = [png(s, draw(s)) if s == 256 else bitmap(s, draw(s)) for s in sizes]
head, at = struct.pack("<HHH", 0, 1, len(sizes)), 6 + 16 * len(sizes)
for s, image in zip(sizes, images):
    head += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(image), at)
    at += len(image)
with open(sys.argv[1], "wb") as f:
    f.write(head + b"".join(images))
