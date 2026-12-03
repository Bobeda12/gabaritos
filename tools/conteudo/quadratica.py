from gab import *

PASTA = 'quadratica-aprofundamento'
KEY = 'quad-aprof-respostas'
TITULO = 'Função Quadrática'
CURTO = 'Quadrática'
PAGE_TITLE = 'Função Quadrática – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Função Quadrática (aprofundamento): sinais dos coeficientes, vértice, imagem em intervalo, posição das raízes, reta x parábola e funções por partes.'
BANCAS = 'EEAR · AFA · CN · EN · EsPCEx'
RODAPE = 'Questões de concursos (EEAR, AFA, Colégio Naval, Escola Naval, EsPCEx); as sem banca são questões de treino.'

LADDER = [
 (1, 'Sinais de a, b e c', 'EEAR 2018 (adaptada) · f(1) e f(−1) pelo gráfico', 2),
 (2, 'Raízes opostas', 'AFA 2012 · vértice no eixo y', 3),
 (3, 'Losango na parábola', 'Colégio Naval 2020 · simetria + vértice', 3),
 (4, 'Reta corta a parábola', 'Colégio Naval 2026 · distância entre raízes', 3),
 (5, 'Imagem em intervalos', 'o vértice está dentro ou fora?', 2),
 (6, 'Positiva para todo x', 'a &gt; 0 e Δ &lt; 0 · não esqueça m = 1', 3),
 (7, 'Raízes de lados opostos do 1', 'Colégio Naval 2019 · a·f(1) &lt; 0', 4),
 (8, 'Lugar dos vértices', 'Escola Naval 2018 · eliminar o parâmetro', 3),
 (9, 'f e sua inversa', 'EsPCEx 2021 · crescente ⇒ encontro na reta y = x', 3),
 (10, 'Função por partes', 'EsPCEx 2026 · ler o gráfico e montar as peças', 5),
]

KIT = [
 tool('Forma geral e sinais', f'f(x) = ax{sup(2)} + bx + c',
      'a &gt; 0: concavidade para cima. c = f(0): onde corta o eixo y. Questões 1 e 6.',
      f'f(x) = x² − 4x + 3 corta o eixo y em 3 e tem concavidade para cima.'),
 tool('Vértice', f'x{sub("v")} = −{fr("b","2a")}, y{sub("v")} = −{fr("Δ","4a")}',
      'O vértice é o ponto de mínimo (a &gt; 0) ou máximo (a &lt; 0). Questões 2, 3, 5 e 8.',
      'x² − 4x + 3: x<sub>v</sub> = 2, y<sub>v</sub> = 4 − 8 + 3 = −1.'),
 tool('Soma e produto', f'x₁ + x₂ = −{fr("b","a")}, x₁·x₂ = {fr("c","a")}',
      'Raízes opostas ⇒ soma 0 ⇒ b = 0. Questões 1, 2 e 4.',
      'x² − 5x + 6: soma 5, produto 6 ⇒ raízes 2 e 3.'),
 tool('Distância entre raízes', f'|x₁ − x₂| = {fr("√Δ","|a|")}',
      'Ou (x₁ − x₂)² = (x₁ + x₂)² − 4x₁x₂. Questão 4.',
      'x² − 6x + 8: (x₁ − x₂)² = 36 − 32 = 4 ⇒ distância 2 (raízes 2 e 4).'),
 tool('Sinal para todo x', 'f(x) &gt; 0 ∀x ⇔ a &gt; 0 e Δ &lt; 0',
      'Se o coeficiente de x² pode zerar, teste esse caso separado. Questão 6.',
      'x² + 2x + 5: a = 1 &gt; 0 e Δ = 4 − 20 &lt; 0 ⇒ sempre positiva.'),
 tool('Número entre as raízes', 'x₁ &lt; k &lt; x₂ ⇔ a·f(k) &lt; 0',
      'Não precisa calcular as raízes: basta o sinal de a·f(k). Questão 7.',
      'x² − 5x + 4 (raízes 1 e 4): f(2) = −2 e a = 1 ⇒ a·f(2) &lt; 0 ⇒ 2 está entre as raízes ✔.'),
 tool('Imagem num intervalo', 'teste extremos + vértice (se estiver dentro)',
      'O maior e o menor valor estão nas pontas do intervalo ou no vértice. Questão 5.',
      'x² em [−1, 2]: f(−1) = 1, f(2) = 4, vértice f(0) = 0 ⇒ imagem [0, 4].'),
]

