"""docs/antenna_diy.html：段ボール箱で作るループアンテナ。巻数・範囲・感度の計算もここで行う。"""
import math, re
css = re.search(r"css = '''\n(.*?)'''", open('build.py', encoding='utf8').read(), re.S)[1]
P = .2          # 巻く間隔[cm]
EXTRA, CMAX = 25, 260   # 余分な容量（配線10pF＋コイル自身15pF）と、ポリバリコンの最大
def par(l, D): return .002 * (l * math.asinh(l / D) - math.hypot(l, D) + D)      # 平行な2線の相互インダクタンス[µH]
def ind(w, h, N, r=.025):   # 長方形の輪を1回ずつ足し合わせる
    t = 0
    for k in range(N):
        z = k * P or r; m = 2 * (par(w, z) - par(w, math.hypot(h, z)) + par(h, z) - par(h, math.hypot(w, z))); t += m * (N if k == 0 else 2 * (N - k))
    return t
def f(L, c): return 1 / (2 * math.pi * math.sqrt(L * 1e-6 * c * 1e-12)) / 1e3
def rng(L): return f(L, CMAX + EXTRA), f(L, .06 * CMAX + EXTRA)
def turns(w, h): return next(n for n in range(3, 90) if ind(w, h, n) >= 300)
m = 50 / 8; q = math.sqrt(m * m - 1); MU = (m * m - 1) / (m / q * math.log(m + q) - 1)      # φ8x50mmの棒の実効透磁率
BAR = 80 * math.pi * .004 ** 2 * MU                                                    # 80回巻きのバーアンテナの実効面積[m2]
tr = ''
for w, h in ((20, 20), (30, 20), (25, 25), (30, 30), (40, 30)):
    n = turns(w, h); L = ind(w, h, n); a, b = rng(L); g = n * w * h * 1e-4 / BAR
    tr += f'<tr><td><b>{w}×{h}cm</b></td><td><b>{n}回</b></td><td>{max(1, round(n / 12))}回</td><td>約{math.ceil(n * 2 * (w + h) / 100 + 1)}m</td><td>{L:.0f}µH</td><td>{round(a, -1):.0f}〜{round(b, -1):.0f}kHz</td><td>約{g:.0f}倍</td></tr>'
    print(w, h, n, round(L), round(a), round(b), round(g, 1))
pt = lambda t: (120 + 100 * t, 120 - 66 * t)
def turn(t, c, sw=3):
    x, y = pt(t); return f'<path d="M{x:.0f} {y:.0f}h200v200" fill="none" stroke="{c}" stroke-width="{sw}"/>'
MAIN, SUB = 'var(--acc)', 'var(--sub)'
def lead(t, y, c, s, d):
    a, b = pt(t); return f'<path d="M{a+200:.0f} {b+200:.0f}L500 {y}H560" fill="none" stroke="{c}" stroke-width="3"/><circle cx="560" cy="{y}" r="5" fill="{c}"/><text x="574" y="{y+6}"><tspan font-weight="700">{s}</tspan>　{d}</text>'
box = ('<svg viewBox="0 0 800 400" role="img" aria-label="段ボール箱の側面に主巻線を巻き、そのとなりに小さい巻線を2回巻いた図">'
  '<path d="M120 120l100 -66h200v200l-100 66h-200z" fill="var(--card)" stroke="var(--ink)"/><path d="M120 120h200v200h-200zM320 120l100 -66" fill="none" stroke="var(--ink)"/>'
  + ''.join(turn(.34 + i * .07, MAIN) for i in range(9)) + turn(.12, SUB) + turn(.2, SUB)
  + lead(.9, 236, MAIN, 'HOT', '主巻線の端') + lead(.34, 276, MAIN, 'G', '主巻線の反対の端') + lead(.2, 316, SUB, 'S1', '小さい巻線') + lead(.12, 356, SUB, 'S2', '小さい巻線')
  + '<text x="220" y="226" text-anchor="middle">段ボール箱</text><text x="440" y="100" fill="var(--acc)">主巻線（2mm間隔）</text><path d="M436 95L396 88" stroke="var(--acc)"/></svg>')
way = ('<svg viewBox="0 0 800 190" role="img" aria-label="上から見た図。輪の面の延長線上に放送局があると強く受かる">'
  '<text x="40" y="100">放送局</text><circle cx="66" cy="66" r="9" fill="var(--ink)"/><path d="M110 92H250" stroke="var(--ink)" stroke-width="2" stroke-dasharray="7 6"/><path d="M250 92l-12 -6v12z" fill="var(--ink)"/>'
  '<rect x="275" y="80" width="150" height="24" rx="3" fill="var(--acc)"/><text x="350" y="138" text-anchor="middle" font-weight="700">よく聞こえる</text><text x="350" y="162" text-anchor="middle">箱の巻いた面が放送局を向く</text>'
  '<rect x="613" y="17" width="24" height="110" rx="3" fill="var(--mute)"/><text x="625" y="152" text-anchor="middle" font-weight="700">ほとんど聞こえない</text><text x="625" y="176" text-anchor="middle">箱の口が放送局を向く</text></svg>')
html = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>段ボール箱で作るAMラジオのアンテナ</title>
<meta name="description" content="バーアンテナが手に入らないときに、段ボール箱とエナメル線で作るAMラジオ用ループアンテナ。箱の大きさ別の巻数、電線の長さ、作り方、つなぎ方。">
<meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet"><style>{css}
:root{{--sub:light-dark(#1f5fbf,#86b4ff);--mute:light-dark(#a99a90,#7d6c62);--card:light-dark(#f4e6d4,#3a2b20)}}.fig svg{{display:block;width:100%;min-width:620px;max-width:900px;height:auto}}.fig text{{fill:currentColor;font-size:17px}}.t{{min-width:760px}}.tool{{border:1px solid var(--line);padding:18px;margin:14px 0}}.tool input{{width:100%;accent-color:var(--acc)}}.tool output{{display:block;font-size:20px;font-weight:700;margin-top:10px}}</style></head><body>
<header><h1>段ボール箱でアンテナを作る</h1><p>バーアンテナが手に入らないときは、段ボール箱に線を巻けば代わりになります。<b>25cm角の箱なら25回、エナメル線は約26m</b>です。<a href="index.html">3石AMラジオ</a>にそのままつなげます。</p></header><main>
<h2>しくみ</h2><p>バーアンテナは、フェライトという材料の棒が電波を集めます。棒がない分は、<b>輪を大きくして</b>補います。計算では、基板に載る小さなバーアンテナ（φ8×50mm）より10倍以上大きな信号を拾えるので、電波の弱い所にも向いています。かわりに場所を取ります。</p>
<h2>用意するもの</h2>
<ul><li><b>段ボール箱</b>：1辺20〜40cm、奥行き7cm以上。木枠やプラスチックの箱でも作れます。金属の箱や、アルミを貼った保冷箱は使えません。</li>
<li><b>エナメル線（0.4〜0.5mm）</b>：軽くて巻きやすく、扱いやすい太さです。「ポリウレタン銅線」「UEW」の名前で売られています。外側1〜1.5mmのビニール電線でも同じ回数で作れます。</li>
<li><b>テープ、定規、ペン、紙やすり</b></li><li><b>260pFのポリバリコン</b>：アンテナを自作しても必要です。</li></ul>
<h3>エナメル線の太さ</h3>
<div class="scroll"><table class="t"><tr><th>太さ</th><th>このアンテナには</th><th>買える例</th></tr>
<tr><td>0.2mm前後</td><td>使えるが、細くて切れやすい。小さなバーアンテナの巻き足し向き</td><td></td></tr>
<tr><td><b>0.3mm前後</b></td><td>使える。いちばん安く済む</td><td><a href="https://akizukidenshi.com/catalog/g/g109583/">秋月 0.29mm 20m</a>（230円）を2巻</td></tr>
<tr><td><b>0.4〜0.5mm</b></td><td><b>おすすめ</b>。切れにくく、手で形が付く</td><td><a href="https://akizukidenshi.com/catalog/g/g113709/">秋月 0.4mm 10m</a>（220円）を3巻、<a href="https://www.sengoku.co.jp/mod/sgk_cart/detail.php?code=EEHD-4ZW4">千石 0.5mm 100m</a>（2,320円）</td></tr>
<tr><td>0.8〜1.0mm</td><td>使えるが、硬くて重く、箱がへこみやすい</td><td></td></tr></table></div>
<p style="margin-top:12px">太さが変わっても、巻数はほとんど変わりません。巻の途中で足りなくなったら、被膜をはがしてねじり、はんだ付けしてテープで絶縁します。値段は2026年12月29日のものです。</p>
<h2>作り方</h2>
<div class="scroll fig">{box}</div>
<ol><li>箱の側面をぐるっと一周するように、<b>2mm間隔</b>の目印を付ける。</li><li>巻き始めを15cmほど残してテープで留め、表の回数だけ同じ向きに巻く。線は重ねない。きっちり詰めて巻くと、余分な容量が増えて高い局が入らなくなる。</li><li>巻き終わりも15cm残して留める。これが<b>主巻線</b>です。</li><li>主巻線のG側のすぐ隣に、別の線を<b>2〜3回</b>巻く。これが<b>小さい巻線</b>です。</li><li>エナメル線は表面が絶縁されているので、<b>線の先の被膜を2cmほど紙やすりで全周はがし</b>、銅の色が出たらはんだを付ける。</li><li>テスターで、主巻線の両端と、小さい巻線の両端がそれぞれつながっていて、2つの巻線どうしはつながっていないことを確かめる。</li></ol>
<h2>箱の大きさと巻数</h2>
<div class="scroll"><table class="t"><tr><th>巻く輪の大きさ</th><th>主巻線</th><th>小さい巻線</th><th>主巻線の長さ</th><th>値</th><th>受信範囲の目安</th><th>拾う信号*</th></tr>{tr}</table></div>
<p style="margin-top:12px">*φ8×50mmのバーアンテナとの比。すべて計算値で、巻く間隔は2mm、余分な容量は25pFと仮定しています。</p>
<h3>手元の箱で計算する</h3>
<div class="tool"><label>横：<b id="wv"></b><input id="w" type="range" min="15" max="50" value="25"></label><label>縦：<b id="hv"></b><input id="h" type="range" min="15" max="50" value="25"></label><output id="o" for="w h"></output></div>
<p><b>高い局が入らないとき</b>は、主巻線を2〜3回ほどきます。輪のアンテナはコイル自身にも容量があるため、1つの巻数でAM放送の端から端までは届きません。<b>低い局が入らないとき</b>は、2〜3回足します。長めに残しておくと調整が楽です。</p>
<h2>ラジオにつなぐ</h2>
<div class="scroll"><table class="t"><tr><th>線</th><th>基板</th><th>ブレッドボード</th></tr><tr><td>主巻線（小さい巻線から遠い端）</td><td>HOT</td><td>e30</td></tr><tr><td>主巻線（小さい巻線に近い端）</td><td>G</td><td>e27</td></tr><tr><td>小さい巻線の両端（向きは自由）</td><td>S1、S2</td><td>e26、e28</td></tr></table></div>
<p style="margin-top:12px">エナメル線は細いので、先を箱にテープで固定してから、ビニール電線につなぎ替えてブレッドボードに挿すと切れにくくなります。HOTの線はとくに短くします。長いと、余分な容量が増えて高い局が入らなくなります。</p>
<h2>向きを合わせる</h2><div class="scroll fig">{way}</div>
<p>上から見た図です。箱をゆっくり回して、いちばんよく聞こえる向きを探します。</p>
<ul><li><b>音が割れるとき</b>：近くの強い局では、信号が大きすぎます。箱の向きを変えて弱めます。計算でも、信号が大きくなりすぎると音が大きく歪みました。</li><li><b>ブーンやジーという音が入るとき</b>：大きな輪はノイズもよく拾います。ACアダプター、PC、LED照明から離し、ノイズが小さくなる向きを探します。最初は9V電池で試します。</li></ul>
<h2>ほかの手に入れ方</h2>
<ul><li><b>壊れたAMラジオから外す</b>：黒い棒に線が巻いてあるのがバーアンテナです。電池式のものから、電池を抜いて外します。市販のラジオでは値が違うことが多いので、<b>ポリバリコンも一緒に外して</b>組で使うのが近道です。コンセント式のラジオは、中に危険な電圧が残ることがあるので開けません。</li><li><b>小さく作る</b>：110円のフェライト棒に巻けば、<a href="antenna_mini.html">基板に載る大きさ</a>になります。</li><li><b>買う</b>：324円からあります。<a href="antenna.html">買えるアンテナの一覧</a>へ。</li></ul>
<h3>棒の代わりにならないもの</h3><p>釘や鉄の棒は、AM放送の周波数では損失が大きく、コイルの効きを悪くします。磁石やアルミ箔も使えません。電線に付けるノイズ止めのフェライトは、短いうえに高い周波数を熱に変えて消すための材料なので、アンテナには向きません。</p>
<p>このページの巻数と感度は<a href="https://github.com/yomei-o/transistor-am-radio/blob/main/antenna_diy.py">計算値</a>です。実物ではまだ試していません。</p>
</main><script>
const $=i=>document.getElementById(i),par=(l,D)=>.002*(l*Math.asinh(l/D)-Math.hypot(l,D)+D);
function ind(w,h,N){{let t=0;for(let k=0;k<N;k++){{const z=k*{P}||.025;t+=2*(par(w,z)-par(w,Math.hypot(h,z))+par(h,z)-par(h,Math.hypot(w,z)))*(k?2*(N-k):N)}}return t}}
function go(){{const w=+$('w').value,h=+$('h').value;let n=3;while(ind(w,h,n)<300)n++;const L=ind(w,h,n),f=c=>Math.round(1/(2*Math.PI*Math.sqrt(L*c*1e-18))/1e4)*10;$('wv').textContent=w+'cm';$('hv').textContent=h+'cm';
$('o').textContent=`主巻線 ${{n}}回、小さい巻線 ${{Math.max(1,Math.round(n/12))}}回、主巻線の長さ 約${{Math.ceil(n*2*(w+h)/100+1)}}m（約${{f({CMAX+EXTRA})}}〜${{f({.06*CMAX+EXTRA})}}kHz）`}}
$('w').oninput=$('h').oninput=go;go();</script></body></html>'''
open('docs/antenna_diy.html', 'w', encoding='utf8', newline='\n').write(html); print('docs/antenna_diy.html', len(html))
