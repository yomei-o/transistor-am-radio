"""docs/index.html を作る。先に sim/run_sim.py、draw.py、breadboard.py、pcb/build.sh を実行しておく。"""
import json, re, shutil
from circuit import PARTS
import breadboard as BB
R = json.load(open('sim/results.json', encoding='utf8'))
def svg(p, label):
    s = open(p, encoding='utf8').read(); s = s[s.index('<svg'):]; s = re.sub(r'<metadata>.*?</metadata>', '', s, flags=re.S)
    if 'role=' not in s[:400]: s = re.sub(r'<svg([^>]*?) width="[^"]*"', r'<svg\1', s, 1); s = re.sub(r'<svg([^>]*?) height="[^"]*"', rf'<svg\1 role="img" aria-label="{label}"', s, 1)
    return s
for n in ('wiring', 'asm', 'preview'): shutil.copy(f'pcb/radio/radio_{n}.png', f'docs/pcb_{n}.png')
T = R['tran']; pct = lambda c: T[c]['whistle'] / T[c]['tone'] * 100
bars = ''.join(f'<div class="bar"><span>{t}</span><i><b style="width:{min(100, pct(c)):.1f}%"></b></i><em>{pct(c):.{0 if pct(c) > 10 else 1}f}%</em></div>' for c, t in (('rc', '抵抗とコンデンサだけ'), ('coil', '＋4.7mHコイル2個'), ('earth', '＋アース線'), ('battery', '電池（ノイズなし）')))
def wave(c, col):
    w = T[c]['wave'][:500]; m = sum(w) / len(w); return f'<svg viewBox="0 0 600 130" role="img" aria-label="イヤホンの波形"><path d="M0 65H600" stroke="var(--line)"/><path d="M' + 'L'.join(f'{i*1.2:.1f} {65-(v-m)*1.25:.1f}' for i, v in enumerate(w)) + f'" fill="none" stroke="{col}" stroke-width="1.6"/></svg>'
