"""Curvature card for track-digital-twin (dark/light), same look as g1-ablation card.

Numbers come from gawbi/track-digital-twin README (real validation session,
581 curve frames, median turn/forward ratio). They are offline values on real
photos, not closed-loop driving results.
"""
import sys

T = {
    "dark": dict(bg="#0D1117", panel="#11161D", border="#1F2630", text="#E6EDF3", muted="#7D8590",
                 sub="#8B949E", track="#21262D", a="#F0883E", b="#58A6FF", c="#6E7681", ref="#C9D1D9"),
    "light": dict(bg="#FFFFFF", panel="#F6F8FA", border="#D0D7DE", text="#1F2328", muted="#656D76",
                  sub="#59636E", track="#E1E6EB", a="#BC4C00", b="#0969DA", c="#8C959F", ref="#1F2328"),
}
MONO = "ui-monospace,SFMono-Regular,SF Mono,Menlo,Consolas,monospace"
SANS = "ui-sans-serif,-apple-system,BlinkMacSystemFont,Segoe UI,Apple SD Gothic Neo,Malgun Gothic,Noto Sans KR,Helvetica,Arial,sans-serif"

ROWS = [
    ("합성 데이터만", "A · lane-v4b", 0.35, "a", "실차 커브 4곳 모두 이탈"),
    ("반사·가혹 합성", "A5b · lane-v5b", 0.64, "b", "CNN 단독 실차 시험 없음"),
    ("실제 데이터만", "B · 6,393장", 0.78, "c", "실차 반사 구간에서 이탈"),
]
HUMAN = 0.60
X0, XW, VMAX = 360, 560, 1.0   # bar origin, width for VMAX


def build(theme):
    t = T[theme]
    W, H = 1200, 332
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="커브 곡률: 합성만 0.35, 반사 가혹 합성 0.64, 실제만 0.78, 사람 0.60">']
    o.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    o.append(f'<text x="62" y="52" font-family="{MONO}" font-size="12" letter-spacing="2.4" fill="{t["muted"]}">'
             f'ISAAC SIM &#8594; RASPBERRY PI 5 &#183; CAMERA-ONLY CNN</text>')
    o.append(f'<text x="62" y="86" font-family="{SANS}" font-size="25" font-weight="700" fill="{t["text"]}">'
             f'시뮬레이터에서만 배운 차는 커브에서 덜 꺾었다</text>')
    o.append(f'<text x="62" y="114" font-family="{SANS}" font-size="14" fill="{t["sub"]}">'
             f'곡률 = 회전 &#247; 전진 &#183; 실제 검증 세션의 커브 사진 581장, 중앙값 &#183; 사진 기준 오프라인 값</text>')
    o.append(f'<rect x="46" y="136" width="1108" height="178" rx="10" fill="{t["panel"]}" stroke="{t["border"]}"/>')

    y = 182
    for name, tag, v, key, note in ROWS:
        o.append(f'<text x="70" y="{y}" font-family="{SANS}" font-size="16" font-weight="600" fill="{t["text"]}">{name}</text>')
        o.append(f'<text x="70" y="{y + 19}" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">{tag}</text>')
        o.append(f'<rect x="{X0}" y="{y - 6}" width="{XW}" height="9" rx="4.5" fill="{t["track"]}"/>')
        o.append(f'<rect x="{X0}" y="{y - 6}" width="{XW * v / VMAX:.1f}" height="9" rx="4.5" fill="{t[key]}"/>')
        o.append(f'<text x="{X0 + XW * v / VMAX + 10:.1f}" y="{y + 3}" font-family="{MONO}" font-size="13" '
                 f'font-weight="700" fill="{t["text"]}">{v:.2f}</text>')
        o.append(f'<text x="1134" y="{y + 3}" text-anchor="end" font-family="{SANS}" font-size="13.5" '
                 f'fill="{t["muted"]}">{note}</text>')
        y += 46

    hx = X0 + XW * HUMAN / VMAX
    o.append(f'<line x1="{hx:.1f}" y1="156" x2="{hx:.1f}" y2="{y - 30}" stroke="{t["ref"]}" stroke-width="1.2" '
             f'stroke-dasharray="4 4" opacity="0.75"/>')
    o.append(f'<text x="{hx + 6:.1f}" y="163" font-family="{MONO}" font-size="11.5" fill="{t["ref"]}" opacity="0.85">'
             f'사람 운전 0.60</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    for th in T:
        with open(f"{sys.argv[1]}/track-curvature-{th}.svg", "w") as fh:
            fh.write(build(th) + "\n")
