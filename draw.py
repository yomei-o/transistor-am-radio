"""回路図 -> docs/schematic.svg  (pip install schemdraw matplotlib)"""
import schemdraw, schemdraw.elements as e
schemdraw.use('matplotlib')
import matplotlib; matplotlib.rcParams['svg.fonttype'] = 'none'
schemdraw.config(fontsize=11, lw=1.4, font='Yu Gothic')
from circuit import PARTS
V = lambda r: f'{r}\n{PARTS[r][0]}'
with schemdraw.Drawing(show=False) as d:
    W = lambda *p: [d.add(e.Line().at(a).to(b)) for a, b in zip(p, p[1:])]
    dot = lambda *p: [d.add(e.Dot().at(q)) for q in p]
    gnd = lambda p: d.add(e.Ground().at(p))
    R = lambda a, b, r, loc='top': d.add(e.Resistor().at(a).to(b).label(V(r), loc=loc))
    C = lambda a, b, r, loc='bottom', pol=False: d.add(e.Capacitor(polar=pol).at(a).to(b).label(V(r), loc=loc))
    T = lambda p, t, h='left', s=11, c='black': d.add(e.Label().at(p).label(t, halign=h, fontsize=s, color=c))
    # 電源とフィルター
    y = 12; b = 8.6
    d += e.Dot(open=True).at((0, y)); d += e.Dot(open=True).at((0, b)); T((-.2, y), '＋', 'right'); T((-.2, b), '−', 'right'); T((-.3, 10.3), 'ACアダプター\n9〜12V', 'right')
    W((0, y), (1.4, y)); W((0, b), (1.4, b)); C((1.4, y), (1.4, b), 'C1'); dot((1.4, y), (1.4, b))
    W((1.4, y), (2.6, y)); W((1.4, b), (2.6, b))
    d += e.Inductor2(loops=4).at((2.6, y)).to((5, y)).label(V('L1')); d += e.Inductor2(loops=4).at((2.6, b)).to((5, b)).label(V('L2'), loc='bottom')
    W((5, y), (5.8, y)); W((5, b), (17.4, b)); C((5.8, y), (5.8, b), 'C2'); dot((5.8, y), (5.8, b))
    R((5.8, y), (8.6, y), 'R1'); W((8.6, y), (10.6, y)); C((8.6, y), (8.6, b), 'C3', pol=True); C((10.6, y), (10.6, b), 'C4'); dot((8.6, y), (8.6, b), (10.6, y), (10.6, b))
    R((10.6, y), (13.6, y), 'R2'); W((13.6, y), (17.4, y)); C((13.6, y), (13.6, b), 'C5', pol=True); C((15.6, y), (15.6, b), 'C6'); dot((13.6, y), (13.6, b), (15.6, y), (15.6, b))
    gnd((11.8, b)); dot((11.8, b)); T((17.6, y), 'VC（きれいな電源 約8V）'); T((10.6, y + .75), 'VB 約10V', 'center'); T((17.6, b), 'GND')
    T((3.8, 13.6), 'ノイズ止め', 'center', 12, '#b3261e')
    # 受信部
    g = -.6; v = 6.4
    d += e.Inductor2(loops=6).at((1.6, 3.6)).to((1.6, .4)); W((1.6, 3.6), (0, 3.6), (0, 3)); d += e.CapacitorVar().at((0, 3)).to((0, 1)).label('VC1\nポリバリコン\n260pF', loc='top'); W((0, 1), (0, .4), (1.6, .4)); gnd((0, .4)); dot((0, .4))
    d += e.Inductor2(loops=3).at((2.5, 1.2)).to((2.5, 2.8)); d += e.Line().at((2.0, .4)).to((2.0, 3.6)).linestyle('--'); T((1.6, 4.3), 'バーアンテナ（約330µH）', 'center'); T((3.0, 1.85), '6回巻き', 'left', 10)
    W((2.5, 2.8), (2.5, 3.2), (5, 3.2)); q1 = e.BjtNpn(circle=True).right().anchor('base').at((5, 3.2)); d += q1
    W((2.5, 1.2), (2.5, .9), (3.7, .9)); C((3.7, .9), (3.7, g), 'C7'); gnd((3.7, g)); dot((3.7, .9))
    cx = q1.collector[0]; cy = q1.collector[1]; T((cx + .45, 3.0), 'Q1\n2SC1815'); W(q1.emitter, (cx, 2.3)); gnd((cx, 2.3))
    W((cx, cy), (cx, 4.4)); R((cx, v), (cx, 4.4), 'R4', 'bottom'); dot((cx, 4.4))
    W((cx, 4.4), (8.6, 4.4)); q2 = e.BjtNpn(circle=True).right().anchor('base').at((8.6, 4.4)); d += q2
    x2 = q2.collector[0]; c2 = q2.collector[1]; T((x2 + .45, 4.1), 'Q2\n2SC1815'); W((x2, c2), (x2, 5.3)); R((x2, 7.2), (x2, 5.3), 'R6', 'bottom'); W((cx, v), (cx, 7.2), (14.0 - 4.6, 7.2)); dot((x2, 7.2)); T((cx, 7.5), 'VC', 'center')
    W(q2.emitter, (x2, .9)); W((3.7, .9), (5.0, .9)); R((5.0, .9), (7.6, .9), 'R3'); W((7.6, .9), (x2 + 1.6, .9)); dot((x2, .9)); R((x2, .9), (x2, g), 'R5'); gnd((x2, g)); C((x2 + 1.6, .9), (x2 + 1.6, g), 'C8', pol=True); gnd((x2 + 1.6, g))
    W((x2, 5.3), (x2 + 1.8, 5.3)); dot((x2, 5.3), (x2 + 1.8, 5.3)); C((x2 + 1.8, 5.3), (x2 + 1.8, 3.4), 'C9'); gnd((x2 + 1.8, 3.4))
    xb = x2 + 4.6; R((x2 + 1.8, 5.3), (xb, 5.3), 'R7'); dot((xb, 5.3)); C((xb, 5.3), (xb, 3.4), 'C10'); gnd((xb, 3.4)); W((xb, 5.3), (xb + 1.6, 5.3))
    q3 = e.BjtNpn(circle=True).right().anchor('base').at((xb + 1.6, 5.3)); d += q3; x3 = q3.collector[0]; T((x3 + .45, 5.2), 'Q3\n2SC1815'); W(q3.collector, (x3, 7.2)); T((x3, 7.5), 'VB', 'center')
    pot = e.Potentiometer().at((x3, 3.9)).to((x3, 1.2)).label(V('VR1'), loc='bottom'); W(q3.emitter, (x3, 3.9)); d += pot; W(pot.end, (x3, .6)); gnd((x3, .6))
    t = pot.tap; W(t, (x3 + 1.4, t[1])) if t[0] > x3 else None
    C((max(t[0], x3 + 1.4), t[1]), (x3 + 3.6, t[1]), 'C11', 'top', True); d += e.Dot(open=True).at((x3 + 3.6, t[1])); T((x3 + 3.8, t[1]), 'イヤホン\n（左右をまとめる）')
    d += e.Dot(open=True).at((x3 + 3.6, .2)); gnd((x3 + 3.6, .2)); T((x3 + 3.8, .2), 'イヤホンのGND')
    d += e.Dot(open=True).at((22.4, 10.4)); C((22.4, 10.4), (22.4, 8.6), 'C12'); gnd((22.4, 8.6)); T((22.4, 10.8), 'アース端子（任意）', 'center')
    d.save('docs/schematic.svg'); d.save('../sch.png', dpi=75)
