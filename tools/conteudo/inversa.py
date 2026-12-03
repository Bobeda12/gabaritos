from gab import *

PASTA = 'inversa-aprofundamento'
KEY = 'inv-aprof-respostas'
TITULO = 'Função Inversa'
CURTO = 'Inversa'
PAGE_TITLE = 'Função Inversa – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Função Inversa (aprofundamento): f⁻¹(b) sem achar a fórmula, inversa de composta, gráfico espelhado em y = x, domínio e imagem trocados e funções que são a própria inversa.'
BANCAS = 'treino'
RODAPE = 'Questões de treino no estilo das provas militares.'

LADDER = [
 (1, 'f(2x − 1) = 3x + 4', 'f⁻¹(10): quem vai em 10?', 2),
 (2, 'Inversa de f ∘ g', 'compor e depois inverter', 2),
 (3, 'f(x) = x³ + x + 1', 'achar f⁻¹ testando valores', 2),
 (4, '−1 &lt; f⁻¹(x − 3) &lt; 2', 'decrescente inverte a desigualdade', 3),
 (5, 'Gráfico de f⁻¹', 'espelho em y = x', 3),
 (6, 'Tabela: f e f⁻¹', 'pontos comuns aos gráficos', 3),
 (7, 'f(x) = (3x − 1)/(x + 2)', 'fórmula, domínio e imagem', 3),
 (8, 'Gráfico com salto', 'domínio de f⁻¹ = imagem de f', 3),
 (9, 'f é a própria inversa', 'f(f(x)) = x · 2027 vezes', 4),
]

KIT = [
 tool('Ideia central', 'f(a) = b ⇔ f⁻¹(b) = a',
      'A inversa “desfaz” f: troca entrada e saída. Para achar f⁻¹(b), pergunte “qual x vai em b?”. Questões 1, 3 e 8.',
      'f(x) = 2x + 1: f(3) = 7, então f⁻¹(7) = 3.'),
 tool('Achar a fórmula', 'troque x ↔ y e isole y',
      'Escreva y = f(x), troque as letras e resolva para y. Questões 2 e 7.',
      'y = 2x + 1 ⇒ x = 2y + 1 ⇒ y = (x − 1)/2 = f⁻¹(x).'),
 tool('Domínio e imagem', 'D(f⁻¹) = Im(f)  ·  Im(f⁻¹) = D(f)',
      'Tudo troca de lugar. Questões 7 e 8.',
      'f: [0, 2] → [1, 5], então f⁻¹: [1, 5] → [0, 2].'),
 tool('Gráfico', 'espelho na reta y = x',
      'O ponto (a, b) de f vira (b, a) em f⁻¹. Bolinha aberta continua aberta. Questão 5.',
      '(0, 1) e (2, 4) em f viram (1, 0) e (4, 2) em f⁻¹.'),
 tool('Monotonia', 'f crescente ⇒ f⁻¹ crescente (e decrescente ⇒ decrescente)',
      'Ao aplicar uma função decrescente dos dois lados, a desigualdade inverte. Questão 4.',
      'f(x) = −x: 1 &lt; 2, mas f(1) = −1 &gt; −2 = f(2).'),
 tool('Própria inversa', 'f(f(x)) = x',
      f'Para f(x) = (ax + b)/(cx + d), isso acontece quando a + d = 0. Questão 9.',
      'f(x) = 1/x: f(f(2)) = f(1/2) = 2.'),
]

ARTS = []
ARTS.append(art(1, 'd', 'f(2x − 1) = 3x + 4', '', 2,
 'Uma função real f satisfaz f(2x − 1) = 3x + 4 para todo x real. Sabendo que f é invertível, o valor de f⁻¹(10) é:',
 [('a','2'),('b','34'),('c','41/2'),('d','3'),('e','5')],
 'O número que f leva em 10.',
 'f⁻¹(10) é a <b>entrada</b> de f que dá 10. Não precisa da fórmula de f: basta descobrir quando 3x + 4 = 10 e ver qual é a entrada 2x − 1 nesse momento.',
 'f(x + 1) = 2x: f⁻¹(6)? 2x = 6 ⇒ x = 3 ⇒ entrada x + 1 = 4. Logo f(4) = 6 e f⁻¹(6) = 4.',
 ['3x + 4 = 10 ⇒ x = 2.',
  'Com x = 2, a entrada é 2·2 − 1 = 3. Então f(3) = 10.',
  'Logo f⁻¹(10) = <b>3</b>.',
  'Pela fórmula: t = 2x − 1 ⇒ x = (t + 1)/2 ⇒ f(t) = 3(t + 1)/2 + 4. f(3) = 6 + 4 = 10 ✔.'],
 '', 'D) 3',
 'marcar A (x = 2): esse é o x de dentro da expressão, não a entrada de f. Ou marcar 34, que é f(10), e não f⁻¹(10).',
 'f⁻¹(b) = “quem vai em b”. Iguale a saída a b, descubra o parâmetro e calcule a entrada.'))

