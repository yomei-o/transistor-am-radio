"""docs/antenna.html：バーアンテナの選び方。先に sim/sim_antenna.py を実行しておく。値段・仕様・在庫は商品ページから手で写した。"""
import json, math, re
CHECK = '2026年12月29日'
css = re.search(r"css = '''\n(.*?)'''", open('build.py', encoding='utf8').read(), re.S)[1]
R = {(r['ratio'], round(r['L']), round(r['fc']), r['bf']): r for r in json.load(open('sim/antenna.json'))}
S = lambda n, f=954: R[n, 330, f, 200]
A = 'https://www.aitendo.com/product/'
def cov(L, C):  # 端の周波数[kHz]。配線の余分を10pF、バリコンの最小を最大の6%と仮定
    f = lambda c: 1 / (2 * math.pi * math.sqrt(L * 1e-6 * c * 1e-12)) / 1e3; return f(C + 10), f(10 + .06 * C)
# 型番, URL, 税込円, 棒, 主巻線µH(下限,上限), 使う巻線, 巻数, ひとこと
ON = [('SL-50GT', 'https://www.rpe-parts.co.jp/view/item/000000002199', 785, 'φ8×50mm', (310, 350), '1次（接続図で確認）', 0, 'RPEパーツ（あさひ通信製）。ストレートラジオ用で、330±20µH、260pF用と明記。<b>条件がぴったり</b>。リード線に色分けがないという報告あり'),
 ('BT340DA', A + '20090', 324, '3×8×50mm', (340, 340), 'T1（82回）', 82, '薄いので基板に載せやすい'),
 ('BT360CA', A + '13671', 324, 'φ8×50mm', (350, 370), 'T1（90回）', 90, '260pFが適合と明記'),
 ('BT330BA', A + '17618', 324, '4×8×50mm', (250, 330), '1つだけ', None, '巻線が1つなので迷わない。コイルを棒の中央に置いて使う'),
 ('BT360CB', A + '20116', 275, 'φ5×30mm', (366, 366), 'T2（105回）', 105, 'ホルダー付きでブレッドボード向き。棒が短いので、電波の強い地域で'),
 ('BT550DH', A + '12840', 214, 'φ6×30mm', (290, 340), 'T2（94回）', 94, 'いちばん安い。棒が短いので、電波の強い地域で')]
OFF = [('BT330DE', A + '21775', 319, 'φ10×50mm', (330, 330), 'T2（70回）', 70, '長さは基板の枠に合うが、太さが2mmはみ出す'),
 ('BT330DD', A + '12839', 385, 'φ10×70mm', (330, 330), 'T2（65回）', 65, '値がちょうどよく、棒も長め。<b>外付けならこれ</b>'),
 ('BT350DA', A + '20150', 324, 'φ10×70mm', (190, 350), 'T1（68回）', 68, 'コイルを中央寄りに置く'),
 ('BT650DD', A + '13617', 385, 'φ10×80mm', (239, 375), 'T1（65回）', 65, '高Qの棒。コイルを中央寄りに置く'),
 ('BT380DB', A + '21773', 385, 'φ10×90mm', (380, 380), 'T2（65回）', 65, '中央で380µH。少し端へずらして合わせる'),
 ('BT360DE', A + '13170', 319, 'φ10×100mm', (220, 390), 'T1（65回）', 65, 'この中でいちばん長い')]
ALT = [('BT600-0850DA', A + '17882', 429, 'φ8×50mm', (546, 610), 'T2', None, '基板に載る大きさ。Q200以上と明記'),
 ('BT550CB', A + '15973', 275, 'φ10×50mm', (480, 640), 'T2（95回）', 95, '安い'),
 ('BT650DA', A + '19616', 385, 'φ10×70mm', (592, 778), 'T1（106回）', 106, 'コイルを端寄りに置く')]
def rows(l, C, div):
    o = ''
    for n, u, y, s, (a, b), w, t, m in l:
        want = min(max(a, 330 if C == 260 else 560), b); lo, hi = cov(want, C)
        o += (f'<tr><td><a href="{u}"><b>{n}</b></a></td><td>{y}円</td><td>{s}</td><td>{a if a == b else f"{a}〜{b}"}µH</td><td>{w}</td><td>{"まず付属の2次巻線" if t == 0 else f"<b>{round(t / div)}回</b>" if t else "<b>6回</b>から試す"}</td>'
              f'<td>{round(lo, -1):.0f}〜{round(hi, -1):.0f}kHz</td><td>{m}</td></tr>')
    return ('<div class="scroll"><table class="pick"><tr><th>型番</th><th>税込</th><th>棒</th><th>主巻線</th><th>使う巻線</th><th>自分で巻く</th><th>受信範囲の目安</th><th>ひとこと</th></tr>' + o + '</table></div>')
