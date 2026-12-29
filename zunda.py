"""docs/zunda.html：ラジオとアンプ、ACアダプター対策の原理を会話で説明する。"""
import json
from zunda_base import CSS, talk, chain, sec
T = json.load(open('sim/results.json', encoding='utf8'))['tran']
W = {k: {'w': [round(v, 2) for v in T[k]['wave'][:500]], 'p': round(T[k]['whistle'] / T[k]['tone'] * 100, 1)} for k in ('rc', 'coil', 'earth', 'battery')}
two = lambda a, b: f'<div class="two" style="margin-top:18px"><div>{a}</div>{b}</div>'
rng = lambda i, t, a, b, v: f'<label for="{i}">{t}<span id="{i}v" class="v"></span></label><input type="range" id="{i}" min="{a}" max="{b}" value="{v}">'
chips = lambda i, l: f'<div class="chips" id="{i}">' + ''.join(f'<button type="button" data-k="{k}" aria-pressed="{"true" if n == 0 else "false"}">{t}</button>' for n, (k, t) in enumerate(l)) + '</div>'
pic = lambda i, t, h=230: f'<svg id="{i}" viewBox="0 0 520 {h}" role="img" aria-label="{t}" style="width:100%;height:auto;display:block"></svg>'

body = sec('am', '放送局は、電波の「強さ」に声を乗せるのだ', two(talk(
  ('m', 'ラジオって、声がそのまま飛んでくるの？'),
  ('z', '違うのだ。音は1秒に20〜2万回くらいの、ゆっくりした揺れなのだ。そのままでは電波として遠くへ飛ばしにくいのだ。'),
  ('z', 'そこで放送局は、1秒に約100万回も揺れる電波を出して、その<b>強さを声に合わせて変える</b>のだ。これがAM（振幅変調）なのだ。'),
  ('m', '電波が荷物を運ぶトラックで、声が荷物なのね。'),
  ('z', 'そうなのだ。だからラジオの仕事は、<b>トラックを選んで、荷物だけ降ろす</b>ことなのだ。右のボタンを順番に押すと、声が電波に乗って、また声に戻るまでが見えるのだ。')),
  f'<div class="panel">{chips("ams", [("0", "1 声"), ("1", "2 電波に乗せる"), ("2", "3 片側だけにする"), ("3", "4 ならす")])}{pic("amv", "声と電波の波形")}{rng("amd", "声の大きさ", 10, 90, 60)}<div class="msg" id="amm"></div><p class="small">説明用の模型です。本物の電波は、声よりはるかに細かく揺れます。</p></div>'))
body += sec('tune', '選局は、ブランコを押すのと同じなのだ', two(talk(
  ('m', '空にはたくさんの局の電波があるのに、どうして1つだけ聞けるの？'),
  ('z', 'ブランコは、ちょうどいいタイミングで押したときだけ大きく揺れるのだ。<b>バーアンテナのコイルとポリバリコン</b>も、決まった速さの電波でだけ大きく揺れる。これが共振なのだ。'),
  ('z', 'ポリバリコンのつまみを回すと、電気をためる量が変わって、揺れやすい速さが変わる。それが「局を合わせる」ということなのだ。'),
  ('m', '隣の局が混ざることもある？'),
  ('z', 'あるのだ。このラジオは選ぶ所が1か所だけなので、周波数の近い強い局は混ざりやすい。市販のラジオは、選ぶ回路をもっと重ねているのだ。')),
  f'<div class="panel">{rng("vc", "ポリバリコンの容量", 25, 280, 84)}{pic("tuv", "周波数ごとの電波の大きさ")}<div class="readout"><div>いちばん大きく揺れる周波数<b id="tuf"></b></div></div><p class="small">コイル330µH、共振の鋭さQ=80として計算。縦線は局の例です。</p></div>'), True)
body += sec('amp', 'アンプは、小さな力で大きな水門を動かすのだ', two(talk(
  ('m', 'トランジスタは、電気を増やす部品なの？'),
  ('z', 'よくある誤解なのだ。<b>トランジスタは電気を生み出さない</b>。電源から流れる大きな電流を、小さな電流で加減しているだけなのだ。'),
  ('z', '水門でたとえると、軽いハンドルがベース、たくさんの水がコレクタの電流なのだ。2SC1815だと、ベースに流した電流の100〜数百倍がコレクタに流れるのだ。'),
  ('m', 'じゃあ、声をベースにつなげばいいのね。'),
  ('z', 'それだけだと足りないのだ。水門は「閉じる」より下には動かせない。だから最初に<b>半分くらい開けておく</b>。これがバイアスなのだ。右で開け具合を変えると、上や下がつぶれるのがわかるのだ。'),
  ('m', 'つぶれると、音が割れるのね。')),
  f'<div class="panel">{rng("bi", "最初の開け具合（バイアス）", 0, 90, 43)}{rng("bs", "入れる信号の大きさ", 5, 40, 20)}{pic("big", "トランジスタに入れる電流と、出てくる電圧の波形")}<div class="msg" id="bim"></div><p class="small">電源8V、抵抗4.7kΩ、増幅率200の単純な模型です。</p></div>'))
