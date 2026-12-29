"""横30列ブレッドボードの上半分だけを使う配線図。circuit.py の結線と照合してから docs/breadboard.svg を書く。
穴の書き方: "a17" / "+4" は＋レール4列付近。＋レール＝VC（きれいな電源）、−レール＝GND。"""
import json, math, re
from circuit import PARTS, NET
P = {
 'C1': {'1': 'b1', '2': 'b3'}, 'L1': {'1': 'c1', '2': 'c4'}, 'L2': {'1': 'a3', '2': '-3'}, 'C2': {'1': 'a4', '2': '-5'}, 'R1': {'1': 'e4', '2': 'e13'},
 'C3': {'+': 'b16', '-': '-18'}, 'C4': {'1': 'a13', '2': '-13'}, 'R2': {'1': 'a16', '2': '+16'}, 'C5': {'+': '+19', '-': '-20'}, 'C6': {'1': '+23', '2': '-23'},
 'C7': {'1': 'a28', '2': '-28'}, 'R3': {'1': 'd21', '2': 'd28'}, 'R4': {'1': '+25', '2': 'a25'}, 'R5': {'1': 'a21', '2': '-21'}, 'C8': {'+': 'b21', '-': '-19'},
 'R6': {'1': '+22', '2': 'a22'}, 'C9': {'1': 'b22', '2': 'b24'}, 'R7': {'1': 'e22', '2': 'e14'}, 'C10': {'1': 'a14', '2': '-14'},
 'Q1': {'E': 'c24', 'C': 'c25', 'B': 'c26'}, 'Q2': {'E': 'c21', 'C': 'c22', 'B': 'c23'}, 'Q3': {'E': 'c12', 'C': 'c13', 'B': 'c14'},
 'C11': {'+': 'c10', '-': 'c7'}, 'C12': {'1': '-8', '2': 'a8'},
 'J1': {'+': 'e1', '-': 'e3'}, 'J2': {'L': 'a7', 'R': 'b7', 'G': '-6'}, 'EARTH': {'1': 'b8'}, 'VR1': {'1': 'a12', '2': 'a10', '3': '-11'},
 'ANT': {'S1': 'e26', 'GND': 'e27', 'S2': 'e28', 'HOT': 'e30'}, 'VC1': {'1': 'a30', '2': '-29'},
}
W = [('VB', 'd13', 'd16', 'R1の後とR2の前をつなぐ'), ('C1Q', 'e23', 'e25', 'Q1のコレクタ→Q2のベース'), ('GND', 'a24', '-24', 'Q1のエミッタをGNDへ'), ('GND', 'a27', '-27', 'アンテナのGND')]
strip = lambda h: h[0] if h[0] in '+-' else 'U' + h[1:]
def ok(W):
    par = {}
    def f(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for w in W: par[f(strip(w[1]))] = f(strip(w[2]))
    got = {}
    for p, d in P.items():
        for k, h in d.items(): got.setdefault(f(strip(h)), []).append(f'{p}.{k}')
    return sorted(map(sorted, got.values())) == sorted(sorted(v.split()) for v in NET.values())
H = [h for d in P.values() for h in d.values()] + [h for w in W for h in w[1:3]]
assert len(H) == len(set(H)), {h for h in H if H.count(h) > 1}
assert all(re.fullmatch(r'[a-e+-]\d+', h) and 1 <= int(h[1:]) <= 30 for h in H)
assert ok(W), '回路図と不一致'
assert not any(ok(W[:i] + W[i+1:]) for i in range(len(W)))
name = lambda h: {'+': '＋レール ', '-': '−レール '}[h[0]] + h[1:] + '付近' if h[0] in '+-' else h

S = 30; X = lambda c: 66 + S * (c - 1); Y = {'+': 104, '-': 104 + S, **{r: 104 + S * 3.3 + i * S for i, r in enumerate('abcde')}}
xy = lambda h: (X(int(h[1:])), Y[h[0]])
COL = {'VB': '#d62828', 'C1Q': '#0e7490', 'GND': '#222'}
def draw():
    o = []; A = o.append; WW = X(30) + 66; yb = Y['e'] + 100; HH = yb + 44
    A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WW} {HH:.0f}" role="img" aria-label="AMラジオのブレッドボード配線図。30列の上半分だけを使う" font-family="Noto Sans JP,Yu Gothic,sans-serif"><style>.s{{font-size:11px;fill:#6b6552;text-anchor:middle}}.l{{font-size:13px;font-weight:700;fill:#111}}.h{{paint-order:stroke;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round}}.n{{font-size:12px;font-weight:700;fill:#fff;text-anchor:middle}}.p{{font-size:15px;font-weight:700;fill:#b91c1c;text-anchor:middle}}.w{{fill:none;stroke-width:5;stroke-linecap:round}}</style>')
    A(f'<rect x="20" y="78" width="{WW-40}" height="{Y["e"]-78+22+S}" rx="10" fill="#f6f3ea"/><rect x="20" y="{Y["e"]+22}" width="{WW-40}" height="{S}" fill="#dcd6c6"/>')
    A(f'<path d="M36 88H{WW-36}" stroke="#d62828" stroke-width="2"/><path d="M36 {Y["-"]+16}H{WW-36}" stroke="#222" stroke-width="2"/>')
    for r in Y:
        for c in range(1, 31): A(f'<rect x="{X(c)-3.5}" y="{Y[r]-3.5:.1f}" width="7" height="7" rx="1" fill="#55503f"/>')
        A(f'<text x="40" y="{Y[r]+4:.1f}" class="s">{r.replace("-", "−")}</text>')
    for c in range(1, 31): A(f'<text x="{X(c)}" y="{Y["a"]-26:.1f}" class="s">{c}</text>')
    dot = lambda x, y, c: A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{c}"/>')
    lab = lambda x, y, t, a='middle': A(f'<text x="{x:.1f}" y="{y:.1f}" class="l h" text-anchor="{a}">{t}</text>')
    def legs(p, cx=None, cy=None):
        (x1, y1), (x2, y2) = map(xy, P[p].values()); cx = (x1+x2)/2 if cx is None else cx; cy = (y1+y2)/2 if cy is None else cy
        A(f'<path d="M{x1} {y1:.1f}L{cx:.1f} {cy:.1f}L{x2} {y2:.1f}" fill="none" stroke="#8b8b8b" stroke-width="2.5"/>'); dot(x1, y1, '#8b8b8b'); dot(x2, y2, '#8b8b8b')
        return cx, cy, math.degrees(math.atan2(y2-y1, x2-x1))
    D = ['#111', '#7a4a1e', '#d62828', '#f08a00', '#facc15', '#15803d', '#1d4ed8', '#7c3aed']
    def res(p, b, L=46):
        x, y, a = legs(p); g = ''.join(f'<rect x="{-L/2+5+i*8}" y="-7" width="4" height="14" fill="{D[int(c)]}"/>' for i, c in enumerate(b))
        A(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><rect x="{-L/2}" y="-7" width="{L}" height="14" rx="5" fill="#e3c48f" stroke="#8a6a35"/>{g}</g>')
    def cer(p, c='#e08a1e'):
        x, y, a = legs(p); A(f'<ellipse transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})" rx="12" ry="8" fill="{c}"/>'); return x, y
    def elec(p, r, cx, cy, v, pdx, pdy):
        legs(p, cx, cy); A(f'<circle cx="{cx}" cy="{cy:.1f}" r="{r}" fill="#25408f" opacity=".92"/><circle cx="{cx}" cy="{cy:.1f}" r="{r*.74:.1f}" fill="#c9d2e4" opacity=".95"/>'); lab(cx, cy-2, p); lab(cx, cy+12, v)
        x, y = xy(P[p]['+']); A(f'<text x="{x+pdx}" y="{y+pdy:.1f}" class="p">＋</text>')
    def ext(h, c, y): x, y0 = xy(h); A(f'<path d="M{x} {y0:.1f}V{y:.1f}" class="w" stroke="{c}"/>'); dot(x, y0, c)
    def box(x, y, w, t): A(f'<rect x="{x-w/2:.1f}" y="{y:.1f}" width="{w}" height="30" rx="5" fill="#fff"/><text x="{x:.1f}" y="{y+20:.1f}" class="l" text-anchor="middle">{t}</text>')
    G = '#222'
    for h, c in (('-6', G), ('a7', '#c98a00'), ('b7', '#c98a00'), ('b8', '#15803d'), ('a10', '#7c3aed'), ('-11', G), ('a12', '#7c3aed'), ('-29', G), ('a30', '#0369a1')): ext(h, c, 40)
    for h, c in (('e1', '#d62828'), ('e3', G), ('e26', '#0369a1'), ('e27', G), ('e28', '#0369a1'), ('e30', '#0369a1')): ext(h, c, yb)
    box(X(5.55), 12, 128, 'イヤホン GND・左右'); box(X(8.62), 12, 50, 'アース'); box(X(11), 12, 86, '音量 1kΩ'); box(X(29.2), 12, 124, 'ポリバリコン')
    box(X(2)+12, yb, 156, 'ACアダプター ＋・−'); box(X(28), yb, 172, 'アンテナ'); 
    lab(X(26)-6, yb-10, '6回巻き', 'end'); lab(X(28)+6, yb-10, '6回巻き', 'start'); lab(X(27), yb-34, 'GND'); lab(X(30)+4, yb-34, '本体', 'middle')
    for n, a, b, _ in W:
        (x1, y1), (x2, y2) = xy(a), xy(b); A(f'<path d="M{x1} {y1:.1f}L{x2} {y2:.1f}" class="w" stroke="{COL[n]}"/>'); dot(x1, y1, COL[n]); dot(x2, y2, COL[n])
    x, y, _ = legs('L1'); A(f'<circle cx="{x}" cy="{y:.1f}" r="21" fill="#4b4b4b"/>'); A(f'<text x="{x}" y="{y+4:.1f}" class="n">L1</text>')
    x, y, _ = legs('L2', X(2.4), None); A(f'<circle cx="{x}" cy="{y:.1f}" r="21" fill="#4b4b4b"/><text x="{x}" y="{y+4:.1f}" class="n">L2</text>')
    x, y = cer('C1'); lab(X(1)-8, y-10, 'C1 1µ', 'start'); x, y = cer('C2'); lab(X(4)+22, y+10, 'C2 0.1µ', 'start')
    res('R1', '331'); lab(X(8.5), Y['e']+24, 'R1 330Ω')
    x, y = cer('C4'); lab(X(13)+2, 72, 'C4 0.1µ'); x, y = cer('C10', '#c96f1a'); lab(X(14)+16, Y['a']-14, 'C10 2.2n', 'start')
    res('R2', '102', 40); lab(X(16), 72, 'R2 1k')
    elec('C3', 27, X(17.3), Y['a']+22, '470µ', 0, 26); elec('C5', 24, X(19.9), Y['-']-46, '220µ', -14, 12)
    x, y = cer('C6'); lab(X(23)+16, Y['-']-12, 'C6', 'start')
    elec('C8', 21, X(19.7), Y['b']-2, '100µ', -13, 18)
    res('R5', '272', 34); res('R6', '103'); lab(X(22)-4, 72, 'R6 10k'); res('R4', '472'); lab(X(25)+8, 72, 'R4 4.7k')
    lab(X(21)-10, Y['a']-22, 'R5 2.7k', 'end')
    x, y = cer('C9', '#c96f1a'); lab(x, y-11, 'C9 2.2n'); x, y = cer('C7'); lab(X(28), Y['b']-8, 'C7 0.1µ')
    res('R3', '473'); lab(X(27)+4, Y['d']-10, 'R3 47k'); res('R7', '222'); lab(X(18), Y['e']+24, 'R7 2.2k')
    x, y = cer('C12'); lab(X(9)+2, Y['a']+18, 'C12 10n')
    elec('C11', 21, X(8.5), Y['c']+4, '100µ', 12, 16)
    for q in ('Q1', 'Q2', 'Q3'):
        x, y = xy(P[q]['C']); A(f'<path d="M{x-26} {y+9:.1f}A27 26 0 0 1 {x+26} {y+9:.1f}z" fill="#222"/><text x="{x}" y="{y+4:.1f}" class="n">{q}</text>')
        for k, h in P[q].items(): hx, hy = xy(h); A(f'<text x="{hx}" y="{hy+22:.1f}" class="l h" text-anchor="middle" style="font-size:11px">{k}</text>')
    A('</svg>'); return ''.join(o)
if __name__ == '__main__':
    s = draw(); open('docs/breadboard.svg', 'w', encoding='utf8').write(s); print('breadboard ok', len(H), 'holes')
