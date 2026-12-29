"""docs/antenna_mini.html：基板に載る小型アンテナの自作。巻数は、近い形の既製品（aitendo）の実測値から割り出す。"""
import math
from antenna_diy import css, ind, f, BAR
import antenna_diy as D
A = 'https://www.aitendo.com/product/'
# 近い形の棒の実測値: (棒, 巻数, 端に置いた値, 中央に置いた値[µH])
REF = {'flat': [('3×8×50mm', 100, 350, 420, 15386), ('4×7×80mm', 100, 330, 510, 15526), ('4×10×38mm', 120, 496, 720, 18724)], 'round': [('φ8×50mm', 103, 486, 671, 13751), ('φ8×50mm', 105, 460, 650, 20079)]}
def span(k): return min(a / n ** 2 for _, n, a, b, _ in REF[k]), max(b / n ** 2 for _, n, a, b, _ in REF[k])
for k in REF: lo, hi = span(k); print(k, 'AL %.0f-%.0f nH' % (lo * 1e3, hi * 1e3), '330uHに', round(math.sqrt(330 / hi)), '-', round(math.sqrt(330 / lo)), '回')
START = {'flat': 95, 'round': 85}
for k, n in START.items(): print(k, n, '回で', [round(x * n * n) for x in span(k)], 'uH')
D.P = .1
frame = {}
for w, h in ((8, 5), (10, 7), (15, 10)):
    n = next((n for n in range(3, 200) if ind(w, h, n) >= 300), None)
    if n is None: print(w, h, "届かない"); continue
    frame[w, h] = (n, ind(w, h, n), n * w * h * 1e-4 / BAR); print(w, h, n, [round(x, 2) for x in frame[w, h][1:]])
N, L, G = frame[10, 7]
M, S = 'var(--acc)', 'var(--sub)'
coil = lambda x0, n, st, c: ''.join(f'<path d="M{x0 + i * st} 128c-10 20 -10 76 0 96" fill="none" stroke="{c}" stroke-width="5"/>' for i in range(n))
fig = ('<svg viewBox="0 0 800 330" role="img" aria-label="フェライト棒に紙の筒をかぶせ、主巻線を95回、となりに小さい巻線を8回巻いた図">'
 '<rect x="90" y="140" width="620" height="72" rx="6" fill="var(--rod)"/><rect x="190" y="130" width="420" height="92" rx="4" fill="var(--card)" stroke="var(--ink)"/>'
 + coil(225, 5, 9, S) + coil(290, 32, 9, M) +
 '<path d="M225 128V70H150M261 224V286H150" fill="none" stroke="var(--sub)" stroke-width="3"/><path d="M290 224V286H330M569 128V70H620" fill="none" stroke="var(--acc)" stroke-width="3"/>'
 '<text x="140" y="76" text-anchor="end"><tspan font-weight="700">S1</tspan></text><text x="140" y="292" text-anchor="end"><tspan font-weight="700">S2</tspan></text><text x="340" y="292"><tspan font-weight="700">G</tspan>（小さい巻線に近い端）</text><text x="630" y="76"><tspan font-weight="700">HOT</tspan></text>'
 '<text x="243" y="112" text-anchor="middle" style="fill:var(--sub)">8回</text><text x="430" y="112" text-anchor="middle" style="fill:var(--acc)">主巻線 95回</text><text x="660" y="250" text-anchor="middle">フェライト棒</text><text x="600" y="292">紙の筒（すべらせて調整）</text></svg>')