ARTS = []
ARTS.append(art(1, 'c', 'Sinais de a, b e c', 'EEAR 2018 · adaptada', 2,
 f'A função f(x) = ax{sup(2)} + bx + c, cuja soma das raízes é 2, é representada graficamente por uma parábola com concavidade voltada para cima e que passa pelo ponto (0, −1).<br>Considere as afirmações:<br>I. b · c &gt; 0<br>II. a · b · c &lt; 0<br>III. a + b + c &lt; 0<br>IV. a − b + c &gt; 0<br>São necessariamente verdadeiras:',
 [('a','apenas I.'),('b','apenas I e II.'),('c','apenas I e III.'),('d','apenas II e IV.'),('e','apenas I, III e IV.')],
 'Quais afirmações valem para qualquer parábola com essas características.',
 'traduza cada informação: concavidade para cima ⇒ a &gt; 0; passa por (0, −1) ⇒ c = −1; soma das raízes 2 ⇒ −b/a = 2 ⇒ b = −2a &lt; 0. E repare que a + b + c = f(1) e a − b + c = f(−1).',
 'f(x) = x² − 2x − 1 (a = 1): b·c = 2 &gt; 0 ✔; abc = 2 &gt; 0 (II falsa); f(1) = −2 &lt; 0 ✔; f(−1) = 2 &gt; 0. Mas com a = 0,1: f(−1) = 0,1 + 0,2 − 1 = −0,7 &lt; 0, então a IV nem sempre vale.',
 ['a &gt; 0, c = −1, b = −2a &lt; 0.',
  'I. b·c = (−2a)(−1) = 2a &gt; 0 ✔ sempre.',
  'II. a·b·c = a·(−2a)·(−1) = 2a² &gt; 0 ⇒ “&lt; 0” é falsa.',
  'III. a + b + c = f(1) = a − 2a − 1 = −a − 1 &lt; 0 ✔ sempre.',
  'IV. a − b + c = f(−1) = 3a − 1: depende de a (positivo se a &gt; 1/3, negativo se a &lt; 1/3). Não é <b>necessariamente</b> verdadeira.'],
 '', 'C) apenas I e III',
 'marcar E por testar só com a = 1 (aí a IV dá certo). “Necessariamente” exige valer para <b>todo</b> a &gt; 0. Um contraexemplo (a = 0,1) derruba.',
 'a + b + c é f(1) e a − b + c é f(−1). Em questão de sinais, procure esses valores no gráfico.'))

ARTS.append(art(2, 'a', 'Raízes opostas', 'AFA 2012', 3,
 f'Considere f uma função quadrática de raízes reais e opostas. O gráfico de f intercepta o gráfico da função real g definida por g(x) = −2 em exatamente um ponto. Se f(√3) = 4 e D(f) = D(g) = ℝ, então, é INCORRETO afirmar que',
 [('a','f(x) − g(x) &gt; 0, ∀x ∈ ℝ'),('b','o produto das raízes de f é um número ímpar.'),('c','a função real h definida por h(x) = g(x) − f(x) admite valor máximo.'),('d','f é crescente ∀x ∈ [1, +∞[')],
 'Descobrir f e achar a afirmação errada.',
 'raízes opostas (r e −r) ⇒ soma 0 ⇒ b = 0 ⇒ f(x) = ax² + c, com vértice no eixo y. Encontrar a reta y = −2 em um único ponto significa que ela toca o vértice: c = −2.',
 'f(x) = x² − 9: raízes 3 e −3 (opostas), vértice em (0, −9). A reta y = −9 toca a parábola só no vértice.',
 ['f(x) = ax² + c (raízes opostas ⇒ b = 0).',
  'Um único encontro com y = −2 ⇒ vértice em (0, −2) ⇒ c = −2.',
  'f(√3) = 3a − 2 = 4 ⇒ a = 2 ⇒ f(x) = 2x² − 2 (raízes ±1).',
  'A) f(x) − g(x) = 2x² − 2 + 2 = 2x² ≥ 0, mas em x = 0 vale <b>0</b>, não é &gt; 0. INCORRETA.',
  'B) produto das raízes = 1·(−1) = −1: ímpar ✔.',
  'C) h(x) = −2 − (2x² − 2) = −2x²: concavidade para baixo, máximo 0 ✔.',
  'D) vértice em x = 0, a &gt; 0 ⇒ crescente para x ≥ 0, em particular em [1, +∞[ ✔.'],
 '', 'A) é a incorreta',
 'não perceber que f − g = 2x² zera em x = 0: “maior ou igual” não é “maior”. Ou achar que −1 não é ímpar (ímpar inclui negativos).',
 'reta horizontal que toca a parábola em um só ponto passa pelo vértice: y<sub>v</sub> é o valor da reta.'))

