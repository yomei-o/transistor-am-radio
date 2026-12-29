"""アンテナの小さい巻線（Q1につなぐ側）の巻数で、感度と選局がどう変わるか。usage: sim_antenna.py <ngspice_con>  -> sim/antenna.json"""
import json, pathlib, sys
import run_sim as S
from concurrent.futures import ThreadPoolExecutor
import numpy as np
def one(a):
    n, L, fc, bf = a; tag = f'an{n}_{L*1e6:.0f}_{fc/1e3:.0f}_{bf}'
    x = S.net(rc=1, coil=None, ant='AC 1', fc=fc, bf=bf)
    C0 = 1 / ((S.W * fc) ** 2 * 330e-6); C = 1 / ((S.W * fc) ** 2 * L)
    x = x.replace(f'La n3 t {330e-6}', f'La n3 t {L}').replace(f'Cv t g {C0}', f'Cv t g {C}').replace(f'Lb b1 k {330e-6/144}', f'Lb b1 k {L/n**2}').replace(f'Rs n2 n3 {S.W*fc*330e-6/100}', f'Rs n2 n3 {S.W*fc*L/100}')
    assert f'{L/n**2}' in x and f'Cv t g {C}' in x
    f = (S.TMP / f'{tag}.txt').as_posix()
    S.run(tag, x + f'.control\nset wr_singlescale\nac lin 1601 {fc*.8} {fc*1.2}\nlet y=vm(c1,g)\nwrdata {f} y\n.endc\n.end\n')
    d = np.loadtxt(f); F, y = d[:, 0], d[:, 1]; i = y.argmax(); p = y[i]; b = F[y > p / 2 ** .5]
    at = lambda df: float(20 * np.log10(np.interp(F[i] + df, F, y) / p))
    return dict(ratio=n, L=L * 1e6, fc=fc / 1e3, bf=bf, gain=float(p), bw=float((b[-1] - b[0]) / 1e3), d27=max(at(27e3), at(-27e3)))
if __name__ == '__main__':
    J = [(n, 330e-6, f, 200) for n in (16, 12, 9, 6, 4.5, 3.5, 2.5, 2) for f in (594e3, 954e3, 1422e3)] + [(n, 620e-6, 954e3, 200) for n in (16, 12, 3.5)] + [(n, 330e-6, 954e3, b) for n in (12, 3.5) for b in (120, 350)]
    with ThreadPoolExecutor(6) as p: R = list(p.map(one, J))
    json.dump(R, open(pathlib.Path(__file__).parent / 'antenna.json', 'w'), indent=0)
    for r in R: print('1/%-4s L%.0f %4.0fkHz bf%d  gain %6.0f  幅%6.1fkHz  27kHz隣 %5.1fdB' % (r['ratio'], r['L'], r['fc'], r['bf'], r['gain'], r['bw'], r['d27']))
