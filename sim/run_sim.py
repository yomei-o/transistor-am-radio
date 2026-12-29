"""ngspiceで、ACアダプターのノイズがラジオの音にどれだけ入るかを構成ごとに比べる。

  python sim/run_sim.py <ngspice_con.exe>     -> sim/results.json

アダプターのモデル:
  DM = ＋と−の間のノイズ、CM = 2次側全体を大地に対して揺らすノイズ（1nFのYコンデンサ経由）。
  ラジオのGNDは大地に150pF（人体とイヤホンコード）、アンテナの同調回路は0.3pFで結合すると仮定。
  この2つの値は置き方で変わるので、絶対値ではなく構成どうしの比を見る。
"""
import json, pathlib, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
NG = sys.argv[1]; HERE = pathlib.Path(__file__).parent; TMP = pathlib.Path(tempfile.mkdtemp()); W = 2 * np.pi; FC = 954e3

def net(rc=1, coil=None, earth=0, shield=0, bf=200, e='0', ant='0', dm='0', cm='0', fc=FC, rl=16, vdc=12):
    L = 330e-6; C = 1 / ((W * fc) ** 2 * L)
    lines = (f'L1 vp a {coil[0]}\nL2 vm g {coil[0]}\nCw1 vp a {coil[1]}\nCw2 vm g {coil[1]}\nRw1 vp a 100k\nRw2 vm g 100k\nC2 a g 0.1u'
             if coil else 'Rl1 vp a 1m\nRl2 vm g 1m')
    filt = ('C1 vp vm 1u\nR1 a vb 330\nC3 vb x3 470u\nRx3 x3 g 0.2\nC4 vb g 0.1u\nR2 vb vc 1k\nC5 vc x5 220u\nRx5 x5 g 0.2\nC6 vc g 0.1u'
            if rc else 'R1 a vb 1\nR2 vb vc 1')
    return f'''* AM radio
.model QC NPN(IS=2e-14 BF={bf} VAF=100 IKF=0.15 ISE=1e-14 NE=1.6 RB=80 RE=0.3 RC=2 CJC=4p VJC=0.6 MJC=0.35 CJE=12p TF=0.6n TR=30n)
Vcm e1 0 {cm}
Cy e1 vm 1n
Rz vm 0 100meg
Vdc p0 vm DC {vdc}
Vdm p1 p0 {dm}
Rsrc p1 p2 0.5
Lcab p2 vp 1u
{lines}
{filt}
Cb g 0 150p
Rg g 0 1g
{'C12 g ee 10n' + chr(10) + 'Lea ee ea 2u' + chr(10) + 'Rea ea 0 100' if earth else ''}
Vant n1 g {ant}
Bant n2 n1 V={e}
Rs n2 n3 {W * fc * L / 100}
La n3 t {L}
Cv t g {C}
Cs t 0 {'0.03p' if shield else '0.3p'}
Lb b1 k {L / 144}
K1 La Lb 0.9
C7 k g 0.1u
R3 e2 k 47k
R4 vc c1 4.7k
Q1 c1 b1 g QC
Q2 c2 c1 e2 QC
R5 e2 g 2.7k
C8 e2 g 100u
R6 vc c2 10k
C9 c2 g 2.2n
R7 c2 b3 2.2k
C10 b3 g 2.2n
Q3 vb b3 e3 QC
VR1 e3 g 1k
C11 e3 o 100u
RL o g {rl}
'''.replace('VR1 e3', 'RVR1 e3')

def run(tag, txt):
    p = TMP / f'{tag}.cir'; p.write_text(txt)
    r = subprocess.run([NG, '-b', str(p)], capture_output=True, text=True, timeout=110); return r.stdout + r.stderr
