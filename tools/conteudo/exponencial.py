from gab import *

PASTA = 'exponencial-aprofundamento'
KEY = 'exp-aprof-respostas'
TITULO = 'Função Exponencial'
CURTO = 'Exponencial'
PAGE_TITLE = 'Função Exponencial – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Função Exponencial (aprofundamento): equações, inequações, troca de variável, gráficos e número de soluções, com passo a passo e exemplos.'
BANCAS = 'EFOMM · EEAR · AFA · treino'
RODAPE = 'Questões de concursos (EFOMM, EEAR, AFA); as sem banca são questões de treino.'

LADDER = [
 (1, '4<sup>x</sup> + 4<sup>−x</sup> = 7', 'quadrado e cubo da soma', 3),
 (2, '4<sup>x</sup> + 6<sup>x</sup> = 2·9<sup>x</sup>', 'EFOMM 2013 · dividir por 9<sup>x</sup>', 2),
 (3, 'Inequação com 6<sup>x</sup>', 'juntar tudo na base 6', 2),
 (4, 'Inequação com 2<sup>2x</sup>', 'EEAR 2015 · t = 2<sup>x</sup> vira 2º grau', 3),
 (5, 'Duas raízes distintas', 'Δ &gt; 0, soma &gt; 0, produto &gt; 0', 3),
 (6, 'Gráficos de f e g', 'mesma base, compare expoentes', 3),
 (7, '2<sup>x</sup> = x²', 'gráfico: a raiz negativa escondida', 3),
 (8, 'Marque a FALSA', 'AFA 2014 (adaptada) · imagem e translação', 4),
]

KIT = [
 tool('Igualar bases', f'a{sup("m")} = a{sup("n")} ⇔ m = n',
      'Escreva os dois lados como potência da mesma base e iguale os expoentes. Questões 2, 3 e 6.',
      f'8{sup("x")} = 32 ⇒ 2{sup("3x")} = 2{sup(5)} ⇒ x = 5/3.'),
 tool('Inequação exponencial', 'base &gt; 1 mantém; 0 &lt; base &lt; 1 inverte',
      'Com a mesma base dos dois lados, compare os expoentes. Questões 3 e 4.',
      f'(1/2){sup("x")} &gt; 1/8 = (1/2){sup(3)} ⇒ x &lt; 3 (inverteu).'),
 tool('Troca de variável', f't = a{sup("x")} (sempre t &gt; 0)',
      'Transforma a equação em 2º grau em t. Toda raiz t precisa ser positiva. Questões 2, 4 e 5.',
      f'4{sup("x")} − 3·2{sup("x")} + 2 = 0 ⇒ t² − 3t + 2 = 0 ⇒ t = 1 ou 2 ⇒ x = 0 ou 1.'),
 tool('Soma e potências', f'(a + 1/a){sup(2)} = a{sup(2)} + 1/a{sup(2)} + 2',
      f'E (a + 1/a){sup(3)} = a{sup(3)} + 1/a{sup(3)} + 3(a + 1/a). Questão 1.',
      'a + 1/a = 3 ⇒ a² + 1/a² = 9 − 2 = 7.'),
 tool('Gráfico de a<sup>x</sup>', 'passa por (0, 1); assíntota y = 0',
      f'a &gt; 1 cresce; 0 &lt; a &lt; 1 decresce. Imagem: ]0, +∞[. Questões 7 e 8.',
      f'(1/2){sup("x")}: em x = −1 vale 2, em x = 1 vale 1/2.'),
 tool('Translações', 'f(x − k) anda k para a direita; f(x) + c sobe c',
      'Somar uma constante move a assíntota horizontal junto. Questão 8.',
      f'2{sup("x")} − 3 tem assíntota y = −3 e imagem ]−3, +∞[.'),
]