ARTS.append(art(3, 'd', 'Losango na parábola', 'Colégio Naval 2020', 3,
 f'Observe a figura a seguir.{{FIG}}Na figura, a parábola é a representação gráfica no plano cartesiano da função y = −x{sup(2)} + 14x − 33. Sabe-se, sobre o losango ABCD de diagonais AC e BD, com AC paralelo ao eixo de x e BD paralelo ao eixo de y, que o produto das abscissas dos vértices A e C é igual a 40 e que o vértice B é o ponto de ordenada máxima da função. É correto afirmar que a área do losango em unidades de área é igual a:',
 [('a','72'),('b','64'),('c','60'),('d','54'),('e','48')],
 'A área do losango (diagonal maior × diagonal menor ÷ 2).',
 'A e C estão na parábola e na mesma altura, então são simétricos em relação ao eixo x = 7: as abscissas somam 14. Com produto 40, são 4 e 10. B é o vértice. Num losango as diagonais se cortam ao meio, e isso dá o D.',
 'losango com diagonais 6 e 4: área = 6·4/2 = 12 (são 4 triângulos retângulos de catetos 3 e 2, cada um com área 3).',
 ['Vértice: x<sub>v</sub> = 7, y<sub>v</sub> = −49 + 98 − 33 = 16 ⇒ B = (7, 16).',
  'A e C: soma das abscissas 14 (simetria) e produto 40 ⇒ 4 e 10.',
  'Altura de A e C: y(4) = −16 + 56 − 33 = 7. Então AC = 10 − 4 = 6, na altura y = 7.',
  'Diagonais se cortam ao meio: centro (7, 7). B está 9 acima ⇒ D está 9 abaixo: D = (7, −2). BD = 18.',
  'Área = (AC · BD)/2 = (6 · 18)/2 = <b>54</b>.'],
 '<h5>Visual com os valores</h5>' + svgbox('g3', 420, 330, 'Parábola com losango de vértices A(4,7), B(7,16), C(10,7) e D(7,-2)', scroll=False),
 'D) 54',
 'achar que D está no eixo x (a figura engana: D aparece perto do eixo). Com D = (7, 0), BD = 16 e a área daria 48 (alternativa E). Use a propriedade do losango: as diagonais se cortam no ponto médio.',
 'pontos da parábola na mesma altura são simétricos em relação ao eixo x = x<sub>v</sub>: a média das abscissas é x<sub>v</sub>.',
 fig=img('q3.png', 'Parábola com losango ABCD inscrito', 320)))

ARTS.append(art(4, 'e', 'Reta corta a parábola', 'Colégio Naval 2026', 3,
 f'Considere a parábola P definida por y = x{sup(2)} − 4x + k e a reta R definida por y = 2x + 1. Sabe-se que a reta R intersecta a parábola P em dois pontos distintos A e B, cuja distância entre si é igual a 2√5. O valor do parâmetro k é',
 [('a','5'),('b','6'),('c','7'),('d','8'),('e','9')],
 'O k que deixa A e B a 2√5 de distância.',
 'iguale as equações para achar as abscissas de A e B. Como os dois estão na reta de inclinação 2, a distância entre eles é |x₁ − x₂|·√(1 + 2²) = |x₁ − x₂|·√5.',
 'na reta y = 2x, os pontos x = 1 e x = 3 são (1, 2) e (3, 6): distância √(2² + 4²) = √20 = 2√5 = |3 − 1|·√5 ✔.',
 ['x² − 4x + k = 2x + 1 ⇒ x² − 6x + (k − 1) = 0.',
  'Distância: |x₁ − x₂|·√5 = 2√5 ⇒ |x₁ − x₂| = 2.',
  '(x₁ − x₂)² = (x₁ + x₂)² − 4x₁x₂ = 36 − 4(k − 1) = 4 ⇒ k − 1 = 8 ⇒ k = <b>9</b>.',
  'Conferindo: x² − 6x + 8 = 0 ⇒ x = 2 e 4 ⇒ A(2, 5) e B(4, 9) ⇒ distância √(4 + 16) = 2√5 ✔.'],
 '', 'E) 9',
 'usar só a diferença das abscissas como distância (|x₁ − x₂| = 2√5), esquecendo que a reta é inclinada e os pontos também diferem em y.',
 'dois pontos numa reta de inclinação m: distância = |Δx|·√(1 + m²).'))