ref = ''.join(f'<tr><td><a href="{A}{i}">{s}</a></td><td>{n}回</td><td>{a}〜{b}µH</td><td>{math.sqrt(330 / b) * n:.0f}〜{math.sqrt(330 / a) * n:.0f}回</td></tr>' for k in REF for s, n, a, b, i in REF[k])
html = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>基板に載る小型アンテナを作る</title>
<meta name="description" content="フェライト棒とエナメル線で、80×50mmのAMラジオ基板に載るバーアンテナを自作する方法。巻数、線の太さ、調整、つなぎ方。">
<meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet"><style>{css}
:root{{--sub:light-dark(#1f5fbf,#86b4ff);--card:light-dark(#f4e6d4,#5a4636);--rod:light-dark(#5c5652,#948a83)}}.fig svg{{display:block;width:100%;min-width:620px;max-width:860px;height:auto}}.fig text{{fill:currentColor;font-size:17px}}.t{{min-width:640px}}</style></head><body>
<header><h1>基板に載る小型アンテナを作る</h1><p>110円のフェライト棒に、エナメル線を<b>95回と8回</b>巻きます。<a href="index.html">3石AMラジオ</a>の基板の枠（50×8mm）に収まる大きさです。</p></header><main>
<h2>用意するもの</h2>
<ul><li><b>フェライト棒</b>：aitendoの<a href="{A}20220">FBS4X8X50HQ</a>（4×8×50mm、110円）。丸い棒なら<a href="{A}13314">FB8</a>のφ8×50mm（220円から）も使えます。</li>
<li><b>エナメル線 0.2〜0.3mm</b>：約3.5m。<a href="https://akizukidenshi.com/catalog/g/g109583/">秋月の0.29mm 20m</a>（230円）なら、何回も作り直せます。0.4mm以上は、巻いた幅が長くなって調整しにくくなります。</li>
<li><b>コピー用紙、テープ、紙やすり</b></li><li><b>260pFのポリバリコン</b></li></ul>
<p>値段は2026年12月29日のものです。既製品も<a href="antenna.html">324円から</a>あるので、安くするためというより、巻数を自分で合わせられるのが利点です。</p>
<h2>作り方</h2><div class="scroll fig">{fig}</div>
<ol><li>棒に紙を2周巻いてテープで留め、<b>棒の上ですべる筒</b>を作る。長さは4cmくらい。</li><li>線の先を10cm残し、筒の上に<b>95回</b>、重ねずに詰めて巻く。0.29mmの線なら、幅は約3cmになる。10回ごとに印を付けると数えやすい。</li><li>テープで留め、反対の端も10cm残して切る。これが<b>主巻線</b>。</li><li>すぐ隣に、別の線を<b>8回</b>巻く。これが<b>小さい巻線</b>。</li><li>線の先の被膜を紙やすりで全周はがし、はんだを付ける。</li><li>テスターで、それぞれの巻線の両端がつながっていて、2つの巻線どうしはつながっていないことを確かめる。</li></ol>
<p>丸いφ8×50mmの棒なら、主巻線を<b>85回</b>、小さい巻線を<b>7回</b>にします。フェライトは陶器のように割れやすいので、落とさないようにします。</p>
<h2>つなぐ</h2>
<div class="scroll"><table class="t"><tr><th>線</th><th>基板</th><th>ブレッドボード</th></tr><tr><td>主巻線（小さい巻線から遠い端）</td><td>HOT</td><td>e30</td></tr><tr><td>主巻線（小さい巻線に近い端）</td><td>G</td><td>e27</td></tr><tr><td>小さい巻線の両端（向きは自由）</td><td>S1、S2</td><td>e26、e28</td></tr></table></div>
<h2>合わせる</h2>
<p>95回は少し多めの回数です。巻き足すよりほどくほうが楽なので、多めから始めます。</p>
<ol><li>コイルを棒の中央に置き、知っている局を探す。</li><li><b>高い局が入らないとき</b>：コイルを棒の端へ動かす。それでも足りなければ、主巻線を5回ずつほどく。</li><li><b>低い局が入らないとき</b>：コイルを中央へ戻す。</li><li>決まったらコイルをテープで留め、棒を基板の枠に5〜10mm浮かせて結束バンドで固定する。</li></ol>
<p>棒の横腹が放送局を向くと、よく聞こえます。棒の先が向くと弱くなります。</p>
<h2>巻数の決め方</h2><p>同じような大きさの既製品の実測値から、330µHになる回数を計算しました。値の幅は、コイルを棒の中央に置いたときと端に置いたときの差です。</p>
<div class="scroll"><table class="t"><tr><th>既製品の棒</th><th>巻数</th><th>実測値（商品ページ）</th><th>330µHになる回数</th></tr>{ref}</table></div>
<h2>フェライト棒もないとき</h2>
<p>厚紙で<b>10×7cm</b>の枠を作り、エナメル線を1mm間隔で<b>{N}回</b>、その隣に<b>{round(N / 12)}回</b>巻いても作れます。枠の奥行きは5〜6cm要ります。計算では、棒のアンテナの約{G:.0f}倍の信号を拾えます。基板には載らないので、横に立てて置きます。基板のGNDの銅箔に重ねると効きが悪くなるので、数cm離してください。</p>
<p>電波が弱い所では、もっと大きい<a href="antenna_diy.html">段ボール箱のアンテナ</a>が向いています。</p>
<p>このページの巻数は計算による見込みで、実物ではまだ試していません。</p>
</main></body></html>'''
open('docs/antenna_mini.html', 'w', encoding='utf8', newline='\n').write(html); print('docs/antenna_mini.html', len(html))