ARTS = []
ARTS.append(art(1, 'd', '4<sup>x</sup> + 4<sup>−x</sup> = 7', '', 3,
 f'Sabendo que x é um número real tal que 4{sup("x")} + 4{sup("−x")} = 7, o valor de 8{sup("x")} + 8{sup("−x")} é:',
 [('a','27'),('b','7√7'),('c','21'),('d','18'),('e','49')],
 f'O valor de 8{sup("x")} + 8{sup("−x")}, sem precisar descobrir x.',
 f'chame a = 2{sup("x")} + 2{sup("−x")}. Elevando ao quadrado aparece 4{sup("x")} + 4{sup("−x")}; elevando ao cubo aparece 8{sup("x")} + 8{sup("−x")}.',
 'com x = 0: 4⁰ + 4⁰ = 2 e 8⁰ + 8⁰ = 2. E a = 2⁰ + 2⁰ = 2: a² − 2 = 2 ✔ e a³ − 3a = 8 − 6 = 2 ✔. As fórmulas funcionam.',
 [f'a = 2{sup("x")} + 2{sup("−x")} ⇒ a² = 4{sup("x")} + 2 + 4{sup("−x")} = 7 + 2 = 9 ⇒ a = 3 (é soma de positivos, então a &gt; 0).',
  f'a³ = 8{sup("x")} + 3·2{sup("x")}·2{sup("−x")}(2{sup("x")} + 2{sup("−x")}) + 8{sup("−x")} = 8{sup("x")} + 8{sup("−x")} + 3a.',
  f'8{sup("x")} + 8{sup("−x")} = a³ − 3a = 27 − 9 = <b>18</b>.'],
 '', 'D) 18',
 'marcar 27 (calculou a³ e esqueceu de tirar o 3a) ou 49 (elevou 7 ao quadrado achando que 8<sup>x</sup> tem a ver com 4<sup>x</sup> ao quadrado: 4<sup>x</sup> ao quadrado é 16<sup>x</sup>).',
 f'4{sup("x")} = (2{sup("x")}){sup(2)} e 8{sup("x")} = (2{sup("x")}){sup(3)}: as duas somas são “parentes” de 2{sup("x")} + 2{sup("−x")}.'))

ARTS.append(art(2, 'a', '4<sup>x</sup> + 6<sup>x</sup> = 2·9<sup>x</sup>', 'EFOMM 2013', 2,
 f'O valor de x para resolver a equação 4{sup("x")} + 6{sup("x")} = 2 · 9{sup("x")} é',
 [('a','0'),('b','1'),('c','2'),('d','3'),('e','4')],
 'O x que resolve a equação.',
 f'4 = 2², 6 = 2·3, 9 = 3². Dividindo tudo por 9{sup("x")} aparece só (2/3){sup("x")}, e a equação vira do 2º grau.',
 f'4{sup("x")} + 2{sup("x")} = 2 ⇒ t = 2{sup("x")}: t² + t − 2 = 0 ⇒ t = 1 (t = −2 não serve) ⇒ x = 0.',
 [f'Dividindo por 9{sup("x")}: (4/9){sup("x")} + (6/9){sup("x")} = 2 ⇒ ((2/3){sup("x")}){sup(2)} + (2/3){sup("x")} = 2.',
  f't = (2/3){sup("x")} &gt; 0: t² + t − 2 = 0 ⇒ t = 1 ou t = −2.',
  't = −2 não serve (exponencial é sempre positiva).',
  f'(2/3){sup("x")} = 1 ⇒ x = <b>0</b>. Conferindo: 1 + 1 = 2·1 ✔.'],
 '', 'A) 0',
 'ficar travado tentando “tirar log da soma”. Ou aceitar t = −2 e se perder procurando um x que não existe.',
 'equação com três bases em que uma é o produto das outras (4, 6, 9 ou 4, 10, 25): divida pela maior e troque t = (razão)<sup>x</sup>.'))