ARTS.append(art(5, 'e', 'Imagem em intervalos', '', 2,
 f'Seja f(x) = x{sup(2)} − 6x + 5. Os conjuntos imagem de f restrita ao intervalo [−1, 2] e de f restrita ao intervalo [2, 5] são, respectivamente:',
 [('a','[−4, 12] e [−4, 0]'),('b','[−3, 12] e [−3, 0]'),('c','[−4, 12] e [−3, 0]'),('d','[0, 12] e [−4, 0]'),('e','[−3, 12] e [−4, 0]')],
 'Os valores que f assume em cada intervalo.',
 'o vértice é x = 3. No intervalo [−1, 2] ele está <b>fora</b> (f só desce ali), então basta olhar as pontas. Em [2, 5] ele está <b>dentro</b>, e o mínimo é o y do vértice.',
 'x² em [1, 3]: vértice (x = 0) fora ⇒ imagem [1, 9]. x² em [−1, 3]: vértice dentro ⇒ imagem [0, 9] (o mínimo é 0, no vértice).',
 ['Vértice: x<sub>v</sub> = 3, f(3) = 9 − 18 + 5 = −4.',
  '[−1, 2] (à esquerda do vértice, f decrescente): f(−1) = 12, f(2) = −3 ⇒ <b>[−3, 12]</b>.',
  '[2, 5] (contém o vértice): mínimo −4; nas pontas f(2) = −3 e f(5) = 0 ⇒ máximo 0 ⇒ <b>[−4, 0]</b>.'],
 table([['x','−1','2','3 (vértice)','5'],['f(x)','12','−3','−4','0']]),
 'E) [−3, 12] e [−4, 0]',
 'usar o mínimo −4 no primeiro intervalo (alternativas A e C): o vértice x = 3 não está em [−1, 2]. Ou esquecer o vértice no segundo intervalo e responder [−3, 0].',
 'imagem em intervalo: calcule f nas duas pontas e, se o vértice estiver dentro, também nele. O menor e o maior desses números são as pontas da imagem.'))

ARTS.append(art(6, 'c', 'Positiva para todo x', '', 3,
 f'O conjunto dos valores reais de m para os quais (m − 1)x{sup(2)} − 2(m − 1)x + 3 &gt; 0 para todo x real é:',
 [('a','{m ∈ ℝ | 1 &lt; m &lt; 4}'),('b','{m ∈ ℝ | m &lt; 4}'),('c','{m ∈ ℝ | 1 ≤ m &lt; 4}'),('d','{m ∈ ℝ | m ≥ 1}'),('e','{m ∈ ℝ | 1 &lt; m ≤ 4}')],
 'Para quais m a expressão é positiva para qualquer x.',
 'se m ≠ 1 é uma parábola, que é sempre positiva quando a &gt; 0 e Δ &lt; 0. <b>Mas</b> se m = 1 o x² some e sobra 3 &gt; 0, que também vale para todo x.',
 'x² + 1 &gt; 0 para todo x (a &gt; 0, Δ = −4 &lt; 0). E a “expressão” 0x² + 0x + 3 = 3 também é sempre positiva.',
 ['Caso m = 1: a expressão vira 3 &gt; 0 ✔ para todo x.',
  'Caso m ≠ 1: precisa de m − 1 &gt; 0 (concavidade para cima) e Δ &lt; 0.',
  'Δ = 4(m − 1)² − 12(m − 1) = 4(m − 1)(m − 1 − 3) = 4(m − 1)(m − 4) &lt; 0 ⇒ 1 &lt; m &lt; 4.',
  'Juntando os dois casos: <b>1 ≤ m &lt; 4</b>.'],
 '', 'C) 1 ≤ m &lt; 4',
 'marcar A: resolveu só o caso “parábola” e esqueceu de testar m = 1, quando o coeficiente de x² zera.',
 'coeficiente de x² com parâmetro? Teste separado o valor que zera esse coeficiente.'))

