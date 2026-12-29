"""ずんだもんページの共通部品（ne555-class-d-amp の zunda.py から）。イラストは東北ずん子・ずんだもんプロジェクトの公式素材。"""
from html import escape

CSS = r'''
:root{color-scheme:light dark;
--bg:light-dark(#ffffff,#0f1a0c);--ink:light-dark(#1c2418,#eaf3e4);--sub:light-dark(#56604f,#a9b8a0);
--z:light-dark(#8bc34a,#7cb342);--zd:light-dark(#3f6d1c,#b5e08a);--zp:light-dark(#eef7e2,#18280f);
--acc:#e8476b;--line:light-dark(#d7e3cc,#2c4020);--card:light-dark(#ffffff,#142210);
--s1:light-dark(#257de0,#338ced);--s2:light-dark(#f47230,#e76624);--s3:light-dark(#00b894,#00a383)}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:24px}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.75 "M PLUS Rounded 1c","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif;overflow-x:clip}
.band{padding-block:clamp(28px,4vw,60px);padding-left:max(5vw,16px);padding-right:max(5vw,16px)}
.in{max-width:1180px;margin:0 auto}
h1{font-size:clamp(30px,4.6vw,48px);line-height:1.15;margin:0 0 .4em;font-weight:800;text-wrap:balance}
h2{font-size:clamp(23px,3vw,32px);line-height:1.25;margin:0 0 .6em;font-weight:800;text-wrap:balance}
h3{font-size:19px;margin:1.2em 0 .3em}
p{margin:.5em 0}
a{color:var(--zd)}
code{font-family:ui-monospace,Consolas,monospace;font-size:.92em;background:var(--zp);padding:1px 5px;border-radius:5px;overflow-wrap:anywhere}
.top{display:flex;gap:6px 14px;flex-wrap:wrap;align-items:center;font-size:14px;padding:10px max(5vw,16px);background:#14200c;color:#e9f6dc}
.top a{color:#e9f6dc;text-decoration:none;padding:4px 2px;border-bottom:2px solid transparent}
.top a[aria-current]{border-bottom-color:var(--z);font-weight:700}
.top b{margin-right:6px}
.hero{background:var(--z);color:#14200c}
.hero a{color:#14200c}
.hero .in{display:grid;grid-template-columns:minmax(0,5fr) auto minmax(0,6fr);gap:clamp(16px,2.5vw,36px);align-items:center}
.figs{display:flex;align-items:flex-end;align-self:end}
.figs img{height:clamp(240px,28vw,380px);width:auto;filter:drop-shadow(0 6px 0 rgba(20,32,12,.18))}
.figs img+img{height:clamp(220px,25vw,340px);margin-left:-18px}
@media(max-width:1060px){.hero .in{grid-template-columns:minmax(0,1fr) auto}.hero .in>svg{grid-column:1/-1}}
@media(max-width:560px){.hero .in{grid-template-columns:minmax(0,1fr)}.figs{justify-content:center}.figs img{height:230px}.figs img+img{height:205px}}
.hero p.lead{font-size:18px;max-width:34em}
.nav{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.nav a{flex:none;background:#14200c;color:#e9f6dc;text-decoration:none;padding:9px 14px;border-radius:99px;font-size:14px;font-weight:700}
.nav a:focus-visible,.top a:focus-visible{outline:3px solid #fff;outline-offset:2px}
svg text{font-family:inherit}
.say{display:grid;grid-template-columns:64px minmax(0,1fr);gap:12px;margin:18px 0;align-items:start;break-inside:avoid}
.say.me{grid-template-columns:minmax(0,1fr) 64px}
.say.me .who{order:2}
.who{width:64px;text-align:center;font-size:12px;color:var(--sub);line-height:1.3}
.who img{width:56px;height:56px;display:block;margin:0 auto 2px;border-radius:50%;border:2px solid var(--z)}
.say.me .who img{border-color:#e87fb0}
.bub{background:var(--zp);border-radius:18px;padding:12px 16px;max-width:46em}
.say.me .bub{background:light-dark(#f1f1ee,#1f241c);justify-self:end}
.bub b{color:var(--zd)}
.alt{background:var(--zp)}
.alt .bub{background:var(--card)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(18px,3vw,40px);align-items:start}
.two:has(>figure .sch){grid-template-columns:minmax(0,1fr)}
@media(max-width:820px){.two{grid-template-columns:minmax(0,1fr)}}
.panel{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;break-inside:avoid}
.alt .panel{border-color:transparent}
label,.lab{font-weight:700;font-size:14px;display:block;margin-top:8px}
input[type=range]{width:100%;accent-color:var(--zd);min-height:32px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}
button{font:inherit;font-size:14px;font-weight:700;min-height:40px;padding:6px 14px;border-radius:99px;border:2px solid var(--z);background:var(--bg);color:var(--ink);cursor:pointer}
button[aria-pressed=true]{background:var(--z);color:#14200c}
button:focus-visible,input:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.row{display:grid;grid-template-columns:9em minmax(0,1fr) 5.5em;gap:8px;align-items:center;font-size:14px;margin:5px 0}
.bar{height:16px;background:light-dark(#edf1e8,#1c2a15);border-radius:6px;overflow:hidden}
.bar span{display:block;height:100%;background:var(--z);border-radius:6px}
.num{text-align:right;font-variant-numeric:tabular-nums}
.small{font-size:13.5px;color:var(--sub)}
.big{font-size:clamp(32px,4.6vw,48px);font-weight:800;line-height:1;color:var(--zd);font-variant-numeric:tabular-nums}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin:18px 0}
.stats div{padding:14px 0;border-top:3px solid var(--z)}
.stats div.bad{border-top-color:var(--acc)}
.readout{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;margin-top:10px}
.readout div{font-size:13px;color:var(--sub)}
.readout b{display:block;font-size:22px;color:var(--ink);font-variant-numeric:tabular-nums}
.msg{margin-top:8px;padding:10px 14px;border-radius:12px;background:var(--zp);font-size:14.5px}
.msg.bad{background:light-dark(#fde8ec,#3a1820)}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:14px}
.steps>div{background:var(--card);border-radius:16px;padding:16px;border:1px solid var(--line);break-inside:avoid}
.steps b.t{display:block;font-size:18px;margin-bottom:4px}
.paper{background:#fff;border-radius:14px;padding:10px;border:1px solid var(--line)}
.paper svg,.chart svg{display:block;width:100%;height:auto}
.chart{background:#fff;border-radius:14px;padding:6px;border:1px solid var(--line)}
.scroll{overflow-x:auto}
.paper.scroll svg.sch{min-width:760px}
figure{margin:14px 0;break-inside:avoid}
figcaption{font-size:13.5px;color:var(--sub);margin-top:6px}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:13.5px;margin:8px 0}
.legend span::before{content:"";display:inline-block;width:18px;height:3px;border-radius:2px;background:var(--c);vertical-align:middle;margin-right:6px}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}
th:first-child,td:first-child{text-align:left;white-space:normal}
th{font-size:13px;color:var(--sub);font-weight:700}
.hl{color:var(--acc);font-weight:800}
ul.lim{padding-left:1.2em}ul.lim li{margin:.4em 0}
footer{font-size:13.5px;color:var(--sub)}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media print{
 @page{size:A4;margin:12mm}
 :root{color-scheme:light}
 body{font-size:11.5pt}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .top,.nav{display:none}
 .band{padding:14px 0}
 .hero .in{grid-template-columns:minmax(0,1fr) auto}.hero .in>svg{grid-column:1/-1;max-height:80mm}
 .figs img{height:60mm}.figs img+img{height:54mm}
 .two:not(:has(>figure .sch)){grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
 .paper.scroll svg.sch{min-width:0}
 .scroll{overflow:visible}
 svg{max-height:170mm}
 h2{break-after:avoid}
 input[type=range],.chips{display:none}
}
'''

