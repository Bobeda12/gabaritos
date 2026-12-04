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
    "chave": "conj-aprof-respostas"
  },
  {
    "pasta": "inicio-funcoes-aprofundamento",
    "aba": "Funções",
    "titulo": "Início de Funções",
    "nivel": "Aprofundamento",
    "desc": "Leitura de gráficos, domínio, função afim em problemas, equações funcionais e recorrências periódicas.",
    "bancas": "AFA · EsPCEx · EFOMM · EPCAR",
    "questoes": 10,
    "chave": "ini-aprof-respostas"
  },
  {
    "pasta": "composta-aprofundamento",
    "aba": "Composta",
    "titulo": "Função Composta",
    "nivel": "Aprofundamento",
    "desc": "Achar f a partir de f(ax + b), ordem da composição, tabelas, gráficos, f(f(x)) = k e ciclos.",
    "bancas": "AFA · EFOMM · treino",
    "questoes": 8,
    "chave": "comp-aprof-respostas"
  },
  {
    "pasta": "dominio-aprofundamento",
    "aba": "Domínio",
    "titulo": "Domínio, Contradomínio e Imagem",
    "nivel": "Aprofundamento",
    "desc": "Domínio com raízes e frações, domínio de composta, imagem de homográfica, leitura de gráficos e transformações.",
    "bancas": "Escola Naval · treino",
    "questoes": 9,
    "chave": "dom-aprof-respostas"
  },
  {
    "pasta": "injetora-aprofundamento",
    "aba": "Injetora",
    "titulo": "Injetora, Sobrejetora e Bijetora",
    "nivel": "Aprofundamento",
    "desc": "Classificar funções por tabela e gráfico, restrições bijetoras, contagem e funções por partes.",
    "bancas": "EsPCEx · treino",
    "questoes": 9,
    "chave": "inj-aprof-respostas"
  },
  {
    "pasta": "inversa-aprofundamento",
    "aba": "Inversa",
    "titulo": "Função Inversa",
    "nivel": "Aprofundamento",
    "desc": "f⁻¹(b) sem a fórmula, inversa de composta, gráfico espelhado em y = x, domínio e imagem trocados.",
    "bancas": "treino",
    "questoes": 9,
    "chave": "inv-aprof-respostas"
  },
  {
    "pasta": "modular-aprofundamento",
    "aba": "Modular",
    "titulo": "Função Modular",
    "nivel": "Aprofundamento",
    "desc": "Módulo como distância, equações e inequações com vários módulos, imagem, área e gráficos de f(|x|) e |f(x)|.",
    "bancas": "EsPCEx · treino",
    "questoes": 9,
    "chave": "mod-aprof-respostas"
  },
  {
    "pasta": "inequacoes-aprofundamento",
    "aba": "Inequações",
    "titulo": "Inequações",
    "nivel": "Aprofundamento",
    "desc": "1º grau com parâmetro, inequações-quociente, quadro de sinais e leitura de gráficos.",
    "bancas": "CN · IME · EFOMM · EsPCEx · AFA",
    "questoes": 8,
    "chave": "ineq-aprof-respostas"
  },
  {
    "pasta": "quadratica-aprofundamento",
    "aba": "Quadrática",
    "titulo": "Função Quadrática",
    "nivel": "Aprofundamento",
    "desc": "Sinais dos coeficientes, vértice, imagem em intervalo, posição das raízes, reta × parábola e função por partes.",
    "bancas": "EEAR · AFA · CN · EN · EsPCEx",
    "questoes": 10,
    "chave": "quad-aprof-respostas"
  },
  {
    "pasta": "exponencial-aprofundamento",
    "aba": "Exponencial",
    "titulo": "Função Exponencial",
    "nivel": "Aprofundamento",
    "desc": "Equações e inequações exponenciais, troca de variável, gráficos e número de soluções.",
    "bancas": "EFOMM · EEAR · AFA · treino",
    "questoes": 8,
    "chave": "exp-aprof-respostas"
  },
  {
    "pasta": "logaritmo-aprofundamento",
    "aba": "Logaritmo",
    "titulo": "Logaritmo",
    "nivel": "Aprofundamento",
    "desc": "Domínio, equações, inequações, número de algarismos e leitura de gráfico.",
    "bancas": "EsPCEx · treino",
    "questoes": 9,
    "chave": "log-aprof-respostas"
  },
  {
    "pasta": "pa-aprofundamento",
    "aba": "PA",
    "titulo": "Progressão Aritmética",
    "nivel": "Aprofundamento",
    "desc": "Termo do meio, soma de PA, polígonos, contagem de múltiplos, soma máxima e PA de 2ª ordem.",
    "bancas": "EFOMM · EsPCEx · AFA · ITA · IME",
    "questoes": 10,
    "chave": "pa-aprof-respostas"
  },
  {
    "pasta": "revisao-aprofundada",
    "aba": "Revisão",
    "titulo": "Revisão Aprofundada",
    "nivel": "Revisão",
    "desc": "Afim, conjuntos, exponencial, logaritmo, PA, quadrática, modular e inversa em questões da EsPCEx e da AFA.",
    "bancas": "EsPCEx · AFA",
    "questoes": 10,
    "chave": "rev-aprof-respostas"
  },
  {
    "pasta": "pg-aprofundamento",
    "aba": "PG",
    "titulo": "Progressão Geométrica",
    "nivel": "Aprofundamento",
    "desc": "Recorrências, log de PG, produto, somas em blocos e equidistantes.",
    "bancas": "AFA · EFOMM · EN · ITA",
    "questoes": 10,
    "chave": "pg-aprof-respostas",
    "libera": "2026-12-05T11:00:00-03:00"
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
  + '.tabs{background:#0d0d0d;border-bottom:1px solid #2a2a2a;font-family:"Barlow Condensed","Arial Narrow",sans-serif}'
  + '.tabs .in{max-width:1100px;margin:0 auto;display:flex;align-items:stretch;gap:2px;overflow-x:auto;scrollbar-width:none;'
  + 'padding:0 max(10px,env(safe-area-inset-right)) 0 max(10px,env(safe-area-inset-left))}'
  + '.tabs .in::-webkit-scrollbar{display:none}'
  + '.tabs a{flex:0 0 auto;display:flex;align-items:center;gap:6px;padding:0 14px;min-height:46px;color:#bfb69f;text-decoration:none;'
  + 'font-weight:600;font-size:15px;letter-spacing:1px;text-transform:uppercase;border-bottom:3px solid transparent;white-space:nowrap;transition:color .15s,border-color .15s}'
  + '.tabs a:hover{color:#fff}'
  + '.tabs a.on{color:#e8c874;border-bottom-color:#c9a24a;background:rgba(232,200,116,.07)}'
  + '.tabs a .dot{width:7px;height:7px;background:#3fb47c;display:none}'
  + '.tabs a.done .dot{display:inline-block}'
  + '.tabs .sp{flex:1 0 8px}'
  + '.tabs button{flex:0 0 auto;align-self:center;width:38px;height:38px;border:1px solid #444;border-radius:4px;background:transparent;color:#e8c874;font-size:17px;cursor:pointer}'
  + '.tabs button:hover{border-color:#c9a24a}'
  + '.tabs :focus-visible{outline:3px solid #c9a24a;outline-offset:-3px}'
  + '.tabs a .lk{font-size:12px}'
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
  var html = '<div class="in"><a href="' + root + '"' + (here === root ? ' class="on" aria-current="page"' : '') + '>Início</a>';
  MATERIAS.forEach(function (m) {
    var url = root + m.pasta + '/';
    var cls = (here === url ? 'on ' : '') + (feitas(m) >= m.questoes ? 'done' : '');
    html += '<a href="' + url + '" class="' + cls + '"' + (here === url ? ' aria-current="page"' : '') + '>'
      + '<span class="dot" title="lista concluída"></span>' + (bloqueada(m) ? '<span class="lk" data-lk="' + m.pasta + '">🔒</span>' : '') + m.aba + '</a>';
  });
  html += '<span class="sp"></span><button type="button" id="themeTab" aria-label="Alternar tema claro/escuro" title="Tema claro/escuro">◐</button></div>';
  nav.innerHTML = html;
  document.body.insertBefore(nav, document.body.firstChild);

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
        var i = nav.querySelector('[data-lk="' + atual.pasta + '"]'); if (i) i.remove();
      }
    };
    var iv = setInterval(tick, 1000); tick();
  }

  /* deixa a aba atual visível no celular */
  var on = nav.querySelector('a.on');
  if (on && on.offsetLeft > nav.firstChild.clientWidth - 60) nav.firstChild.scrollLeft = on.offsetLeft - 20;

  /* tema claro/escuro (vale para o site todo) */
  nav.querySelector('#themeTab').addEventListener('click', function () {
    var r = document.documentElement;
    var dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    r.dataset.theme = dark ? 'light' : 'dark';
    try { localStorage.setItem('gab-theme', r.dataset.theme); } catch (e) {}
  });
})();