ARTS.append(art(3, 'c', 'Inequação com 6<sup>x</sup>', '', 2,
 f'O conjunto solução da inequação 2{sup("x")} · 3{sup("x+1")} &lt; 18 · (1/6){sup("x")} é:',
 [('a','S = {x ∈ ℝ | x &gt; 1/2}'),('b','S = {x ∈ ℝ | x &lt; 1}'),('c','S = {x ∈ ℝ | x &lt; 1/2}'),('d','S = {x ∈ ℝ | x &lt; 2}'),('e','S = {x ∈ ℝ | x &gt; −1/2}')],
 'Os x que satisfazem a desigualdade.',
 f'2{sup("x")}·3{sup("x")} = 6{sup("x")} e (1/6){sup("x")} = 6{sup("−x")}. Tudo vira potência de 6.',
 f'2{sup("x")}·5{sup("x")} = 10{sup("x")}: com x = 2, 4·25 = 100 = 10² ✔.',
 [f'Esquerda: 2{sup("x")}·3{sup("x")}·3 = 3·6{sup("x")}. Direita: 18·6{sup("−x")}.',
  f'3·6{sup("x")} &lt; 18·6{sup("−x")} ⇒ 6{sup("x")}·6{sup("x")} &lt; 6 ⇒ 6{sup("2x")} &lt; 6{sup(1)}.',
  'Base 6 &gt; 1, mantém: 2x &lt; 1 ⇒ <b>x &lt; 1/2</b>.'],
 '', 'C) x &lt; 1/2',
 'esquecer o “+1” do expoente do 3 (dá 6<sup>2x</sup> &lt; 18, que não fecha) ou inverter a desigualdade por causa do 1/6. A base final é 6, que é maior que 1: não inverte.',
 'antes de comparar expoentes, garanta que os dois lados estão na <b>mesma base</b>; só olhe se a base é maior ou menor que 1 no final.'))

ARTS.append(art(4, 'b', 'Inequação com 2<sup>2x</sup>', 'EEAR 2015', 3,
 f'O conjunto solução da inequação 2{sup("2x+1")} &lt; {fr("5","4")} · 2{sup("x+2")} − 2 é',
 [('a','S = {x ∈ ℝ | −1/2 &lt; x &lt; 2}'),('b','S = {x ∈ ℝ | −1 &lt; x &lt; 1}'),('c','S = {x ∈ ℝ | 0 &lt; x &lt; 1}'),('d','S = {x ∈ ℝ | x &gt; 1}')],
 'Os x que satisfazem a desigualdade.',
 f'2{sup("2x+1")} = 2·(2{sup("x")})² e 2{sup("x+2")} = 4·2{sup("x")}. Com t = 2{sup("x")} vira uma inequação do 2º grau.',
 f't² − 3t + 2 &lt; 0 ⇒ 1 &lt; t &lt; 2. Com t = 2{sup("x")}: 2⁰ &lt; 2{sup("x")} &lt; 2¹ ⇒ 0 &lt; x &lt; 1.',
 [f'2·t² &lt; {fr("5","4")}·4t − 2 ⇒ 2t² &lt; 5t − 2 ⇒ 2t² − 5t + 2 &lt; 0, com t = 2{sup("x")}.',
  'Raízes: t = 1/2 e t = 2. Parábola com a &gt; 0 é negativa entre as raízes: 1/2 &lt; t &lt; 2.',
  f'2{sup("−1")} &lt; 2{sup("x")} &lt; 2{sup(1)} ⇒ <b>−1 &lt; x &lt; 1</b>.'],
 '', 'B) −1 &lt; x &lt; 1',
 'parar em 1/2 &lt; t &lt; 2 e marcar A, usando os valores de t como se fossem x. Sempre volte da variável auxiliar para x.',
 'troca t = a<sup>x</sup>: resolva em t, depois “desfaça” a troca. Como t &gt; 0, raízes negativas de t são descartadas.'))