ZUN = '<div class="say"><div class="who"><img src="img/zun_face.webp" alt="" width="56" height="56">ずんだもん</div><div class="bub">{}</div></div>'
MET = '<div class="say me"><div class="bub">{}</div><div class="who"><img src="img/metan_face.webp" alt="" width="56" height="56">めたん</div></div>'
def talk(*lines):
    """lines: ('z', text) / ('m', text)"""
    return '\n'.join((ZUN if who == 'z' else MET).format(t) for who, t in lines)


def chain(boxes, aria, note=''):
    """Hero block diagram: a row of rounded boxes with arrows, in two rows if long."""
    n = len(boxes)
    per = (n + 1) // 2 if n > 4 else n
    rows = [boxes[:per], boxes[per:]] if n > per else [boxes]
    W, bw, bh, gap = 560, 0, 70, 30
    bw = (W - 40 - gap * (per - 1)) / per
    H = 40 + len(rows) * (bh + 54) + (24 if note else 0)
    o = [f'<svg viewBox="0 0 {W} {H:.0f}" role="img" aria-label="{escape(aria)}" xmlns="http://www.w3.org/2000/svg">',
         f'<rect width="{W}" height="{H:.0f}" rx="22" fill="#e9f6dc"/>']
    pts = []
    for r, row in enumerate(rows):
        y = 30 + r * (bh + 54)
        for i, (t1, t2, hot) in enumerate(row):
            x = 20 + i * (bw + gap) if r == 0 else W - 20 - bw - i * (bw + gap)
            fill = '#ffffff' if not hot else '#14200c'
            ink = '#14200c' if not hot else '#e9f6dc'
            o.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{bh}" rx="14" fill="{fill}" stroke="#14200c" stroke-width="3"/>')
            o.append(f'<text x="{x + bw / 2:.1f}" y="{y + 30}" text-anchor="middle" font-size="16" font-weight="800" fill="{ink}">{escape(t1)}</text>')
            o.append(f'<text x="{x + bw / 2:.1f}" y="{y + 52}" text-anchor="middle" font-size="12.5" fill="{ink}">{escape(t2)}</text>')
            pts.append((x, y, r))
    for k in range(len(pts) - 1):
        x, y, r = pts[k]
        x2, y2, r2 = pts[k + 1]
        if r == r2 and r == 0:
            o.append(f'<path d="M{x + bw + 4:.1f} {y + bh / 2} H{x2 - 6:.1f}" stroke="#14200c" stroke-width="3" marker-end="url(#ah)"/>')
        elif r == r2:
            o.append(f'<path d="M{x - 4:.1f} {y + bh / 2} H{x2 + bw + 6:.1f}" stroke="#14200c" stroke-width="3" marker-end="url(#ah)"/>')
        else:
            o.append(f'<path d="M{x + bw / 2:.1f} {y + bh + 4} V{y2 - 6}" stroke="#14200c" stroke-width="3" marker-end="url(#ah)"/>')
    o.insert(2, '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#14200c"/></marker></defs>')
    if note:
        o.append(f'<text x="{W / 2}" y="{H - 16:.0f}" text-anchor="middle" font-size="14" font-weight="700" fill="#14200c">{escape(note)}</text>')
    o.append('</svg>')
    return '\n'.join(o)



def sec(id_, h2, inner, alt=False):
    return f'<section class="band{" alt" if alt else ""}" id="{id_}"><div class="in"><h2>{h2}</h2>{inner}</div></section>'