ARTS.append(art(7, 'a', 'Raízes de lados opostos do 1', 'Colégio Naval 2019', 4,
 f'Seja y = mx{sup(2)} + (m − 1)x − 16 um trinômio do 2º grau na variável ‘x’ e com ‘m’ pertencente ao conjunto dos números reais. Sabendo-se que as raízes r{sub(1)} e r{sub(2)} de y são tais que r{sub(1)} &lt; 1 &lt; r{sub(2)}, a soma dos possíveis valores inteiros e distintos de ‘m’ é:',
 [('a','36'),('b','42'),('c','49'),('d','53'),('e','64')],
 'Os m inteiros que deixam o 1 entre as raízes, e a soma deles.',
 'k está entre as raízes ⇔ a·f(k) &lt; 0. Se a &gt; 0, a parábola está abaixo do eixo entre as raízes; se a &lt; 0, acima. Nos dois casos, a e f(k) têm sinais opostos.',
 'f(x) = x² − 5x + 4 (raízes 1 e 4): f(2) = −2 &lt; 0 com a = 1 &gt; 0 ⇒ a·f(2) &lt; 0 ⇒ 2 está entre as raízes ✔. f(5) = 4 ⇒ a·f(5) &gt; 0 ⇒ 5 está fora ✔.',
 ['f(1) = m + (m − 1) − 16 = 2m − 17.',
  'Condição: m·f(1) &lt; 0 ⇒ m(2m − 17) &lt; 0 ⇒ 0 &lt; m &lt; 8,5.',
  'm ≠ 0 já garantido (trinômio do 2º grau). Inteiros: 1, 2, 3, 4, 5, 6, 7, 8.',
  'Soma: 1 + 2 + … + 8 = <b>36</b>.'],
 '', 'A) 36',
 'resolver só f(1) &lt; 0 (dá m &lt; 8,5 e infinitos inteiros negativos) sem multiplicar pelo sinal de a. Com m negativo a parábola vira para baixo e a condição muda.',
 'a·f(k) &lt; 0 resolve “k entre as raízes” sem calcular raiz nenhuma, e já cobre os dois sinais de a.'))

ARTS.append(art(8, 'd', 'Lugar dos vértices', 'Escola Naval 2018', 3,
 f'Seja a família de funções reais f, definidas por f(x) = 2x{sup(2)} + bx + 3, sendo b ∈ ℝ, e seja a função real g, definida pelo lugar geométrico dos pontos extremos das funções f. Sendo assim, o valor de g(7) é:',
 [('a','101'),('b','−101'),('c','95'),('d','−95'),('e','−98')],
 'A curva formada por todos os vértices quando b varia, e o valor dela em x = 7.',
 'escreva o vértice em função de b e <b>elimine o b</b>: isole b na expressão do x<sub>v</sub> e substitua no y<sub>v</sub>.',
 'família x² + bx: vértice (−b/2, −b²/4). Com x = −b/2 ⇒ b = −2x ⇒ y = −(4x²)/4 = −x². Os vértices ficam todos na parábola y = −x².',
 [f'x{sub("v")} = −b/4 e y{sub("v")} = 3 − b²/8 (de −Δ/4a = −(b² − 24)/8).',
  f'Isolando: b = −4x{sub("v")}.',
  f'y{sub("v")} = 3 − 16x{sub("v")}²/8 = 3 − 2x{sub("v")}² ⇒ g(x) = 3 − 2x².',
  'g(7) = 3 − 98 = <b>−95</b>.'],
 table([['b','x<sub>v</sub>','y<sub>v</sub>','3 − 2x<sub>v</sub>²'],['0','0','3','3 ✔'],['−4','1','1','1 ✔'],['−28','7','−95','−95 ✔']]),
 'D) −95',
 'calcular f(7) para algum b em vez do lugar dos vértices. Ou errar o sinal e marcar 95 ou −101 (esquecer o 3 ou somar errado).',
 'lugar geométrico com parâmetro: escreva x e y do ponto em função do parâmetro e elimine-o.'))