ARTS.append(art(2, 'b', 'Inversa de f ∘ g', '', 2,
 'Sejam f(x) = 2x + 1 e g(x) = x − 3, funções de ℝ em ℝ. Se h é a função inversa de f ∘ g, então h(7) vale:',
 [('a','9/2'),('b','6'),('c','9'),('d','1/9'),('e','3')],
 'O valor de h(7), em que h desfaz f ∘ g.',
 'primeiro monte f ∘ g (aplica g, depois f). h(7) é o x com (f ∘ g)(x) = 7.',
 'f(x) = x + 2 e g(x) = 3x: f(g(x)) = 3x + 2. A inversa em 8: 3x + 2 = 8 ⇒ x = 2.',
 ['(f ∘ g)(x) = f(x − 3) = 2(x − 3) + 1 = 2x − 5.',
  'h(7) = x tal que 2x − 5 = 7 ⇒ x = <b>6</b>.',
  'Conferindo: g(6) = 3 e f(3) = 7 ✔.'],
 table([['x','g(x)','f(g(x))'],['6','3','7'],['5','2','5']]),
 'B) 6',
 'compor na ordem errada: g(f(x)) = 2x − 2, e g(f(x)) = 7 dá 9/2 (alternativa A).',
 '(f ∘ g)⁻¹ = g⁻¹ ∘ f⁻¹: desfaça primeiro o que foi feito por último. f⁻¹(7) = 3 e g⁻¹(3) = 6.'))

ARTS.append(art(3, 'e', 'f(x) = x³ + x + 1', '', 2,
 'A função f: ℝ → ℝ, definida por f(x) = x³ + x + 1, é invertível. O valor de f⁻¹(−1) + f⁻¹(3) + f⁻¹(11) é:',
 [('a','0'),('b','13'),('c','3'),('d','1'),('e','2')],
 'A soma das três entradas que dão −1, 3 e 11.',
 'não dá para isolar x numa cúbica facilmente, mas não precisa: teste valores inteiros pequenos em f e veja quais saídas aparecem.',
 'g(x) = x³: g⁻¹(8) = 2 porque 2³ = 8. Não precisa “fórmula da inversa”, só reconhecer quem gera 8.',
 ['f(−1) = −1 − 1 + 1 = −1 ⇒ f⁻¹(−1) = −1.',
  'f(1) = 1 + 1 + 1 = 3 ⇒ f⁻¹(3) = 1.',
  'f(2) = 8 + 2 + 1 = 11 ⇒ f⁻¹(11) = 2.',
  'Soma: −1 + 1 + 2 = <b>2</b>.'],
 table([['x','−1','0','1','2'],['f(x)','−1','1','3','11']]),
 'E) 2',
 'substituir os números em f (calcular f(−1) + f(3) + f(11)) em vez de procurar as entradas.',
 'para f⁻¹(b) de uma função complicada, monte uma tabelinha de x e f(x) com inteiros pequenos. A prova escolhe valores que aparecem nela.'))

ARTS.append(art(4, 'd', '−1 &lt; f⁻¹(x − 3) &lt; 2', '', 3,
 'Seja f: ℝ → ℝ uma função bijetora e decrescente, tal que f(−1) = 9 e f(2) = 5. O conjunto solução da inequação −1 &lt; f⁻¹(x − 3) &lt; 2 é:',
 [('a','∅'),('b',']5, 9['),('c',']2, 6['),('d',']8, 12['),('e',']−1, 2[')],
 'Os x que deixam f⁻¹(x − 3) entre −1 e 2.',
 'aplique f nos três membros para “tirar” o f⁻¹. Como f é <b>decrescente</b>, as desigualdades se invertem.',
 'f(x) = −x (decrescente): −1 &lt; f⁻¹(u) &lt; 2 ⇒ aplicando f: 1 &gt; u &gt; −2. A ordem virou.',
 ['Chame u = x − 3. Aplicando f: f(−1) &gt; f(f⁻¹(u)) &gt; f(2) ⇒ 9 &gt; u &gt; 5.',
  'Então 5 &lt; x − 3 &lt; 9 ⇒ <b>8 &lt; x &lt; 12</b>.',
  'Conferindo um ponto: x = 10 ⇒ u = 7, entre 5 e 9. Como f vai de 9 a 5 enquanto a entrada vai de −1 a 2, f⁻¹(7) está entre −1 e 2 ✔.'],
 '', 'D) ]8, 12[',
 'marcar B (]5, 9[): achou os valores de u = x − 3 e esqueceu de somar 3.',
 'tirar f⁻¹ = aplicar f. f crescente mantém a desigualdade; f decrescente vira.'))