bars = ''.join(f'<div class="bar"><span>{t}</span><i><b style="width:{S(n)["gain"] / S(12)["gain"] * 100:.0f}%"></b></i><em>{S(n)["gain"] / S(12)["gain"] * 100:.0f}%</em></div>' for n, t in ((12, '70回に6回（1/12）'), (6, '1/6'), (3.5, '70回に20回（1/3.5）'), (2, '82回に40回（約1/2）')))
wid = {n: S(n)['bw'] for n in (12, 6, 3.5)}
html = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>AMラジオのバーアンテナ選び</title>
<meta name="description" content="260pFのポリバリコンと組む330µH前後のバーアンテナの選び方。aitendoとRPEパーツの候補、使う巻線、自分で巻く回数、受信範囲の計算。">
<meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet"><style>{css}
.pick{{min-width:940px}}.pick td:nth-child(-n+4),.pick td:nth-child(6),.pick td:nth-child(7){{white-space:nowrap}}.tool{{border:1px solid var(--line);padding:18px;margin:14px 0}}.tool input[type=range]{{width:100%;accent-color:var(--acc)}}.tool label{{margin-right:18px}}.tool svg{{display:block;width:100%;height:auto;margin-top:8px}}.tool text{{fill:var(--ink);font-size:13px}}@media(max-width:640px){{.tool text{{font-size:21px}}}}#msg{{font-weight:700;margin:8px 0 0}}</style></head><body>
<header><h1>バーアンテナの選び方</h1><p><a href="index.html">3石AMラジオ</a>に使えるアンテナを、買える品から選びました。260pFのポリバリコンなら、<b>330〜380µH</b>の巻線が付いたものを使います。</p></header><main>
<h2>迷ったらこの3つ</h2>
<ul><li><b>基板に載せる</b>：<a href="{ON[0][1]}">SL-50GT</a>（RPEパーツ、785円）。330µH、260pF用、φ8×50mmで、このラジオの条件と全部合います。トランジスタへ渡す2次巻線も付いているので、まず巻き足さずに試せます。</li>
<li><b>aitendoでそろえる</b>：<a href="{ON[1][1]}">BT340DA</a>（324円）。基板の枠に収まります。</li>
<li><b>電波が弱い</b>：<a href="{OFF[1][1]}">BT330DD</a>（385円）。棒が太く長いほど電波を多く拾えます。基板の外に置きます。</li></ul>
<p>自作もできます。基板に載せるなら<a href="antenna_mini.html">フェライト棒に巻く小型アンテナ</a>、電波が弱いなら<a href="antenna_diy.html">段ボール箱の大きなアンテナ</a>です。</p>
<h2>受信範囲を確かめる</h2>
<div class="tool"><label><input type="radio" name="c" value="260" checked> ポリバリコン 260pF</label><label><input type="radio" name="c" value="160"> 160pF</label>
<p style="margin:12px 0 0"><label for="l">アンテナの主巻線：<b id="lv"></b></label></p><input id="l" type="range" min="150" max="800" step="10" value="330"><svg id="g" viewBox="0 0 800 92" role="img" aria-label="受信できる周波数の範囲"></svg><p id="msg" aria-live="polite"></p></div>
<p>配線などの余分な容量を10pF、ポリバリコンの最小容量を最大の6%と仮定した目安です。端の局が入らないときは、コイルを棒の中央へ寄せると低い側に、端へ寄せると高い側に動きます。</p>
<h2>基板に載る大きさ</h2><p>基板の枠は50×8mmです。どれも260pFのポリバリコンと組みます。</p>{rows(ON, 260, 12)}
<h2>外に置く、大きめのアンテナ</h2><p>線でつないで基板の外に出します。ACアダプターから離しやすいのも利点です。</p>{rows(OFF, 260, 12)}
<h2>小さい巻線を自分で巻く場合</h2>
<div class="two"><section><p>このラジオは、主巻線のほかに、トランジスタQ1へ渡す<b>小さい巻線</b>を使います。主巻線の<b>1/12くらいの回数</b>がちょうどよく、70回なら6回です。</p><p>aitendoの品の多くには、20〜40回の2つ目の巻線が最初から付いています。これは<b>このラジオには多すぎます</b>。Q1が電波のエネルギーを取りすぎて、感度が落ち、隣の局も混ざりやすくなります。</p><p>SL-50GTのような<b>ストレートラジオ用</b>のアンテナには、トランジスタにつなぐ2次巻線が最初から付いています（<a href="http://www5a.biglobe.ne.jp/~toyoyasu/Radio_2tr2.htm">使用例</a>）。まずそれをS1とS2につなぎ、感度が低い、局が混ざるときだけ巻き足しを試します。</p></section>
<section><h3>小さい巻線の回数と感度</h3>{bars}<p>954kHzでの計算値。1/12のときを100%としています。</p></section></div>
<p>選べる周波数の幅も変わります。1/12なら約{wid[12]:.0f}kHzですが、1/6で約{wid[6]:.0f}kHz、1/3.5では100kHzを超えます。AM放送は9kHz刻みなので、幅が狭いほど局を分けやすくなります。</p>
<h2>つなぎ方</h2>
<ol><li>テスターで抵抗を測り、主巻線（抵抗が大きいほう）の両端を見つける。3本線の品は、共通の線が真ん中にある。色と巻線の対応は商品ページで確かめる。</li>
<li>主巻線の両端を、基板の<b>HOT</b>と<b>G</b>につなぐ。</li><li>aitendoの品では、最初から付いている小さい巻線は<b>使わない</b>。線の先を絶縁し、どこにもつながない。3本線なら余る1本だけを絶縁する。</li>
<li>主巻線のすぐ隣に、細い被覆線を表の回数だけ巻き、<b>S1</b>と<b>S2</b>につなぐ。向きはどちらでもよい。</li><li>低い局が入るかを確かめながらコイルを動かし、決まったらテープで留める。</li></ol>
<p>ブレッドボードでは、HOT・Gが e30・e27、S1・S2が e26・e28 です。アンテナの線は細いリッツ線が多いので、切れないよう先に固定してからはんだ付けします。</p>
<h2>ポリバリコンが160pFなら</h2>
<p>小型のポリバリコンには、AM側が140〜160pFのものが多くあります（例：<a href="{A}20322">aitendoのVC223</a>）。この場合は330µHでは低い局に届かないので、<b>530〜620µH</b>の巻線を選びます。小さい巻線は主巻線の1/16くらいにします。このラジオの標準は260pFなので、先にポリバリコンが手元にある人向けです。</p>{rows(ALT, 160, 16)}
<h2>避けるもの</h2>
<ul><li><b>電波時計用</b>（40kHz・60kHz）：AM放送には合いません。</li><li><b>主巻線の値が書いていないもの</b>：2つの巻線を直列にした合計だけが書かれていることがあります。「T1+T2」の値ではなく、使う巻線だけの値を見ます。</li></ul>
<p>値段と仕様は{CHECK}に商品ページで確認したものです。そのときaitendoの品は、すべて在庫がありました。RPEパーツは在庫数の表示がありません。寸法と値は商品ページの表記で、このラジオと組み合わせた実物の確認はまだしていません。受信範囲と感度は<a href="https://github.com/yomei-o/transistor-am-radio/blob/main/sim/sim_antenna.py">計算値</a>です。</p>
</main><script>
const $=i=>document.getElementById(i),X=f=>20+(f-400)/1500*760;function go(){{const L=+$('l').value,C=+document.querySelector('[name=c]:checked').value,f=c=>1/(2*Math.PI*Math.sqrt(L*1e-6*c*1e-12))/1e3,a=f(C+10),b=f(10+.06*C),t=(x,y,s,q)=>`<text x="${{x}}" y="${{y}}" text-anchor="${{q||'middle'}}">${{s}}</text>`,w=(p,q,y,c)=>`<rect x="${{X(Math.max(400,p))}}" y="${{y}}" width="${{X(Math.min(1900,q))-X(Math.max(400,p))}}" height="16" rx="3" fill="${{c}}"/>`;
$('lv').textContent=L+'µH';let o=w(531,1602,22,'var(--line)')+w(a,b,44,'var(--acc)')+t(X(531),16,'AM放送 531kHz','start')+t(X(1602),16,'1602kHz','end');for(let k=400;k<=1900;k+=300)o+=t(X(k),84,k+'kHz',k==400?'start':k==1900?'end':'middle');$('g').innerHTML=o;
const lo=a<=545,hi=b>=1590;$('msg').textContent='約'+Math.round(a/10)*10+'〜'+Math.round(b/10)*10+'kHz：'+(lo&&hi?'AM放送のほぼ全部に合います。':lo?'高い局に届きません。値の小さいアンテナを選びます。':hi?'低い局に届きません。値の大きいアンテナを選びます。':'両端とも届きません。')}}
$('l').oninput=go;document.querySelectorAll('[name=c]').forEach(e=>e.onchange=go);go();</script></body></html>'''
open('docs/antenna.html', 'w', encoding='utf8', newline='\n').write(html); print('docs/antenna.html', len(html))
for n, *_ , L, w, t, m in [(x[0], *x[1:]) for x in ON + OFF]: print(n, [tuple(round(v) for v in cov(q, 260)) for q in L])