ARTS.append(art(9, 'b', 'f e sua inversa', 'EsPCEx 2021', 3,
 f'Considere a função f : [−1, +∞) → [−7, +∞), onde f(x) = x{sup(2)} + 2x − 6. Sabendo que a função f tem uma inversa f{sup("−1")} e sendo I(a, b) o ponto de interseção dos gráficos de f e f{sup("−1")}, a soma a + b pertence ao intervalo',
 [('a','(−∞, 0].'),('b','(0, 5].'),('c','(5, 10].'),('d','(10, 15].'),('e','(15, +∞).')],
 'O ponto em que f encontra sua inversa.',
 'no domínio dado (x ≥ −1, à direita do vértice), f é <b>crescente</b>. Uma função crescente encontra sua inversa sobre a reta y = x. Então basta resolver f(x) = x.',
 'f(x) = x² em [0, +∞) e f<sup>−1</sup>(x) = √x se encontram em (0, 0) e (1, 1): justamente onde x² = x, sobre a reta y = x.',
 ['f é crescente em [−1, +∞) (o vértice é x = −1).',
  'f(x) = x ⇒ x² + 2x − 6 = x ⇒ x² + x − 6 = 0 ⇒ x = 2 ou x = −3.',
  'x = −3 está fora do domínio ⇒ I = (2, 2).',
  'a + b = 4 ∈ <b>(0, 5]</b>.'],
 svgbox('g9', 420, 320, 'Gráfico de f e de sua inversa se encontrando no ponto (2,2) da reta y igual a x', scroll=False),
 'B) (0, 5]',
 'calcular a inversa “na raça” e resolver f(x) = f<sup>−1</sup>(x) com raízes quadradas (dá muito trabalho), ou aceitar x = −3, que está fora do domínio.',
 'gráfico da inversa é o espelho na reta y = x. Se f é crescente, os encontros com a inversa estão em cima dessa reta.'))

ARTS.append(art(10, 'b', 'Função por partes', 'EsPCEx 2026', 5,
 f'Considere as constantes reais a, b, c, m, q, r e s e a função real definida pela sentença:<br>f(x) = 2x{sup(2)} + (s + 1)x + q, se x ≤ 0<br>f(x) = mx + q, se 0 &lt; x &lt; 2<br>f(x) = ax{sup(2)} + bx + c, se x ≥ 2<br>Considere também o gráfico de f:{{FIG}}O valor de f(10) é',
 [('a','27.'),('b','21.'),('c','18.'),('d','24.'),('e','15.')],
 'Montar a última parte da função e calcular f(10).',
 'leia o gráfico peça por peça, da esquerda para a direita. A parte da esquerda dá q, s e r; a reta do meio liga (0, −1) ao pico (2, s); a parábola da direita começa no pico, tem raiz em r e eixo de simetria em x = 4,5.',
 'uma parábola com raízes 3 e 6 é a(x − 3)(x − 6); o eixo fica no meio, em x = 4,5. Se ela passa por (2, 3): a·(−1)·(−4) = 3 ⇒ a = 3/4.',
 ['Esquerda: passa por (0, −1) ⇒ q = −1.',
  'Vértice da esquerda em x = −1: −(s + 1)/(2·2) = −1 ⇒ s = 3.',
  'Mínimo da esquerda: f(−1) = 2 − (3 + 1) − 1 = −3 = −r ⇒ r = 3.',
  'Meio: reta de (0, −1) até (2, s) = (2, 3) ⇒ m = 2 (confere: 2·2 − 1 = 3).',
  'Direita: raiz em r = 3 e eixo em x = 4,5 ⇒ a outra raiz é 6 ⇒ f(x) = a(x − 3)(x − 6). Passa por (2, 3): 4a = 3 ⇒ a = 3/4.',
  'f(10) = (3/4)·7·4 = <b>21</b>.'],
 '<h5>Visual em escala (com os valores encontrados)</h5>' + svgbox('g10', 440, 320, 'Gráfico da função por partes em escala', scroll=False),
 'B) 21',
 'achar que a outra raiz da direita é 4,5 + 4,5 = 9 (o eixo fica no <b>meio</b> das raízes: 3 e 6). Ou ler o pico como sendo a parábola da esquerda e travar no s.',
 'função por partes com gráfico: cada “pedaço” tem poucas incógnitas. Comece pelo pedaço com mais informação (aqui o da esquerda) e use os pontos de emenda para passar para o próximo.',
 fig=img('q10.png', 'Gráfico da função por partes, fora de escala', 420)))

