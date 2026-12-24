/* =========================================================
   MENU DE ABAS DO SITE
   A lista abaixo é gerada a partir de tools/materias.json
   (rode: python tools/menu.py). Campo "libera" = data de liberação.
   ========================================================= */
window.MATERIAS = [
  {
    "pasta": "conjuntos-aprofundamento",
    "aba": "Conjuntos",
    "titulo": "Conjuntos",
    "nivel": "Aprofundamento",
    "desc": "Conjunto das partes, álgebra de conjuntos, inclusão-exclusão, limites da interseção e três conjuntos.",
    "bancas": "ITA · Escola Naval · EFOMM · EPCAR · EsPCEx",
    "questoes": 9,
    "chave": "conj-aprof-respostas",
    "grupo": "Conjuntos e funções"
  },
  {
    "pasta": "inicio-funcoes-aprofundamento",
    "aba": "Funções",
    "titulo": "Início de Funções",
    "nivel": "Aprofundamento",
    "desc": "Leitura de gráficos, domínio, função afim em problemas, equações funcionais e recorrências periódicas.",
    "bancas": "AFA · EsPCEx · EFOMM · EPCAR",
    "questoes": 10,
    "chave": "ini-aprof-respostas",
    "grupo": "Conjuntos e funções"
  },
  {
    "pasta": "composta-aprofundamento",
    "aba": "Composta",
    "titulo": "Função Composta",
    "nivel": "Aprofundamento",
    "desc": "Achar f a partir de f(ax + b), ordem da composição, tabelas, gráficos, f(f(x)) = k e ciclos.",
    "bancas": "AFA · EFOMM · treino",
    "questoes": 8,
    "chave": "comp-aprof-respostas",
    "grupo": "Conjuntos e funções"
  },
  {
    "pasta": "dominio-aprofundamento",
    "aba": "Domínio",
    "titulo": "Domínio, Contradomínio e Imagem",
    "nivel": "Aprofundamento",
    "desc": "Domínio com raízes e frações, domínio de composta, imagem de homográfica, leitura de gráficos e transformações.",
    "bancas": "Escola Naval · treino",
    "questoes": 9,
    "chave": "dom-aprof-respostas",
    "grupo": "Conjuntos e funções"
  },
  {
    "pasta": "injetora-aprofundamento",
    "aba": "Injetora",
    "titulo": "Injetora, Sobrejetora e Bijetora",
    "nivel": "Aprofundamento",
    "desc": "Classificar funções por tabela e gráfico, restrições bijetoras, contagem e funções por partes.",
    "bancas": "EsPCEx · treino",
    "questoes": 9,
    "chave": "inj-aprof-respostas",
    "grupo": "Conjuntos e funções"
  },
  {
    "pasta": "inversa-aprofundamento",
    "aba": "Inversa",
    "titulo": "Função Inversa",
    "nivel": "Aprofundamento",
    "desc": "f⁻¹(b) sem a fórmula, inversa de composta, gráfico espelhado em y = x, domínio e imagem trocados.",
    "bancas": "treino",
    "questoes": 9,
    "chave": "inv-aprof-respostas",
    "grupo": "Conjuntos e funções"
  },
  {
    "pasta": "modular-aprofundamento",
    "aba": "Modular",
    "titulo": "Função Modular",
    "nivel": "Aprofundamento",
    "desc": "Módulo como distância, equações e inequações com vários módulos, imagem, área e gráficos de f(|x|) e |f(x)|.",
    "bancas": "EsPCEx · treino",
    "questoes": 9,
    "chave": "mod-aprof-respostas",
    "grupo": "Funções e inequações"
  },
  {
    "pasta": "inequacoes-aprofundamento",
    "aba": "Inequações",
    "titulo": "Inequações",
    "nivel": "Aprofundamento",
    "desc": "1º grau com parâmetro, inequações-quociente, quadro de sinais e leitura de gráficos.",
    "bancas": "CN · IME · EFOMM · EsPCEx · AFA",
    "questoes": 8,
    "chave": "ineq-aprof-respostas",
    "grupo": "Funções e inequações"
  },
  {
    "pasta": "quadratica-aprofundamento",
    "aba": "Quadrática",
    "titulo": "Função Quadrática",
    "nivel": "Aprofundamento",
    "desc": "Sinais dos coeficientes, vértice, imagem em intervalo, posição das raízes, reta × parábola e função por partes.",
    "bancas": "EEAR · AFA · CN · EN · EsPCEx",
    "questoes": 10,
    "chave": "quad-aprof-respostas",
    "grupo": "Funções e inequações"
  },
  {
    "pasta": "exponencial-aprofundamento",
    "aba": "Exponencial",
    "titulo": "Função Exponencial",
    "nivel": "Aprofundamento",
    "desc": "Equações e inequações exponenciais, troca de variável, gráficos e número de soluções.",
    "bancas": "EFOMM · EEAR · AFA · treino",
    "questoes": 8,
    "chave": "exp-aprof-respostas",
    "grupo": "Exponencial e logaritmo"
  },
  {
    "pasta": "logaritmo-aprofundamento",
    "aba": "Logaritmo",
    "titulo": "Logaritmo",
    "nivel": "Aprofundamento",
    "desc": "Domínio, equações, inequações, número de algarismos e leitura de gráfico.",
    "bancas": "EsPCEx · treino",
    "questoes": 9,
    "chave": "log-aprof-respostas",
    "grupo": "Exponencial e logaritmo"
  },
  {
    "pasta": "pa-aprofundamento",
    "aba": "PA",
    "titulo": "Progressão Aritmética",
    "nivel": "Aprofundamento",
    "desc": "Termo do meio, soma de PA, polígonos, contagem de múltiplos, soma máxima e PA de 2ª ordem.",
    "bancas": "EFOMM · EsPCEx · AFA · ITA · IME",
    "questoes": 10,
    "chave": "pa-aprof-respostas",
    "grupo": "Progressões"
  },
  {
    "pasta": "revisao-aprofundada",
    "aba": "Revisão",
    "titulo": "Revisão Aprofundada",
    "nivel": "Revisão",
    "desc": "Afim, conjuntos, exponencial, logaritmo, PA, quadrática, modular e inversa em questões da EsPCEx e da AFA.",
    "bancas": "EsPCEx · AFA",
    "questoes": 10,
    "chave": "rev-aprof-respostas",
    "grupo": "Revisão"
  },
  {
    "pasta": "pg-aprofundamento",
    "aba": "PG",
    "titulo": "Progressão Geométrica",
    "nivel": "Aprofundamento",
    "desc": "Recorrências, log de PG, produto, somas em blocos, equidistantes e uma questão extra com (q + 1/q)².",
    "bancas": "AFA · EFOMM · EN · ITA",
    "questoes": 11,
    "chave": "pg-aprof-respostas",
    "grupo": "Progressões"
  },
  {
    "pasta": "ponto-reta-aprofundamento",
    "aba": "Ponto e Reta",
    "titulo": "Ponto e Reta",
    "nivel": "Aprofundamento",
    "desc": "Primeiro contato com geometria analítica: inclinação, paralelas e perpendiculares, distâncias, mediatriz, bissetrizes e reflexão, tudo com figura.",
    "bancas": "EsPCEx · AFA · ITA · EsFCEx",
    "questoes": 10,
    "chave": "pr-aprof-respostas",
    "grupo": "Geometria analítica"
  },
  {
    "pasta": "circunferencia-aprofundamento",
    "aba": "Circunferência",
    "titulo": "Circunferência",
    "nivel": "Aprofundamento",
    "desc": "Centro e raio, completar quadrados, corda, ponto médio, interseção de circunferências e regiões, tudo com figura.",
    "bancas": "ESA · EsPCEx · AFA · ITA",
    "questoes": 8,
    "chave": "circ-aprof-respostas",
    "grupo": "Geometria analítica"
  },
  {
    "pasta": "polinomios-aprofundamento",
    "aba": "Polinômios",
    "titulo": "Polinômios",
    "nivel": "Aprofundamento",
    "desc": "Soma dos coeficientes, Girard, raiz dupla, raízes em PA e simétricas, teorema do resto e soma que cancela.",
    "bancas": "ESA · EsPCEx · AFA · EFOMM · EN · IME",
    "questoes": 9,
    "chave": "pol-aprof-respostas",
    "grupo": "Polinômios"
  }
];

