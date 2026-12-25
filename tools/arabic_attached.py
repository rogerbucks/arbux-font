"""Arabic: signs that grow out of the letter itself (rings, bars, and the marks on the alefs of old manuscripts)."""
from skeleton import S, Dot, ring
from arabic_shapes import arm
from arabic_signs import thin, bar, e, sw, dot_r, s_hamza, put, ink


def attach(k, name, g, shape, r, l):
    b, x = k.b, k.P.xh; xb, yb = g.at["below"]; rr = 11 * e(k) + 0.22 * k.more
    if shape == "alef":
        return on_alef(k, name)
    if name == "ring below":
        if shape == "gaf":
            return kaf_ring(k, g, rr)
        return thin(k, [ring(xb, yb - rr - (k.w - sw(k) / 2) * 0.5, rr, rr)])
    if name == "ring" and shape == "reh":                  # the tail curls into a loop
        q = 11 * e(k) + 0.3 * k.more; return thin(k, [ring(q * 0.6, k.D + q, q, q)], 1.15)
    if name == "ring":
        return kaf_ring(k, g, rr)
    if name == "bar" and shape == "waw":                   # the tail turns back into a loop
        q = 12 * e(k) + 0.3 * k.more; return thin(k, [ring(q * 0.7, k.D + q * 0.85, q * 1.15, q * 0.85)], 1.15)
    if name == "bar" and shape == "gaf":                   # a small hook on the upper arm
        return put(k, thin(k, [S(12 * e(k), 20 * e(k)).C(4 * e(k), 24 * e(k), -10 * e(k), 22 * e(k), -8 * e(k), 12 * e(k)).L(0, 0)]), g.at["above"][0] - 6 * e(k), k.A * 0.98)
    if name in ("bar", "2 bars"):
        X, Y = (g.at["above"][0], b + k.A * 0.52) if shape == "lam" else (k.u * 0.62 + k.more * 0.2, b - x * 0.04); d = sw(k) + x * 0.09; n = 2 if name == "2 bars" else 1
        out = []
        for i in range(n):
            y = Y + (i - (n - 1) / 2) * d; out.append(S(X - k.u * 0.26 - k.more * 0.2, y - 5 * e(k)).L(X + k.u * 0.26 + k.more * 0.2, y + 5 * e(k)))
        return thin(k, out)
    if name == "stroke down":                              # the second stroke stands under the arm
        return []
    if name == "small hook":
        return put(k, thin(k, [S(14 * e(k), 22 * e(k)).C(4 * e(k), 27 * e(k), -12 * e(k), 24 * e(k), -9 * e(k), 13 * e(k)).L(2 * e(k), 0)]), g.at["arm"][0] - 4 * e(k), g.at["arm"][1] + k.W * 1.9 + k.air)
    raise KeyError(name)


def kaf_ring(k, g, rr):
    """A ring hanging from the under side of the arm, near its end."""
    x, y = g.at["arm"]; d = rr * 0.72
    return thin(k, [ring(x + d + k.u * 0.10, y - d + k.u * 0.05, rr, rr)])


def on_alef(k, name):
    A, b = k.A, k.b; m = b + (A - b) * 0.55; a = k.u * 0.30 + k.more * 0.3; h = 4 * e(k); r = dot_r(k) * 0.94; ro = 10 * e(k) + 0.2 * k.more; out = []
    for part in name.split(" and "):
        if part == "fatha":
            out += [S(-a * 0.75, A - h).L(a * 0.75, A + h)]
        elif part == "top right fatha":
            out += [S(0, A).L(a * 1.15, A + h)]
        elif part == "kasra":
            out += [S(-a * 0.75, b - h).L(a * 0.75, b + h)]
        elif part == "bottom right kasra":
            out += [S(0, b).L(a * 1.15, b + h)]
        elif part in ("right middle stroke", "left middle stroke"):
            f = 1 if part[0] == "r" else -1; out += [S(0, m).L(f * a * 1.15, m + f * h)]
        elif part == "round dot above":
            out += [Dot(0, A + k.w * 0.4, r)]
        elif part == "round dot below":
            out += [Dot(0, b - k.w * 0.4, r)]
        elif part in ("right round dot", "left round dot"):
            out += [Dot((1 if part[0] == "r" else -1) * (k.w + r * 0.6), m, r)]
        elif part == "dot above":
            out += [Dot(0, A + k.w + k.P.xh * 0.10 + dot_r(k), dot_r(k))]
        elif part == "left ring":
            out += thin(k, [ring(-ro - k.w * 0.7, m, ro, ro)])
        elif part in ("right hamza", "left hamza"):
            q = s_hamza(k); f = 1 if part[0] == "r" else -1; c = ink(k, q); out += put(k, q, f * (c[2] - c[0]) * 0.52, m - (c[3] - c[1]) / 2)
        else:
            raise KeyError(part)
    return out