RESUMO = [
 ('1','C','a &gt; 0, c = f(0), b = −2a. a + b + c = f(1), a − b + c = f(−1).'),
 ('2','A','Raízes opostas ⇒ b = 0; reta tocando em um ponto passa pelo vértice.'),
 ('3','D','Pontos na mesma altura são simétricos ao eixo; diagonais do losango se cortam ao meio.'),
 ('4','E','Distância na reta de inclinação m = |Δx|·√(1 + m²).'),
 ('5','E','Imagem em intervalo: pontas + vértice (se estiver dentro).'),
 ('6','C','a &gt; 0 e Δ &lt; 0, mais o caso em que o coeficiente de x² zera.'),
 ('7','A','k entre as raízes ⇔ a·f(k) &lt; 0.'),
 ('8','D','Lugar dos vértices: escreva x<sub>v</sub> e y<sub>v</sub> com o parâmetro e elimine.'),
 ('9','B','f crescente encontra f<sup>−1</sup> na reta y = x: resolva f(x) = x.'),
 ('10','B','Leia o gráfico pedaço por pedaço; eixo de simetria no meio das raízes.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g3');if(!s)return;
  const g=plot(s,{xmin:-1,xmax:13,ymin:-4,ymax:18,ticks:[[4,'4'],[7,'7'],[10,'10']],yticks:[[7,'7'],[16,'16'],[-2,'−2']]},
    [{f:x=>-x*x+14*x-33,cor:'#0d0d0d',w:2}],[]);
  const P=[[4,7],[7,16],[10,7],[7,-2]].map(([x,y])=>g.X(x)+','+g.Y(y)).join(' ');
  el('polygon',{points:P,fill:'rgba(232,200,116,.45)',stroke:'#a67c1f','stroke-width':2},s);
  el('line',{x1:g.X(4),y1:g.Y(7),x2:g.X(10),y2:g.Y(7),stroke:'#1d4f91','stroke-dasharray':'5 4','stroke-width':1.5},s);
  el('line',{x1:g.X(7),y1:g.Y(16),x2:g.X(7),y2:g.Y(-2),stroke:'#1d4f91','stroke-dasharray':'5 4','stroke-width':1.5},s);
  [['A',4,7,-16,4],['B',7,16,6,-6],['C',10,7,6,4],['D',7,-2,6,12]].forEach(([t,x,y,dx,dy])=>{el('circle',{cx:g.X(x),cy:g.Y(y),r:4,fill:'#0d0d0d'},s);el('text',{x:g.X(x)+dx,y:g.Y(y)+dy,'font-size':13,'font-weight':700},s,t);});
  el('text',{x:g.X(7)+8,y:g.Y(11.5),'font-size':12,'font-weight':700,fill:'#1d4f91'},s,'BD = 18');
  el('text',{x:g.X(8.2),y:g.Y(7)-6,'font-size':12,'font-weight':700,fill:'#1d4f91'},s,'AC = 6');
})();
(function(){const s=document.getElementById('g9');if(!s)return;
  const fi=x=>-1+Math.sqrt(x+7);
  plot(s,{xmin:-8,xmax:5,ymin:-8,ymax:5,ticks:[[2,'2'],[-7,'−7']],yticks:[[2,'2'],[-7,'−7']]},
    [{f:x=>x*x+2*x-6,de:-1,cor:'#a67c1f',rot:[0.4,4,'f']},{f:fi,de:-7,cor:'#1d4f91',rot:[3.2,0.5,'f⁻¹']},{f:x=>x,cor:'#6b6b6b',dash:'5 4',w:1.5,rot:[-6.5,-5.2,'y = x']}],
    [[2,2,'I(2, 2)','#1f7a4d']]);
})();
(function(){const s=document.getElementById('g10');if(!s)return;
  const f=x=>x<=0?2*x*x+4*x-1:(x<2?2*x-1:0.75*(x-3)*(x-6));
  plot(s,{xmin:-3,xmax:7.5,ymin:-4,ymax:5,ticks:[[-1,'−1'],[2,'2'],[3,'3'],[4.5,'4,5'],[6,'6']],yticks:[[3,'3 = s'],[-3,'−3 = −r'],[-1,'−1']]},
    [{f:f,cor:'#7a3db8'}],[[-1,-3,''],[0,-1,''],[2,3,'(2, 3)'],[3,0,''],[6,0,''],[4.5,-1.6875,'']]);
})();
'''