ARTS.append(art(5, 'a', 'Duas raízes distintas', '', 3,
 f'Os valores reais de m para os quais a equação 4{sup("x")} − m · 2{sup("x")} + 4 = 0 possui duas raízes reais distintas são:',
 [('a','m &gt; 4'),('b','m &lt; −4 ou m &gt; 4'),('c','m ≥ 4'),('d','m &gt; 0'),('e','−4 &lt; m &lt; 4')],
 'Para quais m a equação em x tem duas soluções diferentes.',
 f'com t = 2{sup("x")}, fica t² − mt + 4 = 0. Cada t <b>positivo</b> dá um x. Então precisamos de duas raízes t distintas e as duas positivas.',
 f't² − 5t + 4 = 0 (m = 5): t = 1 e t = 4, os dois positivos ⇒ x = 0 e x = 2 ✔ duas raízes. Já m = −5 dá t = −1 e −4, nenhum x.',
 ['Duas raízes t distintas: Δ = m² − 16 &gt; 0 ⇒ m &lt; −4 ou m &gt; 4.',
  'As duas positivas: produto = 4 &gt; 0 (mesmo sinal) e soma = m &gt; 0 (ambas positivas).',
  'Juntando: m &gt; 4.',
  'Por que não m = 4? Δ = 0 dá uma raiz dupla t = 2, ou seja, um único x = 1.'],
 table([['m','raízes t','soluções x'],['5','1 e 4','2 ✔'],['4','2 (dupla)','1'],['−5','−1 e −4','nenhuma']]),
 'A) m &gt; 4',
 'marcar B: só exigiu Δ &gt; 0. Com m &lt; −4 as duas raízes t são negativas, e 2<sup>x</sup> nunca é negativo.',
 'equação exponencial com troca t = a<sup>x</sup>: “quantas soluções em x” = “quantas raízes t positivas”.'))

ARTS.append(art(6, 'd', 'Gráficos de f e g', '', 3,
 f'Considere as funções reais f(x) = 2{sup("x+1")} e g(x) = 4{sup("x−1")}. Analise as afirmações:<br>I. Os gráficos de f e g se intersectam em um único ponto P, de abscissa 3.<br>II. f(x) &gt; g(x) para todo x &lt; 3.<br>III. f(x) &gt; g(x) para todo x &gt; 0.<br>IV. O triângulo cujos vértices são P e os pontos em que os gráficos de f e g cortam o eixo das ordenadas tem área 21/8.<br>Está(ão) correta(s):',
 [('a','apenas I.'),('b','apenas I e II.'),('c','apenas II e IV.'),('d','apenas I, II e IV.'),('e','I, II, III e IV.')],
 'Testar as quatro afirmações.',
 f'g(x) = 4{sup("x−1")} = 2{sup("2x−2")}. Com a mesma base 2 (maior que 1), comparar f e g é comparar os expoentes x + 1 e 2x − 2.',
 f'2{sup("x")} × 2{sup("2x")}: o expoente 2x passa x quando x &gt; 0, então 4{sup("x")} &gt; 2{sup("x")} para x &gt; 0 e menor para x &lt; 0.',
 [f'Mesma base: f(x) = 2{sup("x+1")} e g(x) = 2{sup("2x−2")}.',
  'I. f = g ⇔ x + 1 = 2x − 2 ⇔ x = 3. Uma única solução: P = (3, 16) ✔.',
  'II. f &gt; g ⇔ x + 1 &gt; 2x − 2 ⇔ x &lt; 3 ✔.',
  'III. Para x = 4: f = 32 e g = 64, então f &lt; g ✘ (só vale até 3).',
  'IV. Cortes no eixo y: f(0) = 2 e g(0) = 1/4. Base do triângulo no eixo y: 2 − 1/4 = 7/4. Altura = distância de P ao eixo y = 3. Área = (7/4)·3/2 = 21/8 ✔.'],
 svgbox('g6', 420, 300, 'Gráficos de 2 elevado a x mais 1 e 4 elevado a x menos 1 cruzando em x igual a 3', scroll=False),
 'D) I, II e IV',
 'aceitar a III porque “para x positivo, 4<sup>x</sup> é maior que 2<sup>x</sup>”: aqui os expoentes têm deslocamentos (+1 e −1), então a troca só acontece em x = 3.',
 'compare exponenciais de mesma base pelo expoente. Duas exponenciais de bases diferentes se cruzam no máximo uma vez.'))