ARTS.append(art(5, 'c', 'Gráfico de f⁻¹', '', 3,
 f'A figura mostra o gráfico de uma função bijetora f: [0, 4[ → [1, 5[, formado por dois segmentos de reta: de (0, 1) a (2, 4) e de (2, 4) a (4, 5), sendo o ponto (4, 5) excluído.{{FIG}}O gráfico que melhor representa a função inversa f⁻¹ é:{img("q5opc.png", "Cinco gráficos de alternativa, A a E", 640)}',
 [('a','gráfico A'),('b','gráfico B'),('c','gráfico C'),('d','gráfico D'),('e','gráfico E')],
 'Qual dos cinco gráficos é o de f⁻¹.',
 'o gráfico de f⁻¹ é o de f espelhado na reta y = x: cada ponto (a, b) vira (b, a). Basta trocar as coordenadas dos pontos-chave, mantendo bolinha cheia ou vazia.',
 '(1, 3) em f ⇒ (3, 1) em f⁻¹. Se em f o ponto (1, 3) é aberto, em f⁻¹ o (3, 1) também é aberto.',
 ['(0, 1) cheio ⇒ (1, 0) cheio.',
  '(2, 4) ⇒ (4, 2).',
  '(4, 5) aberto ⇒ (5, 4) aberto.',
  'f⁻¹ começa em (1, 0) com bolinha cheia, vai a (4, 2) e termina em (5, 4) com bolinha aberta: <b>gráfico C</b>.',
  'Domínio de f⁻¹ = [1, 5[ e imagem = [0, 4[, como esperado.'],
 svgbox('g5', 400, 360, 'Gráfico de f e de sua inversa espelhados na reta y igual a x', scroll=False),
 'C) gráfico C',
 'marcar D: tem o formato certo, mas as bolinhas estão trocadas. O ponto excluído (4, 5) vira (5, 4), que continua excluído.',
 'inversa no gráfico: troque (x, y) por (y, x) nos pontos de quebra e nas pontas, e copie o tipo de bolinha.',
 fig=img('q5.png', 'Gráfico de f com dois segmentos de reta', 300)))

ARTS.append(art(6, 'c', 'Tabela: f e f⁻¹', '', 3,
 'A função bijetora f: A → A, com A = {1, 2, 3, 4, 5, 6, 7}, é dada pela tabela:' + table([['x','1','2','3','4','5','6','7'],['f(x)','5','2','6','4','1','7','3']]) + 'O número de pontos comuns aos gráficos de f e de sua inversa f⁻¹ é:',
 [('a','2'),('b','3'),('c','4'),('d','5'),('e','7')],
 'Quantos pares (x, y) estão nos dois gráficos.',
 'o gráfico de f⁻¹ é formado pelos pares de f invertidos. Um ponto (a, b) está nos dois se (a, b) e (b, a) estão em f, ou seja, f(a) = b e f(b) = a.',
 'g: 1→2, 2→1, 3→3. Gráfico de g: (1,2), (2,1), (3,3). Invertendo dá os mesmos três pontos ⇒ 3 pontos comuns.',
 ['Pontos de f: (1,5), (2,2), (3,6), (4,4), (5,1), (6,7), (7,3).',
  'Pontos de f⁻¹ (trocados): (5,1), (2,2), (6,3), (4,4), (1,5), (7,6), (3,7).',
  'Em comum: (2,2) e (4,4) (pontos fixos), mais (1,5) e (5,1) (f troca 1 e 5).',
  '3 → 6 → 7 → 3 é um ciclo de três: (3,6) não tem par (6,3) em f.',
  'Total: <b>4</b>.'],
 '', 'C) 4',
 'contar só os pontos fixos (2) e esquecer o par (1, 5) ↔ (5, 1), que fica nos dois gráficos mesmo fora da reta y = x.',
 'pontos comuns a f e f⁻¹ nem sempre ficam em y = x: troca de dois valores (f(a) = b e f(b) = a) também conta.'))