body += sec('three', '3つのトランジスタには、別々の仕事があるのだ', '''<div class="steps"><div><b class="t">Q1：大きくする</b>アンテナで拾った電波はとても弱い。まず電波のまま大きくするのだ。</div><div><b class="t">Q2：声を取り出す</b>わざとほんの少しだけ開けておく。すると波の片側だけがよく通って、電波から声を取り出せる。これを検波というのだ。</div><div><b class="t">Q3：イヤホンを動かす</b>電圧はほぼそのまま、流せる電流を増やす。イヤホンを動かす力持ちなのだ。</div></div>''' + talk(
  ('m', 'アンプで避けたかった「つぶれ」を、Q2ではわざと使うの？'),
  ('z', 'するどいのだ！<b>音を大きくするときは邪魔者、電波から声を取り出すときは主役</b>。同じトランジスタでも、開け具合で役目が変わるのだ。'),
  ('m', '昔のラジオにあったゲルマニウムダイオードは？'),
  ('z', 'その仕事をQ2がやるから、要らないのだ。')), True)
body += sec('adapter', 'ACアダプターは、小さな放送局でもあるのだ', two(talk(
  ('m', '電池のかわりにACアダプターを使うだけでしょう？どうして難しいの？'),
  ('z', '最近の軽いACアダプターは<b>スイッチング方式</b>なのだ。中で電気を1秒に何万回も入れたり切ったりしている。だから小さく作れるのだ。'),
  ('z', 'でも、急な入り切りをすると、その2倍、3倍、4倍…の速さの揺れも一緒に出る。これが<b>AM放送の周波数にちょうど重なる</b>のだ。'),
  ('m', '聞きたい局のすぐ隣に、別の局ができるようなものね。'),
  ('z', 'そうなのだ。隣り合うと「ピー」という音になって聞こえるのだ。アダプターの入り切りの速さは、製品や使い方で変わるのだ。')),
  f'<div class="panel">{rng("sw", "アダプターの入り切りの速さ", 40, 150, 65)}{pic("swg", "スイッチングのノイズがAM放送の帯域に並ぶ様子", 190)}<div class="msg" id="swm"></div><p class="small">強さの減り方は、わかりやすくした目安です。</p></div>'))
body += sec('filter', 'ノイズは、2つの道から入ってくるのだ', '''<div class="steps"><div><b class="t">道1：＋と−の間の揺れ</b>電圧が細かく揺れる。抵抗で流れをしぼり、コンデンサにためてならす。抵抗とコンデンサで消せるのだ。</div><div><b class="t">道2：＋と−が一緒に揺れる</b>電圧の差は変わらないので、コンデンサは気づけない。ラジオごと揺れて、アンテナに入ってしまうのだ。</div></div>''' + two(talk(
  ('m', '2つ目の道は、どうやって止めるの？'),
  ('z', '<b>コイル</b>なのだ。コイルは、ゆっくりした電流は通して、速い揺れは通しにくい。ラジオに必要な直流はほぼ素通り、100万回の揺れには大きな壁になるのだ。'),
  ('m', '＋と−の両方に入っているのは？'),
  ('z', '一緒に揺れるノイズは、両方の線を通ってくるからなのだ。片方だけふさいでも、もう片方から入ってくるのだ。'),
  ('z', '右は、このラジオの回路をシミュレーターで計算したイヤホンの波なのだ。きれいな波が声、細かいギザギザがノイズなのだ。'),
  ('m', 'コイルを入れると、ずいぶん元の形に戻るのね。'),
  ('z', 'ただし<b>小さい値のコイルに替えると、逆に増えることがある</b>のだ。コンデンサなどと共振して、選局と同じことがノイズで起きるのだ。4.7mHを守るのだ。')),
  f'<div class="panel">{chips("fls", [("rc", "抵抗とコンデンサだけ"), ("coil", "＋コイル（この回路）"), ("earth", "＋アース線"), ("battery", "電池")])}{pic("flv", "イヤホンの波形")}<div class="readout"><div>ピーという音の大きさ（声を100%として）<b id="flp"></b></div></div><p class="small">ngspiceの計算。ノイズの強さと入り方は仮定した値で、実機ではまだ確かめていません。</p></div>'), True)
