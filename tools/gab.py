"""Gerador dos gabaritos comentados.

Uso:  python tools/gab.py tools/conteudo/<materia>.py
Cada arquivo de conteúdo define as variáveis lidas em build().
O molde visual é tools/molde.html (cópia fixa da página de PG antes da questão extra).
"""
import sys, re, os, json, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'tools', 'molde.html')

# ---------------- helpers de escrita ----------------
def fr(a, b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def sub(x): return f'<sub>{x}</sub>'
def sup(x): return f'<sup>{x}</sup>'
def raiz(x): return f'√<span style="text-decoration:overline">{x}</span>'
def lvl(n): return '<span class="lvl">' + ''.join('<i class="on"></i>' if i < n else '<i></i>' for i in range(5)) + '</span>'

def table(rows):
    out = '<div class="scroll"><table class="t">'
    for i, r in enumerate(rows):
        tag = 'th' if i == 0 else 'td'
        out += '<tr>' + ''.join(f'<{tag}>{c}</{tag}>' for c in r) + '</tr>'
    return out + '</table></div>'

def svgbox(id_, w, h, label, scroll=True):
    svg = f'<svg viewBox="0 0 {w} {h}" width="{w}" id="{id_}" role="img" aria-label="{label}"></svg>'
    if scroll and w > 420:
        return f'<div class="scroll">{svg}</div><p class="swipe">arraste para o lado →</p>'
    return f'<figure style="margin:10px 0;text-align:center">{svg}</figure>'

def img(src, alt, w=420):
    return f'<img class="figimg" src="{src}" alt="{alt}" loading="lazy" style="max-width:min(100%,{w}px)">'

def tool(h, f, p, ex):
    return f'  <div class="tool"><h4>{h}</h4><span class="f">{f}</span><p>{p}</p><p class="exm"><b>Ex.:</b> {ex}</p></div>'

def art(n, ans, title, src, lv, enun, opts, pede, ideia, exemplo, passos, extra, resp, trap, bizu, fig=''):
    srcspan = f'<span class="src">{src}</span>' if src else ''
    alts = '<ul class="alts">' + ''.join(
        f'<li><button data-l="{l}"><span class="l">{l}</span><span class="tx">{t}</span></button></li>' for l, t in opts) + '</ul>'
    steps = ''.join(f'\n        <li>{p}</li>' for p in passos)
    figure = f'<div class="fig">{fig}</div>' if fig else ''
    if fig and '{FIG}' in enun:
        enun, figure = enun.replace('{FIG}', figure), ''
    return f'''<!-- ============ {n} ============ -->
<article class="ex" id="ex{n}" data-ans="{ans}">
  <header><span class="num">{n}</span><h3>{title}</h3>{srcspan}{lvl(lv)}</header>
  <div class="card">
    <div class="enun">{enun}{figure}</div>
    {alts}
    <div class="fb"></div>
    <details class="gab"><summary>Gabarito</summary><div class="gb">
      <h5>O que pede</h5>
      <p>{pede}</p>
      <div class="box idea"><b>Ideia:</b> {ideia}</div>
      <div class="box exm"><b>Exemplo menor:</b> {exemplo}</div>
      <h5>Passo a passo</h5>
      <ol class="steps">{steps}
      </ol>
      {extra}
      <div class="box ans">Resposta: <span class="big">{resp}</span></div>
      <div class="box trap"><b>Onde erram:</b> {trap}</div>
      <div class="box bizu"><b>Bizu:</b> {bizu}</div>
    </div></details>
  </div>
</article>
'''

# helper JS comum para gráficos de funções (fica disponível como plot(...) nos scripts)
PLOT_JS = r'''
/* plot(svg, {xmin,xmax,ymin,ymax}, [ {f, cor, w, dash} ], extras) — desenha eixos e curvas */
function plot(s,o,curvas,pontos){const W=+s.getAttribute('viewBox').split(' ')[2],H=+s.getAttribute('viewBox').split(' ')[3],P=28;
  const X=x=>P+(x-o.xmin)/(o.xmax-o.xmin)*(W-2*P),Y=y=>H-P-(y-o.ymin)/(o.ymax-o.ymin)*(H-2*P);
  for(let x=Math.ceil(o.xmin);x<=o.xmax;x++)el('line',{x1:X(x),y1:Y(o.ymin),x2:X(x),y2:Y(o.ymax),stroke:'#eadfc6','stroke-width':1},s);
  for(let y=Math.ceil(o.ymin);y<=o.ymax;y++)el('line',{x1:X(o.xmin),y1:Y(y),x2:X(o.xmax),y2:Y(y),stroke:'#eadfc6','stroke-width':1},s);
  el('line',{x1:X(o.xmin),y1:Y(0),x2:X(o.xmax),y2:Y(0),stroke:'#0d0d0d','stroke-width':1.5},s);
  el('line',{x1:X(0),y1:Y(o.ymin),x2:X(0),y2:Y(o.ymax),stroke:'#0d0d0d','stroke-width':1.5},s);
  el('text',{x:X(o.xmax)-4,y:Y(0)-6,'text-anchor':'end','font-size':12,fill:'#6b6b6b'},s,'x');
  el('text',{x:X(0)+6,y:Y(o.ymax)+12,'font-size':12,fill:'#6b6b6b'},s,'y');
  (o.ticks||[]).forEach(([x,t])=>el('text',{x:X(x),y:Y(0)+15,'text-anchor':'middle','font-size':11,fill:'#6b6b6b'},s,t));
  (o.yticks||[]).forEach(([y,t])=>el('text',{x:X(0)-5,y:Y(y)+4,'text-anchor':'end','font-size':11,fill:'#6b6b6b'},s,t));
  const cid='clip'+s.id;const cp=el('clipPath',{id:cid},el('defs',{},s));el('rect',{x:X(o.xmin),y:Y(o.ymax),width:X(o.xmax)-X(o.xmin),height:Y(o.ymin)-Y(o.ymax)},cp);
  curvas.forEach(c=>{let d='',pen=false;const a=c.de!=null?c.de:o.xmin,b=c.ate!=null?c.ate:o.xmax,N=600,R=(o.ymax-o.ymin)*3;
    for(let i=0;i<=N;i++){const x=a+(b-a)*i/N,y=c.f(x);if(!isFinite(y)||y<o.ymin-R||y>o.ymax+R){pen=false;continue;}
      d+=(pen?'L':'M')+X(x).toFixed(1)+' '+Y(y).toFixed(1);pen=true;}
    el('path',{d:d,fill:'none',stroke:c.cor||'#a67c1f','stroke-width':c.w||2.5,'stroke-dasharray':c.dash||'none','clip-path':'url(#'+cid+')'},s);
    if(c.rot)el('text',{x:X(c.rot[0]),y:Y(c.rot[1]),'font-size':12,'font-weight':700,fill:c.cor||'#a67c1f','paint-order':'stroke',stroke:'#fffdf8','stroke-width':4},s,c.rot[2]);});
  (pontos||[]).forEach(p=>{el('circle',{cx:X(p[0]),cy:Y(p[1]),r:4.5,fill:p[3]||'#0d0d0d',stroke:'#fff','stroke-width':1.5},s);
    if(p[2])el('text',{x:X(p[0])+7,y:Y(p[1])-7,'font-size':12,'font-weight':700,'paint-order':'stroke',stroke:'#fffdf8','stroke-width':4},s,p[2]);});
  return {X,Y};}
'''

# ---------------- montagem ----------------
def build(c):
    s = open(TEMPLATE, encoding='utf-8').read()

    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, (s.count(a), a[:80])
        s = s.replace(a, b)

    def cut(start, end, new):
        nonlocal s
        i = s.index(start); j = s.index(end, i)
        s = s[:i] + new + s[j:]

    rep('<title>PG – Aprofundamento · Gabarito comentado</title>', f'<title>{c.PAGE_TITLE}</title>')
    rep('.enun .fig{text-align:center;margin:12px 0}', '.enun .fig{text-align:center;margin:12px 0}\n.figimg{height:auto;background:#fff;padding:8px;border:1px solid var(--line);border-radius:4px}')
    s = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{c.DESC}">', s)
    s = re.sub(r'<meta property="og:title"[^>]*>', f'<meta property="og:title" content="{c.PAGE_TITLE}">', s)
    s = re.sub(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{c.DESC}">', s)
    rep('<h1>Progressão Geométrica</h1>', f'<h1>{c.TITULO}</h1>')
    rep('<li><b>10</b> questões</li>', f'<li><b>{len(c.ARTS)}</b> questões</li>')
    rep('<li>AFA · EFOMM · EN · ITA</li>', f'<li>{c.BANCAS}</li>')
    rep("const KEY='pg-aprof-respostas'", f"const KEY='{c.KEY}'")
    rep('A lista é uma <b>escada</b>: começa com o que a ESA cobra e vai subindo até ITA.',
        'As barrinhas ao lado de cada questão mostram a dificuldade (1 a 5). Se quiser ir em ordem de dificuldade, comece pelas de 1 e 2 barrinhas.')
    rep('<span id="sc">0</span> / 10', f'<span id="sc">0</span> / {len(c.ARTS)}')
    rep('Gabaritou! 10/10.', f'Gabaritou! {len(c.ARTS)}/{len(c.ARTS)}.')
    rep('explicar a questão 10', f'explicar a questão {len(c.ARTS)}')

    # menu de questões
    links = ''.join(f'<a href="#ex{i}">{i}</a>' for i in range(1, len(c.ARTS) + 1))
    cut('<a href="#ex1">1</a>', '<a class="wide" href="#resumo">', links + '\n    ')

    lad = '<div class="ladder">\n' + '\n'.join(
        f'  <a class="step" href="#ex{n}"><span class="n">{n}</span><span><b>{t}</b><small>{sm}</small></span>{lvl(l)}</a>'
        for n, t, sm, l in c.LADDER) + '\n</div>\n\n'
    cut('<div class="ladder">', '<h2 class="sec" id="kit">', lad)

    rep('<h2 class="sec" id="kit">Kit PG (o que a lista usa)</h2>', f'<h2 class="sec" id="kit">Kit {c.CURTO} (o que a lista usa)</h2>')
    rep('<a class="wide" href="#kit">Kit PG</a>', f'<a class="wide" href="#kit">Kit {c.CURTO}</a>')
    cut('<div class="tools">', '<h2 class="sec">Placar</h2>', '<div class="tools">\n' + '\n'.join(c.KIT) + '\n</div>\n\n')

    cut('<!-- ============ 1 ============ -->', '<h2 class="sec" id="resumo">', '\n'.join(c.ARTS) + '\n')

    rows = ''.join(f'\n  <tr><td>{a}</td><td>{b}</td><td>{d}</td></tr>' for a, b, d in c.RESUMO)
    cut('<table class="t resumo">', '</table>', '<table class="t resumo">\n  <tr><th>#</th><th>Resp.</th><th>Ideia que fica</th></tr>' + rows + '\n')

    s = re.sub(r'<footer>.*?</footer>', f'<footer>Mentoria Você Sargento · Matemática · {c.TITULO} – Aprofundamento<br>{c.RODAPE}</footer>', s, flags=re.S)

    i = s.index('/* Q6 blocos */'); j = s.index('})();\n</script>')
    s = s[:i] + PLOT_JS + getattr(c, 'SCRIPT', '') + '\n' + s[j:]

    # conferência: gabarito do resumo bate com data-ans
    ans = re.findall(r'data-ans="([a-e])"', s)
    assert [a.upper() for a in ans] == [r[1][0] for r in c.RESUMO], (ans, [r[1] for r in c.RESUMO])

    out = os.path.join(ROOT, c.PASTA, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print('ok', out, len(s), 'respostas:', ''.join(ans).upper())

if __name__ == '__main__':
    p = sys.argv[1]
    spec = importlib.util.spec_from_file_location('conteudo', p)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    spec.loader.exec_module(m)
    build(m)