ARTS.append(art(7, 'c', '2<sup>x</sup> = x²', '', 3,
 f'O número de soluções reais da equação 2{sup("x")} = x{sup(2)} é:',
 [('a','1'),('b','2'),('c','3'),('d','4'),('e','5')],
 'Quantas vezes as curvas y = 2<sup>x</sup> e y = x² se encontram.',
 'é difícil resolver na conta, então use o <b>gráfico</b>. Teste valores inteiros para achar as soluções óbvias e procure troca de sinal de 2<sup>x</sup> − x² para as escondidas.',
 '2<sup>x</sup> = 2x: x = 1 (2 = 2) e x = 2 (4 = 4) ⇒ 2 soluções, achadas testando inteiros.',
 ['x = 2: 2² = 4 = 2² ✔. x = 4: 2⁴ = 16 = 4² ✔.',
  'Para x negativo: em x = 0, 2⁰ = 1 &gt; 0 = 0²; em x = −1, 2<sup>−1</sup> = 0,5 &lt; 1 = (−1)². A diferença trocou de sinal ⇒ existe uma solução entre −1 e 0 (≈ −0,77).',
  'Para x &gt; 4, 2<sup>x</sup> cresce muito mais rápido e não volta a encontrar x². Entre 2 e 4, x² fica acima (em x = 3: 8 &lt; 9).',
  'Total: <b>3</b> soluções.'],
 svgbox('g7', 420, 300, 'Gráficos de 2 elevado a x e x ao quadrado com três cruzamentos', scroll=False),
 'C) 3',
 'marcar 2: encontrou x = 2 e x = 4 testando e esqueceu do lado negativo, onde x² cresce de novo e cruza a exponencial.',
 'número de soluções de f(x) = g(x) = número de cruzamentos dos gráficos. Procure troca de sinal de f − g.'))

ARTS.append(art(8, 'b', 'Marque a FALSA', 'AFA 2014 · adaptada', 4,
 f'Considere a função real f : ℝ → ℝ definida por f(x) = a{sup("x")} − b, em que 0 &lt; a &lt; 1 e b &gt; 1. Analise as alternativas abaixo e marque a FALSA.',
 [('a','Na função f, se x &gt; 0, então −b &lt; f(x) &lt; 1 − b'),('b','Im(f) contém elementos menores que o número real −b'),('c','A raiz da função f é um número negativo.'),('d','A função real h, definida por h(x) = f(|x|), não possui raízes.'),('e',f'A função real g, definida por g(x) = f(x − 2) + b, tem gráfico com assíntota horizontal y = 0 e corta o eixo das ordenadas no ponto (0, a{sup("−2")}).')],
 'A única afirmação falsa.',
 f'a{sup("x")} com 0 &lt; a &lt; 1 é decrescente e tem imagem ]0, +∞[. Subtrair b desce tudo: a imagem de f é ]−b, +∞[ e a assíntota é y = −b.',
 f'f(x) = (1/2){sup("x")} − 3: imagem ]−3, +∞[. Ela chega perto de −3 mas nunca passa. Raiz: (1/2){sup("x")} = 3 ⇒ x ≈ −1,58 (negativa).',
 [f'a) x &gt; 0 ⇒ 0 &lt; a{sup("x")} &lt; 1 ⇒ −b &lt; f(x) &lt; 1 − b. Verdadeira.',
  f'b) Im(f) = ]−b, +∞[: nenhum valor é menor que −b. <b>Falsa</b>.',
  f'c) Raiz: a{sup("x")} = b &gt; 1. Como a &lt; 1, só acontece com x &lt; 0. Verdadeira.',
  f'd) h(x) = a{sup("|x|")} − b. Como |x| ≥ 0, a{sup("|x|")} ≤ 1 &lt; b, então h(x) &lt; 0 sempre. Verdadeira.',
  f'e) g(x) = a{sup("x−2")} − b + b = a{sup("x−2")}: assíntota y = 0 e g(0) = a{sup("−2")}. Verdadeira.'],
 svgbox('g8', 420, 280, 'Gráfico de meio elevado a x menos 3 com assíntota em y igual a menos 3', scroll=False),
 'B) é a falsa',
 'esquecer que a imagem de uma exponencial deslocada tem um “piso” (a assíntota). Ou ler a alternativa c rápido demais: com base menor que 1, para passar de 1 o expoente precisa ser negativo.',
 'f(x) = a<sup>x</sup> + c: assíntota y = c, imagem ]c, +∞[. Desenhe com números (a = 1/2, b = 3) e teste cada alternativa.'))