body += sec('try', '作るときは、電池から始めるのだ', '<div class="steps"><div><b class="t">1. 電池で聞く</b>ノイズのない9V電池で放送が聞こえるか確かめる。聞こえないなら、電源以外が原因なのだ。</div><div><b class="t">2. アダプターに替える</b>増えた雑音がアダプターの分。違いを耳で聞けるのだ。</div><div><b class="t">3. アンテナを動かす</b>アダプターから1m以上離して、向きを変える。静かな向きを探すのだ。</div></div>' + talk(
  ('m', 'アース線は、どこにつないでもいいの？'),
  ('z', '<b>コンセントの穴とガス管は絶対にだめなのだ。</b>感電や火事につながる。ACアダプターの中も、開けてはいけないのだ。アース線はなくても動くのだ。'),
  ('m', 'AM放送をやめる局もあるって聞いたけれど。'),
  ('z', 'FMに移る民放が多くて、AMを休んでいる局もあるのだ。作る前に、<b>普通のラジオで、家で強く入る局を探しておく</b>といいのだ。'),
  ('z', '<a href="index.html">回路図とブレッドボードの配線図</a>を見ながら、作ってみるのだ！')))

JS = r'''
const $=i=>document.getElementById(i),P=(f,n=500)=>{let s='';for(let i=0;i<=n;i++){s+=(i?'L':'M')+(10+i/n*500).toFixed(1)+' '+f(i/n).toFixed(1)}return s},
line=(d,c,w=2)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}"/>`,tx=(x,y,t,a='start',c='#444')=>`<text x="${x}" y="${y}" font-size="13" text-anchor="${a}" fill="${c}">${t}</text>`,
bg=h=>`<rect width="520" height="${h}" rx="12" fill="#fff"/>`,S=Math.sin,PI=Math.PI,G='#3f6d1c',B='#257de0',O='#d6500f';
function pick(id,fn){const b=[...$(id).children];b.forEach(x=>x.onclick=()=>{b.forEach(y=>y.setAttribute('aria-pressed',y===x));fn(x.dataset.k)});fn(b[0].dataset.k)}
let st=0;function am(k){if(typeof k==='string')st=+k;const m=$('amd').value/100;$('amdv').textContent='：'+Math.round(m*100)+'%';
 const a=t=>1+m*S(2*PI*2*t),c=t=>a(t)*S(2*PI*50*t),y=v=>115-v*50;let o=bg(230)+line('M10 115H510','#ddd',1);
 if(st===0)o+=line(P(t=>y(m*S(2*PI*2*t))),B,3);
 if(st===1)o+=line(P(t=>y(c(t)),1500),G,1.2)+line(P(t=>y(a(t))),B,3);
 if(st===2)o+=line(P(t=>y(Math.max(0,c(t))),1500),G,1.2);
 if(st===3)o+=line(P(t=>y(Math.max(0,c(t))),1500),'#b9cfa6',1)+line(P(t=>y(a(t)/PI)),O,3);
 $('amv').innerHTML=o;$('amm').textContent=['これが声なのだ。ゆっくりした波なのだ。','細かい波の「高さ」が、声と同じ形（青い線）になったのだ。これがAMの電波なのだ。','下半分を捨てたのだ。上下そろったままだと、平均が0で声が消えてしまうからなのだ。','コンデンサで細かい揺れをならすと、オレンジの声が戻ってきたのだ！'][st]}
pick('ams',am);$('amd').oninput=()=>am();
function tu(){const C=+$('vc').value,f0=1/(2*PI*Math.sqrt(330e-6*C*1e-12))/1e3;$('vcv').textContent='：'+C+'pF';$('tuf').textContent=Math.round(f0)+' kHz';
 const X=f=>10+(f-450)/1250*500,g=f=>1/Math.sqrt(1+(80*(f/f0-f0/f))**2),y=v=>195-v*160;let o=bg(230)+line('M10 195H510','#999',1);
 [594,954,1242].forEach(f=>{const v=g(f);o+=line(`M${X(f)} 195V${y(v)}`,O,7)+tx(X(f),214,f+'kHz','middle')});
 $('tuv').innerHTML=o+line(P(t=>y(g(450+t*1250)),900),B,2.5)}
$('vc').oninput=tu;tu();
function bi(){const b=$('bi').value/10,s=$('bs').value/10;
 document.querySelector('label[for=bi] span').textContent='：'+b.toFixed(1)+'µA';$('bsv').textContent='：±'+s.toFixed(1)+'µA';
 const i=t=>Math.max(0,b+s*S(2*PI*2.5*t)),v=t=>Math.max(.1,8-4700*200*i(t)*1e-6);
 $('big').innerHTML=bg(230)+tx(12,18,'入れる電流（ベース）')+line(P(t=>85-i(t)*4.5),B,2.5)+line('M10 85H510','#ddd',1)+tx(12,110,'出てくる電圧（コレクタ）')+line(P(t=>215-v(t)*11.5),O,3)+line('M10 215H510','#ddd',1);
 const cut=b<s,sat=8-.94*(b+s)<.1;$('bim').textContent=cut&&sat?'信号が大きすぎて、上も下もつぶれたのだ。':cut?'開け方が足りないのだ。閉じきって、出力の上側が平らになったのだ。':sat?'開けすぎなのだ。もうこれ以上開けなくて、出力の下側が平らになったのだ。':'ちょうどいいのだ。形はそのままで大きくなり、上下は逆さになるのだ。'}
$('bi').oninput=$('bs').oninput=bi;bi();
function sw(){const f=+$('sw').value,X=k=>10+k/1800*500;document.querySelector('label[for=sw] span').textContent='：1秒に'+(f/10)+'万回（'+f+'kHz）';
 let o=bg(190)+`<rect x="${X(531)}" y="28" width="${X(1602)-X(531)}" height="132" fill="#e9f6dc"/>`+tx(X(1066),20,'AM放送の範囲 531〜1602kHz','middle',G),n=0;
 for(let k=1;k*f<1800;k++){const q=k*f,i=q>=531&&q<=1602;n+=i;o+=line(`M${X(q)} 160V${160-120/Math.sqrt(k)}`,i?O:'#999',3)}
 $('swg').innerHTML=o+line('M10 160H510','#999',1)+tx(10,178,'0')+tx(510,178,'1800kHz','end');$('swm').textContent='放送の範囲に、ノイズが'+n+'本も並んでいるのだ。'}
$('sw').oninput=sw;sw();
const W=__W__;pick('fls',k=>{const w=W[k].w,m=w.reduce((a,b)=>a+b)/w.length;$('flv').innerHTML=bg(230)+line('M10 115H510','#ddd',1)+line('M'+w.map((v,i)=>(10+i/(w.length-1)*500).toFixed(1)+' '+(115-(v-m)*2).toFixed(1)).join('L'),k==='rc'?O:G,2.5);$('flp').textContent=W[k].p<.1?'ほぼ0%':'約'+(W[k].p>10?Math.round(W[k].p):W[k].p)+'%'});
'''.replace('__W__', json.dumps(W))
dia = chain([('アンテナ', '電波を選ぶ', False), ('Q1', '大きくする', True), ('Q2', '声を取り出す', True), ('Q3', '力をつける', True), ('イヤホン', '音になる', False)], '電波がアンテナ、3つのトランジスタを通ってイヤホンの音になる流れ')
nav = ''.join(f'<a href="#{a}">{t}</a>' for a, t in (('am', '電波と声'), ('tune', '選局'), ('amp', 'アンプ'), ('three', '3つの仕事'), ('adapter', 'ACアダプター'), ('filter', 'ノイズ対策'), ('try', '作る前に')))
html = f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ずんだもんと学ぶAMラジオ</title><meta name="claude:search" content="AMラジオとトランジスタアンプの原理、スイッチング式ACアダプターのノイズ対策を、ずんだもんと四国めたんの会話と動かせる図で説明する入門ページ。"><link href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@400;700;800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<nav class="top" aria-label="ページ"><b>ずんだもんと学ぶAMラジオ</b><a href="index.html">回路図と作り方</a></nav>
<header class="band hero"><div class="in"><div><h1><span style="display:inline-block">ラジオは、</span><span style="display:inline-block">どうして</span><span style="display:inline-block">聞こえるのだ？</span></h1><p class="lead">トランジスタ3個で、目に見えない電波を音に変えるのだ。ラジオとアンプのしくみ、ACアダプターで動かす工夫を、図を動かしながら見ていくのだ。</p><nav class="nav" aria-label="目次">{nav}</nav></div>
<div class="figs"><img src="img/zun_suit.webp" alt="ずんだもん" width="351" height="760"><img src="img/metan.webp" alt="四国めたん" width="284" height="760"></div>{dia}</div></header>
{body}<footer class="band"><div class="in">ずんだもん・四国めたんのイラストは<a href="https://zunko.jp/con_illust.html">東北ずん子・ずんだもんプロジェクトの公式素材</a>を<a href="https://zunko.jp/guideline.html">ガイドライン</a>に沿って切り抜いて使っています（SSS合同会社）。</div></footer><script>{JS}</script></body></html>'''
open('docs/zunda.html', 'w', encoding='utf8', newline='\n').write(html); print('docs/zunda.html', len(html))
