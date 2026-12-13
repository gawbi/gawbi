"""Generate robotics-style profile banners (dark/light) for gawbi/gawbi.

Planar 3-link arm (shoulder, elbow, wrist + tool) inserting a plug into a
socket on a bobbing deck. Earlier poses are drawn as ghosts, the tool-tip path
as a dashed trajectory with waypoint dots, plus sim/real joint telemetry.
"""
import math
import sys

W, H = 1200, 260

THEMES = {
    "dark": dict(bg="#0D1117", text="#E6EDF3", muted="#7D8590", sub="#8B949E",
                 grid="#1F2630", link="#6E7681", accent="#58A6FF", warm="#F0883E",
                 sim="#6E7681", floor="#30363D"),
    "light": dict(bg="#FFFFFF", text="#1F2328", muted="#656D76", sub="#59636E",
                  grid="#E1E6EB", link="#8C959F", accent="#0969DA", warm="#BC4C00",
                  sim="#8C959F", floor="#D0D7DE"),
}

MONO = "ui-monospace,SFMono-Regular,SF Mono,Menlo,Consolas,monospace"
SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"

SHOULDER = (820.0, 178.0)
L1, L2, L3 = 118.0, 104.0, 40.0


def ik(tip, tool_deg):
    """Elbow-up IK in SVG coords (y down). tool_deg: tool direction, 0 = +x, positive = down."""
    a = math.radians(tool_deg)
    wx, wy = tip[0] - L3 * math.cos(a), tip[1] - L3 * math.sin(a)
    sx, sy = SHOULDER
    dx, dy = wx - sx, -(wy - sy)            # to math coords (y up)
    d2 = dx * dx + dy * dy
    c2 = max(-1.0, min(1.0, (d2 - L1 * L1 - L2 * L2) / (2 * L1 * L2)))
    q2 = -math.acos(c2)                     # elbow up
    q1 = math.atan2(dy, dx) - math.atan2(L2 * math.sin(q2), L1 + L2 * math.cos(q2))
    ex, ey = sx + L1 * math.cos(q1), sy - L1 * math.sin(q1)
    return [(sx, sy), (ex, ey), (wx, wy), tip], (q1, q2)


def f(v):
    return f"{v:.1f}"


def arm(points, t, opacity, ghost=False):
    s, e, w, tip = points
    pts = " ".join(f"{f(x)},{f(y)}" for x, y in (s, e, w))
    out = [f'<g opacity="{opacity}">']
    # outlined links: thick outline stroke, then background stroke on top
    out.append(f'<polyline points="{pts}" fill="none" stroke="{t["link"]}" stroke-width="22" '
               f'stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="{t["bg"]}" stroke-width="18.5" '
               f'stroke-linecap="round" stroke-linejoin="round"/>')
    # tool + plug
    ang = math.atan2(tip[1] - w[1], tip[0] - w[0])
    nx, ny = -math.sin(ang), math.cos(ang)
    out.append(f'<line x1="{f(w[0])}" y1="{f(w[1])}" x2="{f(tip[0] - 6 * math.cos(ang))}" '
               f'y2="{f(tip[1] - 6 * math.sin(ang))}" stroke="{t["link"]}" stroke-width="9" stroke-linecap="round"/>')
    for k in (-1, 1):  # gripper fingers
        gx, gy = w[0] + 22 * math.cos(ang) + k * 9 * nx, w[1] + 22 * math.sin(ang) + k * 9 * ny
        out.append(f'<line x1="{f(gx)}" y1="{f(gy)}" x2="{f(gx + 14 * math.cos(ang))}" '
                   f'y2="{f(gy + 14 * math.sin(ang))}" stroke="{t["link"]}" stroke-width="3" stroke-linecap="round"/>')
    out.append(f'<line x1="{f(tip[0] - 6 * math.cos(ang))}" y1="{f(tip[1] - 6 * math.sin(ang))}" '
               f'x2="{f(tip[0])}" y2="{f(tip[1])}" stroke="{t["warm"]}" stroke-width="4" stroke-linecap="round"/>')
    # joints
    for (x, y) in (s, e, w):
        out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="9" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="2"/>')
        if not ghost:
            out.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.6" fill="{t["accent"]}"/>')
    out.append("</g>")
    return "\n".join(out)