ARTS.append(art(7, 'b', 'f(x) = (3x − 1)/(x + 2)', '', 3,
 f'Considere a função bijetora f: ℝ − {{−2}} → ℝ − {{3}}, definida por f(x) = {fr("3x − 1","x + 2")}.<br>Julgue as afirmações:<br>I. f⁻¹(x) = {fr("2x + 1","3 − x")}.<br>II. O domínio de f⁻¹ é ℝ − {{−2}}.<br>III. A imagem de f⁻¹ é ℝ − {{−2}}.<br>IV. A equação f(x) = 3 não possui solução real.<br>São verdadeiras apenas:',
 [('a','I e II'),('b','I, III e IV'),('c','II e IV'),('d','I e III'),('e','I, II, III e IV')],
 'Quais afirmações são verdadeiras.',
 'ache a fórmula trocando x e y. Depois lembre: domínio de f⁻¹ = imagem de f, e imagem de f⁻¹ = domínio de f.',
 f'g(x) = {fr("x","x − 1")}: y(x − 1) = x ⇒ x = {fr("y","y − 1")}. Ela é a própria inversa; o valor proibido 1 aparece no domínio e na imagem.',
 [f'I. y = {fr("3x − 1","x + 2")} ⇒ yx + 2y = 3x − 1 ⇒ x(y − 3) = −1 − 2y ⇒ x = {fr("2y + 1","3 − y")}. Verdadeira ✔.',
  'II. D(f⁻¹) = Im(f) = ℝ − {3} (e na fórmula, 3 − x ≠ 0). Falsa ✘.',
  'III. Im(f⁻¹) = D(f) = ℝ − {−2}. Verdadeira ✔.',
  'IV. 3x − 1 = 3(x + 2) ⇒ −1 = 6, impossível. Verdadeira ✔ (3 não está na imagem).',
  'Conferindo I: f(0) = −1/2 e f⁻¹(−1/2) = 0/3,5 = 0 ✔.'],
 '', 'B) I, III e IV',
 'aceitar a II copiando o domínio de f. Na inversa os papéis trocam: o número proibido do domínio de f⁻¹ é o 3.',
 f'em f(x) = {fr("ax + b","cx + d")}, a imagem exclui a/c (a assíntota horizontal). Aqui a/c = 3.'))

ARTS.append(art(8, 'a', 'Gráfico com salto', '', 3,
 'A figura mostra o gráfico de uma função f, definida no intervalo [0, 4], formado por dois segmentos de reta. Considere f como função de [0, 4] em sua imagem, onde ela é bijetora.{FIG}Julgue as afirmações:<br>I. O domínio de f⁻¹ é o intervalo [1, 6].<br>II. O número 3,5 não pertence ao domínio de f⁻¹.<br>III. f⁻¹(5) = 3.<br>IV. f⁻¹(3) = 2.<br>São verdadeiras apenas:',
 [('a','II e III'),('b','I e III'),('c','III e IV'),('d','I, II e III'),('e','II, III e IV')],
 'Quais afirmações são verdadeiras.',
 'leia a imagem de f no eixo y: o primeiro segmento vai de 1 até 3 (3 aberto), o segundo de 4 até 6. Essa imagem é o domínio de f⁻¹.',
 'h(x) = x em [0, 1[ e h(x) = x + 1 em [1, 2]: Im = [0, 1[ ∪ [2, 3]. h⁻¹(1,5) não existe: 1,5 está no “buraco”.',
 ['Im(f) = [1, 3[ ∪ [4, 6] = D(f⁻¹).',
  'I. O domínio tem um buraco entre 3 e 4. Falsa ✘.',
  'II. 3,5 cai no buraco. Verdadeira ✔.',
  'III. Segundo segmento: f(x) = x + 2 em [2, 4]. f(3) = 5 ⇒ f⁻¹(5) = 3. Verdadeira ✔.',
  'IV. 3 não está na imagem (a bolinha em (2, 3) é aberta; f(2) = 4). Falsa ✘.'],
 '', 'A) II e III',
 'olhar só as pontas (1 e 6) e aceitar a I. Ou ler a bolinha aberta como se fosse fechada e aceitar a IV.',
 'domínio de f⁻¹ = projeção do gráfico de f no eixo y. Salto no gráfico = buraco no domínio da inversa.',
 fig=img('q8.png', 'Gráfico de f com dois segmentos e um salto em x igual a 2', 280)))