waves = ''.join(f'<figure>{wave(c, "var(--acc)")}<figcaption>{t}</figcaption></figure>' for c, t in (('battery', '電池：きれいな1kHzの音'), ('rc', '抵抗とコンデンサだけ：別の音が混ざって波が乱れる'), ('coil', 'この回路（コイルあり）：ほぼ元の形に戻る')))
buy = {}
for k, (v, t, u) in PARTS.items(): buy.setdefault((t, v), []).append(k)
buy = ''.join(f'<tr><td>{t}</td><td><b>{v}</b></td><td>{len(l)}</td><td>{"、".join(l)}</td></tr>' for (t, v), l in buy.items())
order = ['R1','R2','R3','R4','R5','R6','R7','C1','C2','C4','C6','C7','C9','C10','C12','Q1','Q2','Q3','L1','L2','C3','C5','C8','C11']
pl = ''.join(f'<tr><td><b>{r}</b></td><td>{PARTS[r][0]}</td><td>' + '、'.join((f'{k}：' if k not in '12' else '') + BB.name(h) for k, h in BB.P[r].items()) + '</td></tr>' for r in order)
wr = ''.join(f'<tr><td>{BB.name(a)}</td><td>{BB.name(b)}</td><td>{m}</td></tr>' for _, a, b, m in BB.W)
O = [v for k, v in R['op'].items() if k.endswith('_12V')]; rng = lambda i: f'{min(o[i] for o in O):.1f}〜{max(o[i] for o in O):.1f}V'
volt = ''.join(f'<tr><td>{n}</td><td>{h}</td><td>{rng(i)}</td></tr>' for n, h, i in (('VB（フィルター1段目の後）', 'd13の列', 0), ('VC（2段目の後）', '＋レール', 1), ('Q1のコレクタ', 'c25の列', 2), ('Q2のエミッタ', 'c21の列', 3), ('Q2のコレクタ', 'c22の列', 4), ('Q3のエミッタ', 'c12の列', 5)))
st = ''.join(f'<tr><td>{f}kHz</td><td>約{25330/(f/1e3)**2/330:.0f}pF</td></tr>' for f in (594, 693, 810, 954, 1134, 1242, 1422))
css = '''
:root{color-scheme:light dark;--bg:light-dark(#fff,#1d1512);--ink:light-dark(#241a16,#f3ebe6);--line:light-dark(#dccfc7,#4c3b33);--acc:light-dark(#a8361d,#ff8a66)}:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 "Noto Sans JP","Yu Gothic",sans-serif;overflow-x:clip}
header{background:#7a2e1d;color:#fff}header,main{padding:clamp(24px,3vw,44px) max(16px,calc((100vw - 1180px)/2))}h1{font-size:clamp(28px,4vw,42px);line-height:1.15;margin:0 0 10px}h2{font-size:25px;line-height:1.3;margin:52px 0 10px}main>h2:first-child{margin-top:0}h3{font-size:18px;margin:24px 0 6px}p{margin:0 0 14px;max-width:44em}li{margin-bottom:7px;max-width:46em}ul,ol{padding-left:1.4em}
a{color:inherit}.scroll{overflow-x:auto}.paper{background:#fff;padding:14px}.board{background:#7a2e1d;padding:14px}.scroll svg{display:block;width:100%;min-width:900px;height:auto}img{max-width:100%;height:auto;display:block;background:#fff}
table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:6px 10px 6px 0;border-bottom:1px solid var(--line);vertical-align:top}.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:0 48px}.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}figure{margin:0}figcaption{font-size:14px}figure svg{width:100%;height:auto;border:1px solid var(--line)}
.bar{display:grid;grid-template-columns:12em 1fr 3.5em;gap:12px;align-items:center;margin:8px 0}.bar i{height:22px;background:var(--line)}.bar b{display:block;height:100%;background:var(--acc)}.bar em{font-style:normal;font-weight:700}@media(max-width:600px){table{font-size:14px}.bar{grid-template-columns:8.5em 1fr 3em;font-size:14px}}'''
html = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>3石AMラジオ</title>
<meta name="claude:search" content="スイッチング式ACアダプターで動かす2SC1815三個のAMラジオ。回路図、ノイズ対策のシミュレーション、30列ブレッドボードの配線図、80×50mm基板、部品表と確認手順を載せる。">
<meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet"><style>{css}</style></head><body>
<header><h1>ACアダプターで動く3石AMラジオ</h1><p>2SC1815を3個使い、普通のイヤホンで聞くラジオです。ノイズの多いスイッチング式ACアダプターで動かすため、電源の入口にコイルを2個入れています。設計とシミュレーションの段階で、実機ではまだ確かめていません。</p><p><a href="zunda.html">ラジオとアンプの原理を、ずんだもんの解説で読む</a></p><div class="scroll paper">{svg('docs/schematic.svg', '3石AMラジオの回路図')}</div></header>
<main>
<h2>電源のノイズは、コイルで止める</h2>
<p>スイッチング式のACアダプターは、AM放送と同じ周波数のノイズを2通りの道で出します。＋と−の間のノイズは、ラジオの電流が数mAと少ないので、抵抗とコンデンサで消せます。残るのが<b>＋と−が一緒に揺れるノイズ</b>です。ラジオ全体を揺らしてアンテナに入るので、抵抗とコンデンサでは減りません。L1とL2はこれを止める部品です。</p>
<h3>放送のすぐ隣にノイズが出たときの混信音（音声を100%とした大きさ）</h3>{bars}
<div class="three" style="margin-top:22px">{waves}</div>
<p style="margin-top:14px">954kHzの放送（アンテナの誘起電圧0.1mV）に、3.7kHzずれた10mVのノイズを＋−間とラジオ全体の両方に加えた計算です。ラジオと大地の間を150pF、アンテナへの飛び込みを0.3pFと仮定しています。置き方で変わるので、構成どうしの比として見てください。L1・L2からアンテナへの磁気の飛び込みは含みません。</p>
<ul><li><b>L1・L2を100µHなどの小さな値で代用しない。</b>共振して、かえってノイズが増えました。</li><li>アース端子は任意です。金属の窓枠や水道の金属管など、大地につながる所があれば試します。コンセントの穴やガス管には絶対につながないでください。</li><li>アンテナは、ACアダプターやPC、LED照明から1m以上離します。向きを変えるだけでもノイズは減ります。</li></ul>
<h2>しくみ</h2>
<ol><li><b>選局</b>：バーアンテナとVC1が、聞きたい局の周波数だけを大きくする。</li><li><b>高周波増幅（Q1）</b>：弱い電波を約250倍にする。</li><li><b>検波（Q2）</b>：わずかな電流で動かし、電波の強弱を音に変える。ゲルマニウムダイオードは要らない。</li><li><b>出力（Q3）</b>：イヤホンを鳴らす。音量はVR1で変える。</li></ol>
<p>弱い電波ほど急に音が小さくなる方式です。計算では、電波が半分になると音は約1/4になります。近くに強い局がある地域向けで、周波数の近い局どうしは混ざることがあります。</p>
<h2>ブレッドボード（30列の上半分だけ）</h2>
<p>＋レールはきれいな電源（VC）、−レールはGNDです。<b>ACアダプターをレールに直接つながないでください。</b>＋はe1、−はe3です。</p>
<div class="scroll board">{open('docs/breadboard.svg', encoding='utf8').read()}</div>
<div class="two"><section><h3>部品を挿す穴</h3><table><tr><th>記号</th><th>値</th><th>穴</th></tr>{pl}</table></section>
<section><h3>ジャンパー線（4本）</h3><table><tr><th>から</th><th>まで</th><th>役目</th></tr>{wr}</table>
<h3>外につなぐ線</h3><table><tr><td>ACアダプター</td><td>＋ e1、− e3</td></tr><tr><td>アンテナ本体のコイル</td><td>e30 と e27</td></tr><tr><td>6回巻きのコイル</td><td>e26 と e28（向きはどちらでもよい）</td></tr><tr><td>ポリバリコン</td><td>a30 と −レール 29付近</td></tr><tr><td>音量 VR1</td><td>中央 a10、右端 a12、左端 −レール 11付近</td></tr><tr><td>イヤホン</td><td>左 a7、右 b7、GND −レール 6付近</td></tr><tr><td>アース線（任意）</td><td>b8</td></tr></table>
<p style="margin-top:14px">トランジスタは平らな面を手前にして、左からE・C・Bです。VR1の左右は、つまみを手前に見て端子を下にした向きです。レールの穴が列と揃わないボードでは、近い穴で構いません。</p></section></div>
<h2>アンテナとポリバリコン</h2>
<div class="two"><section><p><b>アンテナ</b>は330µH前後（260pF用）のバーアンテナを使います。本体のコイルのすぐ隣に、細い被覆線を<b>6回</b>巻き足してください。本体の巻数の約1/12が目安で、100回近いものなら8回にします。最初から付いている20〜40回の巻線は、多すぎるので使いません。SL-50GTのようなストレートラジオ用なら、付属の2次巻線をそのまま試せます。</p><p><b><a href="antenna.html">買えるアンテナの一覧と選び方はこちら</a></b><br><b><a href="antenna_mini.html">基板に載る小型アンテナの自作はこちら</a></b><br><b><a href="antenna_diy.html">段ボール箱で自作する方法はこちら</a></b></p><p><b>ポリバリコン</b>は260pF前後のAM用です。端子が3本ある2連のものは、中央のGNDと、容量の大きい側を使います。</p></section>
<section><h3>ポリバリコンなしで1局だけ聞く場合</h3><table><tr><th>放送局の周波数</th><th>VC1の代わりのコンデンサ</th></tr>{st}</table><p style="margin-top:10px">330µHでの計算値です。配線の分が10〜20pFあるので、少し小さめにし、トリマーコンデンサで合わせます。</p></section></div>
<h2>動かす順番</h2>
<ol><li>アンテナ以外を組み、<b>e26とe28を線で仮につないで</b>から電源を入れ、下の電圧を確かめる（−レール基準、12Vのとき）。Q1はアンテナの6回巻きを通して動作電圧をもらうので、開いたままだと正しい値になりません。</li><li><b>まず9V電池で受信する。</b>イヤホンは最初、耳から離しておく。</li><li>放送が聞こえたら、ACアダプターに替える。増えた雑音がアダプターのノイズ。</li><li>アンテナをL1・L2に近づけて、雑音の変化を聞く。変わらなければ、アンテナを基板に載せられる。</li></ol>
<table><tr><th>場所</th><th>穴</th><th>計算値</th></tr>{volt}</table>
<p style="margin-top:14px">アダプターは9〜12Vの、＋と−の出力がはっきりしたものを使います。電流は約6mAです。</p>
<h2>基板（80×50mm）</h2>
<p>ポリバリコンは右側の枠に両面テープで固定し、横のVC・G端子へ短い線でつなぎます。アンテナは上の枠に、5〜10mm浮かせて結束バンドで留めます。端子から線を延ばせば、基板の外にも出せます。アンテナの下は両面とも銅箔をなくしました。</p>
<div class="scroll"><img src="pcb_wiring.png" alt="基板の配線図"></div>
<p style="margin-top:14px">枠に合うのは長さ50mm、幅8mm程度までのアンテナです。ポリバリコンの枠は約20mm角を想定した広さなので、注文前に手持ちの部品を実寸で当ててください。DCジャックはセンタープラスです。ブレッドボードで受信できることを確かめてから注文するのが安全です。</p>
<p>製造データは<a href="https://github.com/yomei-o/transistor-am-radio/tree/main/pcb/radio">リポジトリの pcb/radio</a>にあります。</p>
<div class="scroll"><img src="pcb_preview.png" alt="基板の表と裏の銅箔"></div>
<h2>部品表</h2>
<table><tr><th>種類</th><th>値</th><th>数</th><th>記号</th></tr>{buy}<tr><td>バーアンテナ</td><td><b>約330µH</b></td><td>1</td><td>6回巻きを足す</td></tr><tr><td>ポリバリコン</td><td><b>260pF前後</b></td><td>1</td><td>VC1</td></tr><tr><td>ジャック</td><td><b>DC（センタープラス）</b></td><td>1</td><td>J1</td></tr><tr><td>3.5mmジャック</td><td><b>PJ-307（5ピン）</b></td><td>1</td><td>J2</td></tr></table>
</main></body></html>'''
open('docs/index.html', 'w', encoding='utf8', newline='\n').write(html); print('docs/index.html', len(html))
