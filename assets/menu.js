/* =========================================================
   MENU DE ABAS DO SITE
   Para adicionar uma matéria nova, crie a pasta dela
   (ex.: pa/index.html) e acrescente uma linha em MATERIAS.
   ========================================================= */
window.MATERIAS = [
  {
    pasta: 'pg-aprofundamento',          // nome da pasta
    aba: 'PG · Aprofundamento',           // texto da aba
    titulo: 'Progressão Geométrica',
    nivel: 'Aprofundamento',
    desc: 'Recorrências, log de PG, produto, somas em blocos e equidistantes.',
    bancas: 'AFA · EFOMM · EN · ITA',
    questoes: 10,
    chave: 'pg-aprof-respostas'           // onde a página salva as respostas
  }
];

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
      + '<span class="dot" title="lista concluída"></span>' + m.aba + '</a>';
  });
  html += '<span class="sp"></span><button type="button" id="themeTab" aria-label="Alternar tema claro/escuro" title="Tema claro/escuro">◐</button></div>';
  nav.innerHTML = html;
  document.body.insertBefore(nav, document.body.firstChild);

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