RESUMO = [
 ('1','D','a = 2<sup>x</sup> + 2<sup>−x</sup>: a² dá a soma dos 4, a³ − 3a dá a soma dos 8.'),
 ('2','A','Divida por 9<sup>x</sup> e troque t = (2/3)<sup>x</sup>; descarte t negativo.'),
 ('3','C','2<sup>x</sup>·3<sup>x</sup> = 6<sup>x</sup>; tudo na base 6 e compare expoentes.'),
 ('4','B','t = 2<sup>x</sup> gera 2º grau; volte de t para x no fim.'),
 ('5','A','Duas raízes x ⇔ duas raízes t positivas: Δ &gt; 0, soma &gt; 0, produto &gt; 0.'),
 ('6','D','Mesma base: compare os expoentes x + 1 e 2x − 2.'),
 ('7','C','2<sup>x</sup> = x²: x = 2, x = 4 e uma raiz negativa.'),
 ('8','B','a<sup>x</sup> − b tem imagem ]−b, +∞[: nada abaixo de −b.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g6');if(!s)return;
  plot(s,{xmin:-2,xmax:4,ymin:-1,ymax:20,ticks:[[3,'3']],yticks:[[16,'16'],[2,'2']]},
   [{f:x=>Math.pow(2,x+1),cor:'#a67c1f',rot:[-1.6,3.2,'f = 2ˣ⁺¹']},{f:x=>Math.pow(4,x-1),cor:'#1d4f91',rot:[3.2,9,'g = 4ˣ⁻¹']}],
   [[3,16,'P(3, 16)','#1f7a4d'],[0,2,''],[0,0.25,'']]);
})();
(function(){const s=document.getElementById('g7');if(!s)return;
  plot(s,{xmin:-2,xmax:5,ymin:-1,ymax:18,ticks:[[-1,'−1'],[2,'2'],[4,'4']],yticks:[[4,'4'],[16,'16']]},
   [{f:x=>Math.pow(2,x),cor:'#a67c1f',rot:[4.4,22,'']},{f:x=>x*x,cor:'#1d4f91'}],
   [[-0.767,0.588,'≈ −0,77','#1f7a4d'],[2,4,'(2, 4)','#1f7a4d'],[4,16,'(4, 16)','#1f7a4d']]);
  el('text',{x:60,y:40,'font-size':12,'font-weight':700,fill:'#1d4f91'},s,'y = x²');
  el('text',{x:330,y:40,'font-size':12,'font-weight':700,fill:'#a67c1f'},s,'y = 2ˣ');
})();
(function(){const s=document.getElementById('g8');if(!s)return;
  const o={xmin:-3,xmax:4,ymin:-4,ymax:5,ticks:[[-1.585,'raiz'],[2,'2']],yticks:[[-3,'−3 = −b'],[-2,'−2']]};
  const g=plot(s,o,[{f:x=>Math.pow(.5,x)-3,cor:'#7a3db8',rot:[-2.6,4.2,'(1/2)ˣ − 3']}],[[-1.585,0,'','#1f7a4d']]);
  el('line',{x1:g.X(o.xmin),y1:g.Y(-3),x2:g.X(o.xmax),y2:g.Y(-3),stroke:'#b3261e','stroke-dasharray':'6 4','stroke-width':1.5},s);
  el('text',{x:g.X(1.2),y:g.Y(-3.5),'font-size':12,'font-weight':700,fill:'#b3261e'},s,'nunca passa de −3');
})();
'''