ARTS.append(art(9, 'a', 'f é a própria inversa', '', 4,
 f'Considere f(x) = {fr("2x + 3","x + k")}, com k real, definida em seu domínio natural. Sabe-se que f é bijetora desse domínio em sua imagem e que f coincide com a sua própria inversa. Aplicando f sucessivamente 2027 vezes a partir de x = 5, isto é, (f ∘ f ∘ ⋯ ∘ f)(5) com 2027 aplicações, obtém-se:',
 [('a','13/3'),('b','5'),('c','13/7'),('d','3/2'),('e','1')],
 'O resultado de aplicar f 2027 vezes começando em 5.',
 'se f = f⁻¹, então f(f(x)) = x: aplicar duas vezes volta ao início. Com 2027 aplicações (ímpar), sobra uma: o resultado é f(5). Falta só achar k.',
 'g(x) = 6 − x é a própria inversa: g(g(x)) = 6 − (6 − x) = x. Aplicando 5 vezes em 1: 5, 1, 5, 1, 5 ⇒ 5 = g(1).',
 [f'Inversa de f: y(x + k) = 2x + 3 ⇒ x(y − 2) = 3 − ky ⇒ f⁻¹(x) = {fr("−kx + 3","x − 2")}.',
  f'Para f⁻¹ = f: {fr("−kx + 3","x − 2")} = {fr("2x + 3","x + k")} ⇒ k = −2.',
  f'f(x) = {fr("2x + 3","x − 2")} ⇒ f(5) = 13/3. E f(13/3) = (35/3)/(7/3) = 5 ✔, voltou.',
  'A sequência é 5, 13/3, 5, 13/3, … Depois de um número ímpar de aplicações: <b>13/3</b>.'],
 table([['aplicações','0','1','2','3','…','2027'],['valor','5','13/3','5','13/3','…','13/3']]),
 'A) 13/3',
 'marcar 5 achando que “f ∘ f = identidade” resolve tudo. Isso só vale para um número par de aplicações.',
 f'f(x) = {fr("ax + b","cx + d")} é a própria inversa quando a + d = 0. Aqui a = 2, então d = k = −2.'))

RESUMO = [
 ('1','D','3x + 4 = 10 ⇒ x = 2 ⇒ entrada 2·2 − 1 = 3.'),
 ('2','B','f ∘ g = 2x − 5; resolva 2x − 5 = 7.'),
 ('3','E','Tabela: f(−1) = −1, f(1) = 3, f(2) = 11.'),
 ('4','D','f decrescente inverte: 5 &lt; x − 3 &lt; 9.'),
 ('5','C','Troque (x, y) por (y, x) e mantenha as bolinhas.'),
 ('6','C','Pontos fixos 2 e 4, mais o par (1, 5) ↔ (5, 1).'),
 ('7','B','f⁻¹ = (2x + 1)/(3 − x); D(f⁻¹) = ℝ − {3}.'),
 ('8','A','D(f⁻¹) = [1, 3[ ∪ [4, 6]; f⁻¹(5) = 3.'),
 ('9','A','k = −2; f ∘ f = id, ímpar sobra f(5) = 13/3.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g5');if(!s)return;
  const o={xmin:-0.5,xmax:5.5,ymin:-0.5,ymax:5.5,ticks:[[1,'1'],[2,'2'],[4,'4'],[5,'5']],yticks:[[1,'1'],[2,'2'],[4,'4'],[5,'5']]};
  const f=x=>x<=2?1+1.5*x:4+0.5*(x-2), fi=y=>y<=4?(y-1)/1.5:2+2*(y-4);
  const g=plot(s,o,[{f:x=>x,cor:'#9a9a9a',de:-0.5,ate:5.5},{f:f,cor:'#1d4f91',de:0,ate:4},{f:fi,cor:'#a67c1f',de:1,ate:5}],
   [[0,1,'','#1d4f91'],[2,4,'(2, 4)','#1d4f91'],[1,0,'','#a67c1f'],[4,2,'(4, 2)','#a67c1f']]);
  [[4,5,'#1d4f91'],[5,4,'#a67c1f']].forEach(([x,y,c])=>el('circle',{cx:g.X(x),cy:g.Y(y),r:4.5,fill:'#fff',stroke:c,'stroke-width':2},s));
  el('text',{x:g.X(0.6),y:g.Y(4.3),'font-size':12,'font-weight':700,fill:'#1d4f91'},s,'f');
  el('text',{x:g.X(4.4),y:g.Y(1.3),'font-size':12,'font-weight':700,fill:'#a67c1f'},s,'f⁻¹');
  el('text',{x:g.X(4.6),y:g.Y(5.2),'font-size':11,fill:'#6b6b6b'},s,'y = x');
})();
'''