def vals(o): return [float(x) for x in re.findall(r'^\S+ = (\S+)', o, re.M)]
def op(tag, **k): return vals(run(tag, net(**k) + '.control\nop\nprint v(vb,g) v(vc,g) v(c1,g) v(e2,g) v(c2,g) v(e3,g) @q1[ic] @q2[ic] @q3[ic]\n.endc\n.end\n'))
def ac(tag, f, node='c1', **k): return vals(run(tag, net(**k) + f'.control\nac lin 1 {f} {f}\nprint vm({node},g)\n.endc\n.end\n'))[0]
def tran(tag, e=100e-6, m=.3, ms=40, win=20, wave=False, **k):
    x = net(e=f'{e}*(1+{m}*sin({W*1e3}*time))*sin({W*FC}*time)', **k)
    f = (TMP / f'{tag}.txt').as_posix()
    run(tag, x + f'.control\nset wr_singlescale\ntran 80n {ms}m {ms-win}m 80n\nlet y=v(o)-v(g)\nlinearize y\nwrdata {f} y\n.endc\n.end\n')
    a = np.loadtxt(f); t, y = a[:, 0], a[:, 1]; n = int(round(win * 1e-3 / (t[1] - t[0]))); t, y = t[-n:], y[-n:]
    A = lambda f: float(2 * abs(np.mean(y * np.exp(-1j * W * f * t))) * 1e3)
    r = {'tone': A(1e3), 'hum': A(100), 'whistle': A(BEAT), 'h2': A(2e3)}
    if wave:
        q = 125; z = y[:len(y) // q * q].reshape(-1, q).mean(1) * 1e3; r['wave'] = [round(float(v), 2) for v in z[:1000]]
    return r

CONF = {'battery': dict(), 'none': dict(rc=0), 'rc': dict(), 'coil': dict(coil=('4.7m', '20p')), 'earth': dict(coil=('4.7m', '20p'), earth=1),
        'small': dict(coil=('100u', '2p')), 'shield': dict(coil=('4.7m', '20p'), shield=1)}
# 957.7kHz: 放送波954kHzから3.7kHzずれたスイッチングの高調波（1kHzの整数倍を避け、歪みと区別する）
BEAT = 3700; NOISE = dict(cm=f'SIN(0 10m {FC+BEAT})', dm=f'SIN(0 10m {FC+BEAT})')
if __name__ == '__main__':
    out = {}; fs = [531e3, 700e3, 954e3, 1242e3, 1602e3]
    with ThreadPoolExecutor(8) as ex:
        O = {f'hfe{b}_{v}V': ex.submit(op, f'o{b}{v}', bf=b, vdc=v, coil=('4.7m', '20p')) for b in (120, 200, 350) for v in (9, 12)}
        S = {(c, f, s): ex.submit(ac, f's{c}{int(f)}{s}', f, fc=f, **{s: 'AC 1'}, **k) for c, k in CONF.items() if c != 'battery' for f in fs for s in ('ant', 'cm', 'dm')}
        H = {c: ex.submit(ac, f'h{c}', 100, node='o', dm='AC 1', **k) for c, k in CONF.items() if c != 'battery'}
        L = {str(e): ex.submit(tran, f'l{i}', e=e * 1e-6, ms=30, win=10, coil=('4.7m', '20p')) for i, e in enumerate((25, 50, 100, 200, 400))}
        T = {}
        for c in ('battery', 'none', 'rc', 'coil', 'earth'):
            T[c] = ex.submit(tran, f't{c}', wave=True, **CONF[c], **({} if c == 'battery' else dict(cm=NOISE['cm'], dm=NOISE['dm'])))
        out['op'] = {k: [float('%.3g' % v) for v in f.result()] for k, f in O.items()}
        out['level'] = {k: f.result() for k, f in L.items()}
        out['fs'] = fs
        for s in ('cm', 'dm'): out[s] = {c: [S[c, f, s].result() / S[c, f, 'ant'].result() * 1e6 for f in fs] for c in CONF if c != 'battery'}
        out['hum_mV_per_V'] = {c: f.result() * 1e3 for c, f in H.items()}
        out['tran'] = {c: f.result() for c, f in T.items()}
    (HERE / 'results.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
    for k in ('op', 'level', 'cm', 'dm', 'hum_mV_per_V'): print(k); [print('  ', a, b if not isinstance(b, list) else [round(x, 5) for x in b]) for a, b in out[k].items()]
    for c, r in out['tran'].items(): print(c, {k: round(v, 3) for k, v in r.items() if k != 'wave'}, 'n', len(r['wave']))