/* bloqueio por data: true enquanto a matéria ainda não foi liberada */
window.bloqueada = function (m) { return !!m.libera && Date.now() < new Date(m.libera).getTime(); };
window.contagem = function (ms) {
  var s = Math.max(0, Math.floor(ms / 1000)), d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600),
      mi = Math.floor(s % 3600 / 60), se = s % 60, p = function (n) { return (n < 10 ? '0' : '') + n; };
  return { d: d, h: p(h), m: p(mi), s: p(se), curto: (d ? d + 'd ' : '') + p(h) + 'h ' + p(mi) + 'min' };
};
window.dataLibera = function (m) {
  var dias = ['domingo', 'segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado'];
  var t = new Date(new Date(m.libera).getTime() - 3 * 3600e3);            // em horário de Brasília
  var dd = ('0' + t.getUTCDate()).slice(-2), mm = ('0' + (t.getUTCMonth() + 1)).slice(-2);
  return dias[t.getUTCDay()] + ', ' + dd + '/' + mm + ', às ' + t.getUTCHours() + 'h';
};

(function () {
  var me = document.currentScript;
  var root = me.src.replace(/assets\/menu\.js.*$/, '');      // raiz do site
  var here = location.href.replace(/[#?].*$/, '').replace(/index\.html$/, '');

  var css = ''
  + '.tabs{position:relative;z-index:50;background:#0d0d0d;border-bottom:1px solid #2a2a2a;font-family:"Barlow Condensed","Arial Narrow",sans-serif}'
  + '.tabs .bar{max-width:1100px;margin:0 auto;display:flex;align-items:stretch;gap:6px;'
  + 'padding:0 max(8px,env(safe-area-inset-right)) 0 max(8px,env(safe-area-inset-left))}'
  + '.tabs .sc{position:relative;flex:1 1 auto;min-width:0;display:flex}'
  + '.tabs .in{flex:1;display:flex;align-items:stretch;gap:2px;overflow-x:auto;scrollbar-width:none;scroll-behavior:smooth;overscroll-behavior-x:contain}'
  + '.tabs .in::-webkit-scrollbar{display:none}'
  + '.tabs .in a{flex:0 0 auto;display:flex;align-items:center;gap:6px;padding:0 13px;min-height:46px;color:#bfb69f;text-decoration:none;'
  + 'font-weight:600;font-size:15px;letter-spacing:1px;text-transform:uppercase;border-bottom:3px solid transparent;white-space:nowrap;transition:color .15s,border-color .15s}'
  + '.tabs .in a:hover{color:#fff}'
  + '.tabs .in a.on{color:#e8c874;border-bottom-color:#c9a24a;background:rgba(232,200,116,.07)}'
  + '.tabs .dot{width:7px;height:7px;background:#3fb47c;display:none;flex:0 0 auto}'
  + '.tabs .done .dot{display:inline-block}'
  + '.tabs .lk{font-size:12px}'
  /* fades e setas: aparecem só quando há mais abas escondidas daquele lado */
  + '.tabs .fd{position:absolute;top:0;bottom:0;width:56px;display:flex;align-items:center;pointer-events:none;opacity:0;transition:opacity .15s;z-index:2}'
  + '.tabs .fd.l{left:0;background:linear-gradient(90deg,#0d0d0d 45%,rgba(13,13,13,0));justify-content:flex-start}'
  + '.tabs .fd.r{right:0;background:linear-gradient(270deg,#0d0d0d 45%,rgba(13,13,13,0));justify-content:flex-end}'
  + '.tabs .fd.vis{opacity:1}'
  + '.tabs .fd button{pointer-events:auto;width:30px;height:30px;border:1px solid #444;background:#151515;color:#e8c874;font-size:18px;line-height:1;cursor:pointer;display:none}'
  + '.tabs .fd.vis button{display:block}'
  + '@media (hover:none){.tabs .fd button{display:none!important}.tabs .fd{width:34px}}'
  + '.tabs .bt{flex:0 0 auto;align-self:center;height:36px;border:1px solid #444;border-radius:0;background:transparent;color:#e8c874;cursor:pointer;'
  + 'font-family:inherit;font-weight:700;font-size:15px;letter-spacing:1px;text-transform:uppercase;display:flex;align-items:center;gap:7px;padding:0 11px}'
  + '.tabs .bt:hover,.tabs .bt[aria-expanded=true]{border-color:#c9a24a;background:rgba(232,200,116,.08)}'
  + '.tabs .bt.th{width:36px;justify-content:center;padding:0;font-size:17px}'
  + '.tabs .bt .ic{font-size:18px;line-height:1}'
  + '@media (max-width:520px){.tabs .bt .tx{display:none}.tabs .bt.mn{width:36px;justify-content:center;padding:0}}'
  + '.tabs :focus-visible{outline:3px solid #c9a24a;outline-offset:-3px}'
  /* painel com todas as matérias */
  + '.tabs .pn{position:absolute;left:0;right:0;top:100%;background:#121212;border-bottom:2px solid #c9a24a;box-shadow:0 18px 40px rgba(0,0,0,.55);'
  + 'max-height:calc(100vh - 60px);overflow-y:auto;overscroll-behavior:contain}'
  + '.tabs .pn[hidden]{display:none}'
  + '.tabs .pn .wr{max-width:1100px;margin:0 auto;padding:16px max(14px,env(safe-area-inset-left)) 20px;font-family:Barlow,system-ui,sans-serif}'
  + '.tabs .pn .top{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:6px}'
  + '.tabs .pn .top a{color:#e8c874;font-weight:700;text-decoration:none;font-size:14px}'
  + '.tabs .pn .top a:hover{text-decoration:underline}'
  + '.tabs .pn .x{border:1px solid #444;background:transparent;color:#bfb69f;width:34px;height:34px;font-size:18px;cursor:pointer}'
  + '.tabs .pn .gs{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:6px 22px}'
  + '.tabs .pn h3{grid-column:1/-1;margin:14px 0 2px;font-family:"Barlow Condensed",sans-serif;font-size:13px;letter-spacing:1.6px;text-transform:uppercase;color:#8d8570;font-weight:700;border-bottom:1px solid #2a2a2a;padding-bottom:4px}'
  + '.tabs .pn .it{display:flex;align-items:center;gap:10px;padding:9px 10px;color:#ece6d6;text-decoration:none;border:1px solid transparent;border-left:3px solid transparent}'
  + '.tabs .pn .it:hover{background:#1c1c1c;border-color:#2e2e2e}'
  + '.tabs .pn .it.on{border-left-color:#c9a24a;background:rgba(232,200,116,.07)}'
  + '.tabs .pn .it b{flex:1;font-weight:600;font-size:15px}'
  + '.tabs .pn .it small{font-size:12px;color:#8d8570;white-space:nowrap}'
  + '.tabs .pn .it.done small{color:#3fb47c}'
  + 'html.locked body>*:not(.tabs):not(#lock){display:none!important}'
  + '#lock{min-height:calc(100vh - 47px);display:flex;align-items:center;justify-content:center;padding:32px 18px;text-align:center;color:#fff;'
  + 'background:radial-gradient(700px 300px at 50% 0%,rgba(232,200,116,.16),transparent 70%),linear-gradient(180deg,#151410,#0d0d0d);font-family:Barlow,system-ui,sans-serif}'
  + '#lock .bx{max-width:520px}'
  + '#lock img{height:88px;width:auto;filter:drop-shadow(0 0 6px rgba(232,200,116,.3))}'
  + '#lock .ey{display:inline-block;margin-top:18px;font-size:12px;font-weight:800;letter-spacing:1.6px;text-transform:uppercase;color:#000;background:#e8c874;padding:4px 11px;border-radius:2px}'
  + '#lock h1{font-family:"Barlow Condensed",sans-serif;font-weight:700;text-transform:uppercase;font-size:clamp(30px,7vw,46px);line-height:1.05;margin:12px 0 6px;letter-spacing:.6px}'
  + '#lock p{color:#d9d2c0;margin:8px 0 0}'
  + '#lock .cd{display:flex;justify-content:center;gap:10px;margin:26px 0 8px}'
  + '#lock .cd div{min-width:70px;padding:12px 6px 8px;border:1px solid rgba(232,200,116,.4);background:rgba(255,255,255,.04);border-radius:4px}'
  + '#lock .cd b{display:block;font-family:"Barlow Condensed",sans-serif;font-size:40px;line-height:1;color:#e8c874;font-variant-numeric:tabular-nums}'
  + '#lock .cd span{font-size:11px;letter-spacing:1.4px;text-transform:uppercase;color:#bfb69f}'
  + '@media (max-width:400px){#lock .cd{gap:6px}#lock .cd div{min-width:62px}#lock .cd b{font-size:32px}}'
  + '@media print{.tabs{display:none}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function feitas(m) {
    try { return Object.keys(JSON.parse(localStorage.getItem(m.chave) || '{}')).length; } catch (e) { return 0; }
  }

  var nav = document.createElement('nav');
  nav.className = 'tabs'; nav.setAttribute('aria-label', 'Matérias');
  var tabs = '<a href="' + root + '"' + (here === root ? ' class="on" aria-current="page"' : '') + '>Início</a>';
  var grupos = [], porGrupo = {};
  MATERIAS.forEach(function (m) {
    var url = root + m.pasta + '/', on = here === url, f = feitas(m), ok = f >= m.questoes, lk = bloqueada(m);
    var cls = (on ? 'on ' : '') + (ok ? 'done' : '');
    var cad = lk ? '<span class="lk" data-lk="' + m.pasta + '">🔒</span>' : '';
    tabs += '<a href="' + url + '" class="' + cls + '"' + (on ? ' aria-current="page"' : '') + '>'
      + '<span class="dot" title="lista concluída"></span>' + cad + m.aba + '</a>';
    var g = m.grupo || 'Outras';
    if (!porGrupo[g]) { porGrupo[g] = ''; grupos.push(g); }
    var st = lk ? 'libera ' + dataLibera(m).split(',').slice(0, 2).join(',') : ok ? '✓ concluída' : f ? f + '/' + m.questoes : m.questoes + ' questões';
    porGrupo[g] += '<a class="it ' + cls + '" href="' + url + '">' + cad + '<b>' + m.titulo + '</b><small>' + st + '</small></a>';
  });
  var lista = grupos.map(function (g) { return '<h3>' + g + '</h3>' + porGrupo[g]; }).join('');
  nav.innerHTML = '<div class="bar">'
    + '<button type="button" class="bt mn" aria-expanded="false" aria-controls="painelMaterias" title="Todas as matérias"><span class="ic">☰</span><span class="tx">Matérias</span></button>'
    + '<div class="sc"><div class="fd l"><button type="button" aria-label="Rolar abas para a esquerda">‹</button></div>'
    + '<div class="in">' + tabs + '</div>'
    + '<div class="fd r"><button type="button" aria-label="Rolar abas para a direita">›</button></div></div>'
    + '<button type="button" class="bt th" id="themeTab" aria-label="Alternar tema claro/escuro" title="Tema claro/escuro">◐</button></div>'
    + '<div class="pn" id="painelMaterias" hidden><div class="wr"><div class="top"><a href="' + root + '">← Início · todas as listas</a>'
    + '<button type="button" class="x" aria-label="Fechar">✕</button></div><div class="gs">' + lista + '</div></div></div>';
  document.body.insertBefore(nav, document.body.firstChild);

  /* rolagem das abas: setas, fades e roda do mouse */
  var faixa = nav.querySelector('.in'), fl = nav.querySelector('.fd.l'), fr = nav.querySelector('.fd.r');
  function bordas() {
    fl.classList.toggle('vis', faixa.scrollLeft > 4);
    fr.classList.toggle('vis', faixa.scrollLeft + faixa.clientWidth < faixa.scrollWidth - 4);
  }
  faixa.addEventListener('scroll', bordas, { passive: true });
  addEventListener('resize', bordas);
  fl.querySelector('button').addEventListener('click', function () { faixa.scrollLeft -= faixa.clientWidth * 0.7; });
  fr.querySelector('button').addEventListener('click', function () { faixa.scrollLeft += faixa.clientWidth * 0.7; });
  faixa.addEventListener('wheel', function (e) {
    if (Math.abs(e.deltaY) > Math.abs(e.deltaX) && faixa.scrollWidth > faixa.clientWidth) { faixa.scrollLeft += e.deltaY; e.preventDefault(); }
  }, { passive: false });

  /* painel “Matérias” */
  var bt = nav.querySelector('.bt.mn'), pn = nav.querySelector('.pn');
  function painel(abrir) {
    pn.hidden = !abrir; bt.setAttribute('aria-expanded', abrir);
    if (abrir) { var a = pn.querySelector('.it.on') || pn.querySelector('.it'); if (a) a.focus({ preventScroll: true }); }
  }
  bt.addEventListener('click', function () { painel(pn.hidden); });
  pn.querySelector('.x').addEventListener('click', function () { painel(false); bt.focus(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pn.hidden) { painel(false); bt.focus(); } });
  document.addEventListener('click', function (e) { if (!pn.hidden && !nav.contains(e.target)) painel(false); });

  /* matéria bloqueada: esconde o conteúdo e mostra a contagem até a liberação */
  var atual = MATERIAS.filter(function (m) { return here === root + m.pasta + '/'; })[0];
  if (atual && bloqueada(atual)) {
    document.documentElement.classList.add('locked');
    var lk = document.createElement('section'); lk.id = 'lock';
    lk.innerHTML = '<div class="bx"><img src="' + root + 'assets/logo.png" alt="Você Sargento"><br>'
      + '<span class="ey">🔒 Gabarito bloqueado</span><h1>' + atual.titulo + '</h1>'
      + '<p>Este gabarito será liberado <b>' + dataLibera(atual) + '</b> (horário de Brasília), depois da aula.</p>'
      + '<div class="cd" aria-live="polite"><div><b id="cdD">0</b><span>dias</span></div><div><b id="cdH">00</b><span>horas</span></div>'
      + '<div><b id="cdM">00</b><span>min</span></div><div><b id="cdS">00</b><span>seg</span></div></div>'
      + '<p>Até lá, resolva a lista no papel. Quando liberar, esta página abre sozinha.</p></div>';
    nav.after(lk);
    var alvo = new Date(atual.libera).getTime();
    var tick = function () {
      var c = contagem(alvo - Date.now());
      document.getElementById('cdD').textContent = c.d; document.getElementById('cdH').textContent = c.h;
      document.getElementById('cdM').textContent = c.m; document.getElementById('cdS').textContent = c.s;
      if (Date.now() >= alvo) {
        clearInterval(iv); lk.remove(); document.documentElement.classList.remove('locked');
        nav.querySelectorAll('[data-lk="' + atual.pasta + '"]').forEach(function (i) { i.remove(); });
      }
    };
    var iv = setInterval(tick, 1000); tick();
  }

  /* deixa a aba atual visível no celular */
  var on = faixa.querySelector('a.on');
  if (on) { faixa.style.scrollBehavior = 'auto'; faixa.scrollLeft = on.offsetLeft - (faixa.clientWidth - on.offsetWidth) / 2; faixa.style.scrollBehavior = ''; }
  bordas();

  /* tema claro/escuro (vale para o site todo) */
  nav.querySelector('#themeTab').addEventListener('click', function () {
    var r = document.documentElement;
    var dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    r.dataset.theme = dark ? 'light' : 'dark';
    try { localStorage.setItem('gab-theme', r.dataset.theme); } catch (e) {}
  });
})();