def deck_y(x, phase=0.0):
    return 214 + 5 * math.sin((x - 1000) / 34 + phase)


def build(theme):
    t = THEMES[theme]
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
             f'role="img" aria-label="Gwangbin Kim - robot learning, sim to real">')
    o.append("<defs>")
    o.append(f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
             f'<circle cx="12" cy="12" r="1" fill="{t["grid"]}"/></pattern>')
    o.append('<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
             '<stop offset="0.45" stop-color="#fff" stop-opacity="0.35"/><stop offset="0.75" stop-color="#fff" stop-opacity="1"/>'
             '<stop offset="1" stop-color="#fff" stop-opacity="0.6"/></linearGradient>')
    o.append(f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>')
    o.append("</defs>")
    o.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>')

    # --- left: text -------------------------------------------------------
    o.append(f'<text x="56" y="52" font-family="{MONO}" font-size="12.5" letter-spacing="3.6" '
             f'fill="{t["muted"]}">SIM &#8594; REAL</text>')
    o.append(f'<text x="54" y="102" font-family="{SANS}" font-size="44" font-weight="700" '
             f'letter-spacing="-0.8" fill="{t["text"]}">Gwangbin Kim</text>')
    o.append(f'<text x="56" y="134" font-family="{MONO}" font-size="13" letter-spacing="0.4" '
             f'fill="{t["sub"]}">robot learning &#183; imitation &#183; sim-to-real</text>')

    # --- left-bottom: joint telemetry (sim dashed vs real solid) -----------
    def q(x, real):
        base = 196 + 9 * math.sin(x / 47) + 5 * math.sin(x / 19 + 1.3)
        if real:
            gap = 7 * math.exp(-((x - 455) / 38) ** 2)  # where sim and real drift apart
            base += gap + 0.9 * math.sin(x / 3.1)
        return base
    xs = range(56, 641, 3)
    sim_d = "M" + " L".join(f"{x},{f(q(x, False))}" for x in xs)
    real_d = "M" + " L".join(f"{x},{f(q(x, True))}" for x in xs)
    o.append(f'<path d="{sim_d}" fill="none" stroke="{t["sim"]}" stroke-width="1.3" stroke-dasharray="5 5"/>')
    o.append(f'<path d="{real_d}" fill="none" stroke="{t["accent"]}" stroke-width="1.6"/>')
    o.append(f'<line x1="455" y1="172" x2="455" y2="222" stroke="{t["warm"]}" stroke-width="1" stroke-dasharray="2 3"/>')
    o.append(f'<text x="463" y="176" font-family="{MONO}" font-size="10.5" letter-spacing="1.6" fill="{t["warm"]}">GAP</text>')
    o.append(f'<text x="56" y="240" font-family="{MONO}" font-size="10.5" letter-spacing="1.6" fill="{t["muted"]}">'
             f'q(t)   <tspan fill="{t["sim"]}">- - sim</tspan>   <tspan fill="{t["accent"]}">&#8212; real</tspan></text>')

    # --- right: floor, pedestal -------------------------------------------
    o.append(f'<line x1="700" y1="226" x2="990" y2="226" stroke="{t["floor"]}" stroke-width="1.5"/>')
    for x in range(706, 990, 12):
        o.append(f'<line x1="{x}" y1="226" x2="{x - 7}" y2="234" stroke="{t["floor"]}" stroke-width="1"/>')
    sx, sy = SHOULDER
    o.append(f'<path d="M{sx - 30},226 L{sx - 18},{sy + 12} L{sx + 18},{sy + 12} L{sx + 30},226 Z" '
             f'fill="{t["bg"]}" stroke="{t["link"]}" stroke-width="1.6"/>')

    # --- deck (sea) with socket ------------------------------------------
    deck = "M1000," + f(deck_y(1000)) + " " + " ".join(f"L{x},{f(deck_y(x))}" for x in range(1004, 1201, 4))
    o.append(f'<path d="{deck}" fill="none" stroke="{t["link"]}" stroke-width="1.6"/>')
    for k, op in ((1, 0.5), (2, 0.25)):
        wave = "M1000," + f(deck_y(1000, k) + 10 * k) + " " + " ".join(
            f"L{x},{f(deck_y(x, k) + 10 * k)}" for x in range(1004, 1201, 4))
        o.append(f'<path d="{wave}" fill="none" stroke="{t["accent"]}" stroke-width="1" opacity="{op}"/>')

    tip = (1062.0, 150.0)
    # ghost socket: where the socket will be 0.3 s later
    gx, gy = 1066, 128
    o.append(f'<rect x="{gx}" y="{gy}" width="30" height="34" rx="3" fill="none" stroke="{t["accent"]}" '
             f'stroke-width="1.2" stroke-dasharray="3 3" opacity="0.7"/>')
    o.append(f'<text x="{gx + 38}" y="{gy + 6}" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" '
             f'fill="{t["accent"]}">t+0.3s</text>')
    # socket on a post
    o.append(f'<line x1="1081" y1="167" x2="1081" y2="{f(deck_y(1081))}" stroke="{t["link"]}" stroke-width="3"/>')
    o.append(f'<rect x="1066" y="133" width="30" height="34" rx="3" fill="{t["bg"]}" stroke="{t["text"]}" stroke-width="1.6"/>')
    o.append(f'<rect x="1066" y="146" width="9" height="8" rx="1" fill="{t["warm"]}"/>')

    # --- trajectory + arm poses -------------------------------------------
    keys = [((948.0, 66.0), 58.0), ((1004.0, 104.0), 26.0), (tip, 0.0)]
    # dense tool-tip path (quadratic-ish blend through keys)
    path_pts = []
    for i in range(len(keys) - 1):
        (a, _), (b, _) = keys[i], keys[i + 1]
        for s in range(10):
            u = s / 10
            path_pts.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 10 * math.sin(math.pi * u) * (i < 1)))
    path_pts.append(tip)
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in path_pts)
    o.append(f'<path d="{d}" fill="none" stroke="{t["accent"]}" stroke-width="1.3" stroke-dasharray="4 5" opacity="0.8"/>')
    for i, (x, y) in enumerate(path_pts[:-4:3]):
        o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="2" fill="{t["accent"]}" opacity="{0.35 + 0.05 * i:.2f}"/>')
    o.append(f'<text x="972" y="64" font-family="{MONO}" font-size="10.5" letter-spacing="1.2" '
             f'fill="{t["muted"]}">demo &#8594; policy</text>')

    for (k_tip, k_ang), op in zip(keys[:-1], (0.16, 0.32)):
        pts, _ = ik(k_tip, k_ang)
        o.append(arm(pts, t, op, ghost=True))
    pts, (q1, q2) = ik(tip, 0.0)
    o.append(arm(pts, t, 1))

    # joint angle arc at shoulder
    r = 26
    a0 = 0.0
    a1 = q1
    x0, y0 = sx + r * math.cos(a0), sy - r * math.sin(a0)
    x1, y1 = sx + r * math.cos(a1), sy - r * math.sin(a1)
    o.append(f'<path d="M{f(x0)},{f(y0)} A{r},{r} 0 0 0 {f(x1)},{f(y1)}" fill="none" stroke="{t["muted"]}" stroke-width="1"/>')
    o.append(f'<text x="{f(sx + 32)}" y="{f(sy - 6)}" font-family="{MONO}" font-size="10.5" fill="{t["muted"]}">q1</text>')

    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    out_dir = sys.argv[1]
    for theme in THEMES:
        with open(f"{out_dir}/banner-{theme}.svg", "w") as fh:
            fh.write(build(theme) + "\n")
