from gab import *
from figuras import box, HELP

PASTA = 'circunferencia-aprofundamento'
KEY = 'circ-aprof-respostas'
TITULO = 'Circunferência'
CURTO = 'Circunferência'
PAGE_TITLE = 'Circunferência – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Circunferência (aprofundamento): achar centro e raio, completar quadrados, corda, ponto médio, interseção de circunferências e regiões do plano, com figura e passo a passo.'
BANCAS = 'ESA · EsPCEx · AFA · ITA'
RODAPE = 'Questões de concursos (ESA, EsPCEx, AFA, ITA) e autoral. Todas as figuras foram desenhadas em escala.'

LADDER = [
 (1, 'Quando a equação é circunferência', 'EsPCEx 2021 · coeficientes e raio', 2),
 (2, 'Distância o triplo da outra', 'ESA 2015 · transformar frase em equação', 3),
 (3, 'Julgar afirmações', 'AFA 2024 · centro, raio e desenho', 3),
 (4, 'Circunferência concêntrica', 'EsPCEx 2014 · mesmo centro, outro raio', 2),
 (5, 'Reta que corta: área do triângulo', 'Autoral · distância do centro à corda', 3),
 (6, 'Corda pelo ponto médio', 'ITA 1996 · raio perpendicular à corda', 3),
 (7, 'Reta pelos pontos de interseção', 'AFA 1990 · subtrair as equações', 3),
 (8, 'Disco e semiplano', 'AFA 2005 · retas tangentes', 4),
]

KIT = [
 tool('O que é uma circunferência', 'todos os pontos à mesma distância do centro',
      'O centro é C e essa distância é o raio r. É o desenho do compasso: a ponta seca fica em C e a abertura é r.',
      'centro (0, 0) e raio 5: o ponto (3, 4) está nela, pois √(3² + 4²) = 5.'),
 tool('Equação reduzida', '(x − a)² + (y − b)² = r²',
      'Centro (a, b) e raio r. É só a distância entre dois pontos (Pitágoras) escrita sem a raiz. Cuidado: os sinais do centro aparecem <b>trocados</b> dentro dos parênteses, e o número da direita é r², não r.',
      '(x − 2)² + (y + 3)² = 16: centro (2, −3) e raio 4.'),
 tool('Completar quadrados', 'x² − 2ax = (x − a)² − a²',
      'Serve para achar centro e raio quando a equação vem aberta. Pegue a <b>metade</b> do número que acompanha x: ela vai dentro do parêntese, e o quadrado dela é somado dos dois lados. Faça o mesmo com y. Questões 1 a 5.',
      'x² + y² − 4x + 2y − 4 = 0 ⇒ (x² − 4x + 4) + (y² + 2y + 1) = 4 + 4 + 1 ⇒ (x − 2)² + (y + 1)² = 9: centro (2, −1), raio 3.'),
 tool('Quando é circunferência?', 'x² e y² com o mesmo coeficiente, e sem termo xy',
      'Além disso, depois de completar quadrados, o lado direito (r²) tem que dar positivo. Questão 1.',
      '3x² + 3y² − 12 = 0 é (dividindo por 3, x² + y² = 4). Já x² + 2y² = 4 não é: os coeficientes são diferentes.'),
 tool('Ponto e circunferência', 'compare a distância até o centro com r',
      'Distância menor que r: dentro. Igual: em cima da circunferência. Maior: fora. Questão 3.',
      'centro (0, 0), raio 5: o ponto (1, 2) tem distância √5 ≈ 2,2 &lt; 5, então está dentro.'),
 tool('Reta e circunferência', 'compare d (do centro até a reta) com r',
      'd &lt; r: corta em 2 pontos (secante). d = r: encosta em 1 ponto (tangente). d &gt; r: não toca. A distância do centro à reta é |a·x₀ + b·y₀ + c| / √(a² + b²), a mesma da lista de Ponto e Reta. Questões 5 e 8.',
      'x² + y² = 4 e a reta y = 2: o centro está a 2 da reta e r = 2, então é tangente.'),
 tool('Centro e corda', 'r² = d² + (metade da corda)²',
      'Corda é o segmento que liga dois pontos da circunferência. A perpendicular que sai do centro bate no <b>meio</b> da corda e forma um triângulo retângulo cuja hipotenusa é o raio. Questões 5 e 6.',
      'raio 13 e corda a 5 do centro: metade da corda = √(169 − 25) = 12, corda inteira = 24.'),
]

ARTS = []

ARTS.append(art(1, 'b', 'Quando a equação é circunferência', 'EsPCEx 2021', 2,
 'Sabendo-se que a equação 2x² + ay² − bxy − 4x + 8y + c = 0 representa uma circunferência de raio 3, a soma a + b + c é igual a',
 [('a','−10.'),('b','−6.'),('c','−2.'),('d','2.'),('e','6.')],
 'Os valores de a, b e c para a equação ser uma circunferência de raio 3, e depois a soma deles.',
 'a “cara” da equação já entrega a e b: numa circunferência, x² e y² têm o <b>mesmo coeficiente</b> e <b>não existe termo xy</b>. O c sai do raio, completando quadrados.',
 '5x² + ay² − bxy = 20 é circunferência só se a = 5 e b = 0. Fica 5x² + 5y² = 20 ⇒ x² + y² = 4, de raio 2.',
 ['<b>Achar a:</b> o coeficiente de x² é 2, então o de y² também é 2 ⇒ <b>a = 2</b>.',
  '<b>Achar b:</b> não pode sobrar xy ⇒ <b>b = 0</b>.',
  '<b>Arrumar a equação:</b> 2x² + 2y² − 4x + 8y + c = 0. Dividindo tudo por 2: x² + y² − 2x + 4y + c/2 = 0.',
  '<b>Separar x de y</b> e passar o número para o outro lado: (x² − 2x) + (y² + 4y) = −c/2.',
  '<b>Completar quadrados:</b> metade de −2 é −1, cujo quadrado é 1. Metade de 4 é 2, cujo quadrado é 4. Some 1 e 4 <b>dos dois lados</b>: (x² − 2x + 1) + (y² + 4y + 4) = −c/2 + 1 + 4.',
  'Cada parêntese virou um quadrado: (x − 1)² + (y + 2)² = 5 − c/2. O centro é (1, −2) e o lado direito é r².',
  '<b>Usar o raio 3:</b> r² = 9 ⇒ 5 − c/2 = 9 ⇒ c/2 = −4 ⇒ <b>c = −8</b>.',
  'a + b + c = 2 + 0 − 8 = <b>−6</b>.'],
 box('g1', 380, 8, 8, 'Circunferência de centro 1, menos 2 e raio 3'),
 'B) −6.',
 'completar quadrados sem dividir por 2 antes, ou igualar o lado direito a 3 em vez de 9 (lá mora o r², não o r).',
 'antes de completar quadrados, deixe x² e y² com coeficiente 1.'))

ARTS.append(art(2, 'a', 'Distância o triplo da outra', 'ESA 2015', 3,
 'Em um sistema de coordenadas cartesianas no plano, considere os pontos O(0,0) e A(8,0). A equação do conjunto dos pontos P(x,y) desse plano sabendo que a distância de O a P é o triplo da distância de P a A, é uma',
 [('a','circunferência de centro (9,0) e raio 3.'),('b','elipse de focos (6,0) e (12,0), e eixo menor 6.'),('c','hipérbole de focos (3,0) e (15,0), e eixo real 6.'),('d','parábola de vértice (9,3), que intercepta o eixo das abscissas nos pontos (6,0) e (12,0).'),('e','reta que passa pelos pontos (6,0) e (9,3).')],
 'Que figura é formada por todos os pontos P que ficam 3 vezes mais longe de O do que de A.',
 'não precisa adivinhar a figura. Chame P de (x, y), <b>escreva a frase como equação</b> (OP = 3·PA) e arrume. A equação final mostra que figura é.',
 'pontos do eixo x com distância até 0 igual ao dobro da distância até 3: x = 2 serve (2 = 2·1) e x = 6 também (6 = 2·3).',
 ['<b>Escrever as distâncias:</b> OP = √(x² + y²) e PA = √((x − 8)² + y²).',
  '<b>Traduzir a frase:</b> OP = 3·PA ⇒ √(x² + y²) = 3·√((x − 8)² + y²).',
  '<b>Elevar ao quadrado</b> para sumir com as raízes (o 3 vira 9): x² + y² = 9·[(x − 8)² + y²].',
  '<b>Abrir:</b> (x − 8)² = x² − 16x + 64. Então x² + y² = 9x² − 144x + 576 + 9y².',
  '<b>Juntar tudo de um lado:</b> 8x² + 8y² − 144x + 576 = 0. Dividindo por 8: x² + y² − 18x + 72 = 0. Já dá para ver que é circunferência: x² e y² com o mesmo coeficiente e sem xy.',
  '<b>Completar quadrado em x:</b> metade de −18 é −9, quadrado 81. (x² − 18x + 81) + y² = −72 + 81 ⇒ <b>(x − 9)² + y² = 9</b>.',
  'Centro (9, 0) e raio 3.',
  'Conferindo com dois pontos dela: (6, 0) está a 6 de O e a 2 de A, e 6 = 3·2 ✔. O ponto (12, 0) está a 12 de O e a 4 de A, e 12 = 3·4 ✔.'],
 box('g2', 430, 14, 8, 'Circunferência de centro 9, 0 e raio 3, com P ligado a O e a A'),
 'A) circunferência de centro (9,0) e raio 3.',
 'elevar ao quadrado e esquecer de elevar o 3 (tem que virar 9).',
 'para checar rápido, teste os pontos do eixo x: só (6, 0) e (12, 0) servem. Eles são as pontas do diâmetro, então o centro é o meio, (9, 0), e o raio é 3.'))

ARTS.append(art(3, 'c', 'Julgar afirmações', 'AFA 2024', 3,
 'Dada a circunferência λ de equação x² + y² − 6x − 10y + 30 = 0, é correto afirmar que',
 [('a','P(4, 3) é interior a λ.'),('b','λ está inscrita num quadrado, cuja área é igual a 12 unidades de área.'),('c','a soma das coordenadas do ponto de ordenada mínima de λ é igual a 6.'),('d','λ está circunscrita a um triângulo equilátero de lado 3√3 unidades de comprimento.')],
 'A única afirmação verdadeira.',
 'ache <b>centro e raio</b> primeiro e faça o desenho. Com os dois na mão, cada alternativa vira uma continha.',
 'centro (0, 0) e raio 1: o ponto mais baixo é (0, −1), o quadrado em volta tem lado 2 e área 4.',
 ['<b>Centro e raio:</b> (x² − 6x + 9) + (y² − 10y + 25) = −30 + 9 + 25 ⇒ (x − 3)² + (y − 5)² = 4. Centro <b>C(3, 5)</b> e raio <b>2</b>.',
  '<b>A)</b> Distância de P(4, 3) até C: √((4 − 3)² + (3 − 5)²) = √(1 + 4) = √5 ≈ 2,24. É maior que 2, então P está <b>fora</b>. Falsa.',
  '<b>B)</b> “Inscrita no quadrado” quer dizer que ela está dentro, encostando nos 4 lados. O lado do quadrado é o diâmetro, 4, e a área é 4² = 16, não 12. Falsa.',
  '<b>C)</b> “Ordenada mínima” é o menor y, ou seja, o ponto <b>mais baixo</b>. Saindo do centro e descendo um raio: (3, 5 − 2) = (3, 3). Soma: 3 + 3 = 6. <b>Verdadeira.</b>',
  '<b>D)</b> “Circunscrita ao triângulo” quer dizer que ela passa pelos 3 vértices. No triângulo equilátero de lado L, a altura é L√3/2 e o centro fica a 2/3 dela de cada vértice, então r = L√3/3. Com r = 2: L = 6/√3 = 2√3, não 3√3. Falsa.'],
 box('g3', 360, 7, 8, 'Circunferência de centro 3, 5 e raio 2 com o ponto mais baixo 3, 3 e o quadrado em volta'),
 'C) a soma é 6.',
 'confundir inscrita (dentro) com circunscrita (em volta), ou achar que P está dentro porque parece perto. Sempre compare a distância com o raio.',
 'pontos extremos saem do centro andando um raio: para baixo e para cima muda o y (y − r, y + r); para a esquerda e para a direita muda o x (x − r, x + r).'))

ARTS.append(art(4, 'b', 'Circunferência concêntrica', 'EsPCEx 2014', 2,
 'Sejam dados a circunferência λ: x² + y² + 4x + 10y + 25 = 0 e o ponto P, que é simétrico de (−1, 1) em relação ao eixo das abscissas. Determine a equação da circunferência concêntrica à λ e que passa pelo ponto P.',
 [('a','λ: x² + y² + 4x + 10y + 16 = 0'),('b','λ: x² + y² + 4x + 10y + 12 = 0'),('c','λ: x² − y² + 4x − 5y + 16 = 0'),('d','λ: x² + y² − 4x − 5y + 12 = 0'),('e','λ: x² − y² − 4x − 10y − 17 = 0')],
 'A equação da circunferência de mesmo centro que λ e que passa por P.',
 '<b>concêntrica</b> = mesmo centro. O centro vem de λ, e o raio novo é a distância do centro até P. O eixo x funciona como espelho: o simétrico troca só o sinal do y.',
 'simétrico de (2, 5) em relação ao eixo x: (2, −5). Mesma distância do eixo, só que do outro lado.',
 ['<b>Ponto P:</b> refletir (−1, 1) no eixo das abscissas (eixo x) troca o sinal de y ⇒ <b>P(−1, −1)</b>.',
  '<b>Centro de λ:</b> (x² + 4x + 4) + (y² + 10y + 25) = −25 + 4 + 25 ⇒ (x + 2)² + (y + 5)² = 4. Centro <b>C(−2, −5)</b> (o raio de λ é 2, mas não vamos usar).',
  '<b>Raio novo ao quadrado:</b> é a distância de C até P, ao quadrado: (−1 + 2)² + (−1 + 5)² = 1 + 16 = 17.',
  '<b>Equação nova:</b> (x + 2)² + (y + 5)² = 17.',
  '<b>Abrir para comparar com as alternativas:</b> x² + 4x + 4 + y² + 10y + 25 − 17 = 0 ⇒ <b>x² + y² + 4x + 10y + 12 = 0</b>.',
  'Conferindo com P(−1, −1): 1 + 1 − 4 − 10 + 12 = 0 ✔.'],
 box('g4', 380, 10, 12, 'Duas circunferências de centro menos 2, menos 5: a original de raio 2 e a nova passando por P'),
 'B) x² + y² + 4x + 10y + 12 = 0',
 'refletir no eixo errado (trocar o sinal do x) ou usar o próprio (−1, 1) em vez do simétrico.',
 'concêntricas têm a equação igual, mudando só o número solto: x² + y² + 4x + 10y + k = 0. Colocando P: 1 + 1 − 4 − 10 + k = 0 ⇒ k = 12. Pronto.'))

ARTS.append(art(5, 'b', 'Reta que corta: área do triângulo', 'Autoral', 3,
 'A reta r: 3x + 4y − 26 = 0 intersecta a circunferência λ: x² + y² − 2x − 4y − 20 = 0 nos pontos A e B. Sendo C o centro de λ, a área do triângulo ABC é',
 [('a','6'),('b','12'),('c','15'),('d','20'),('e','24')],
 'A área do triângulo com vértices no centro e nos dois pontos onde a reta corta a circunferência.',
 'não precisa achar A e B. A base é a corda AB e a altura é a distância do centro até a reta. A altura divide o triângulo em <b>dois triângulos retângulos iguais</b>, com o raio como hipotenusa.',
 'raio 10 e reta a 6 do centro: metade da corda = √(100 − 36) = 8, corda 16, área = 16·6/2 = 48.',
 ['<b>Centro e raio:</b> (x² − 2x + 1) + (y² − 4y + 4) = 20 + 1 + 4 ⇒ (x − 1)² + (y − 2)² = 25. Centro <b>C(1, 2)</b> e raio <b>5</b>.',
  '<b>Altura:</b> distância de C até r = |3·1 + 4·2 − 26| / √(3² + 4²) = |−15|/5 = <b>3</b>.',
  '<b>Metade da corda:</b> no triângulo retângulo, a hipotenusa é o raio 5 e um cateto é 3 ⇒ o outro é √(25 − 9) = √16 = 4.',
  '<b>Corda inteira:</b> AB = 2·4 = 8.',
  '<b>Área:</b> base × altura / 2 = 8·3/2 = <b>12</b>.',
  'Se quiser ver os pontos: A(6, 2) e B(−2/5, 34/5). Os dois satisfazem a reta e a circunferência.'],
 box('g5', 390, 12, 12, 'Triângulo ABC com raio 5, altura 3 e metade da corda 4'),
 'B) 12',
 'usar 4 como base (é só metade da corda), o que dá 6, a alternativa A.',
 'corda na circunferência: procure o triângulo retângulo com raio, distância e meia corda. Aqui é o famoso 3, 4, 5.'))

ARTS.append(art(6, 'c', 'Corda pelo ponto médio', 'ITA 1996', 3,
 'Sabendo que o ponto (2, 1) é ponto médio de uma corda AB da circunferência (x − 1)² + y² = 4, então a equação da reta que contém A e B é dada por:',
 [('a','y = 2x − 3'),('b','y = x − 1'),('c','y = −x + 3'),('d','y = (3/2)x − 2'),('e','y = −(1/2)x + 2')],
 'A equação da reta que passa por A e B.',
 'já temos um ponto da reta, o M(2, 1). Falta a inclinação. O segmento que liga o <b>centro ao meio da corda é perpendicular à corda</b>: ache a inclinação dele, inverta e troque o sinal.',
 'centro (0, 0) e meio da corda (0, 3): o segmento do centro até o meio é vertical, então a corda é horizontal, y = 3.',
 ['<b>Centro:</b> (x − 1)² + y² = 4 ⇒ C(1, 0) e raio 2.',
  '<b>Por que é perpendicular?</b> CA = CB (os dois são raios), então o triângulo CAB é isósceles. Num isósceles, a linha do vértice até o meio da base faz 90° com a base.',
  '<b>Inclinação de CM:</b> de C(1, 0) até M(2, 1): (1 − 0)/(2 − 1) = 1.',
  '<b>Inclinação da corda:</b> inverte e troca o sinal ⇒ m = −1.',
  '<b>Reta por M(2, 1):</b> y − 1 = −1·(x − 2) ⇒ <b>y = −x + 3</b>.',
  'Conferindo: (1, 2) e (3, 0) estão na reta e na circunferência, e o ponto médio deles é (2, 1) ✔.'],
 box('g6', 380, 6, 6, 'Corda AB com ponto médio M e o segmento do centro até M perpendicular a ela'),
 'C) y = −x + 3',
 'marcar B, y = x − 1: essa é a reta que passa pelo centro e por M, não a da corda.',
 'não adianta testar o ponto (2, 1): as cinco retas passam por ele. Quem decide é a inclinação.'))

ARTS.append(art(7, 'd', 'Reta pelos pontos de interseção', 'AFA 1990', 3,
 'A equação da reta que passa pelos pontos de interseção das circunferências: x² + y² − 2x − 2y = 0 e x² + y² − 3x + y − 4 = 0 é:',
 [('a','x + 3y + 4 = 0'),('b','x + 3y − 4 = 0'),('c','x − 3y − 4 = 0'),('d','x − 3y + 4 = 0')],
 'A reta que passa pelos dois pontos onde as circunferências se cruzam.',
 'um ponto de interseção satisfaz <b>as duas</b> equações, então satisfaz também a <b>diferença</b> entre elas. Subtraindo, x² e y² somem e sobra uma equação de reta, que passa pelos dois pontos.',
 'x² + y² = 4 e x² + y² − 4x = 0. Subtraindo: 4x = 4 ⇒ x = 1, a reta vertical que passa pelos dois cruzamentos.',
 ['<b>Montar a subtração:</b> (x² + y² − 2x − 2y) − (x² + y² − 3x + y − 4) = 0 − 0.',
  '<b>Trocar os sinais do segundo parêntese:</b> x² + y² − 2x − 2y − x² − y² + 3x − y + 4 = 0.',
  '<b>Juntar:</b> x² some, y² some; −2x + 3x = x; −2y − y = −3y. Sobra <b>x − 3y + 4 = 0</b>.',
  '<b>Por que essa é a reta certa?</b> Os dois pontos de cruzamento zeram as duas equações, então zeram a diferença. E por dois pontos passa uma única reta.',
  'Conferindo com (2, 2): 1ª: 4 + 4 − 4 − 4 = 0 ✔; 2ª: 4 + 4 − 6 + 2 − 4 = 0 ✔; reta: 2 − 6 + 4 = 0 ✔. O outro ponto é (−2/5, 6/5).'],
 box('g7', 390, 7, 7, 'Duas circunferências e a reta que passa pelos dois pontos de interseção'),
 'D) x − 3y + 4 = 0',
 'errar o sinal ao subtrair: o menos na frente do parêntese troca o sinal de <b>todos</b> os termos de dentro.',
 'viu “reta pelos pontos de interseção de duas circunferências”? Subtraia as equações, sem achar os pontos.'))

ARTS.append(art(8, 'b', 'Disco e semiplano', 'AFA 2005', 4,
 'Dados os conjuntos A e B, tais que<br>A = {(x, y) ∈ ℝ² | x² + y² ≤ 9}<br>B = {(x, y) ∈ ℝ² | x − y ≤ m, m ∈ ℝ}<br>É correto afirmar que',
 [('a','A e B são disjuntos se m = −3√2'),('b','A ∩ B ≠ Ø se m ≥ 3√2'),('c','A é subconjunto de B se |m| &lt; 3√2'),('d','A e B nunca terão apenas um ponto comum.')],
 'A afirmação verdadeira sobre as duas regiões do plano.',
 'A é um <b>disco</b> (a circunferência de raio 3 com o miolo). B é um <b>semiplano</b>: tudo que fica de um lado da reta x − y = m, com a própria reta. Mudando m, a reta desliza. Os momentos importantes são quando ela <b>encosta</b> no disco.',
 'disco de raio 1 e região x ≤ m: com m = −1 encosta num ponto só; com m = 0 pega metade do disco; com m = 1 pega o disco inteiro.',
 ['<b>De que lado fica B?</b> x − y ≤ m é o mesmo que y ≥ x − m: a reta e tudo que está <b>acima</b> dela. Quanto maior m, mais a reta desce e maior fica B.',
  '<b>Quando a reta encosta no disco?</b> Quando a distância do centro (0, 0) até x − y − m = 0 é igual ao raio 3: |0 − 0 − m| / √(1² + 1²) = 3 ⇒ |m| = 3√2 ⇒ m = 3√2 ou m = −3√2.',
  '<b>m = −3√2:</b> a reta encosta por cima do disco, e B fica acima dela. Em comum há exatamente <b>um ponto</b>, o de tangência.',
  '<b>m = 3√2:</b> a reta encosta por baixo e B pega o disco <b>inteiro</b>.',
  '<b>A)</b> Disjuntos = nenhum ponto em comum. Em m = −3√2 há um. Falsa.',
  '<b>B)</b> Se m ≥ 3√2, o disco inteiro está em B, então a interseção é o próprio A, que não é vazio. <b>Verdadeira.</b>',
  '<b>C)</b> Com |m| &lt; 3√2 a reta corta o disco e deixa um pedaço de fora. Exemplo: m = 0 e o ponto (3, 0), que está em A, mas 3 − 0 ≤ 0 é falso. Falsa.',
  '<b>D)</b> Em m = −3√2 há exatamente um ponto comum. Falsa.'],
 box('g8', 390, 12, 12, 'Disco de raio 3 entre as duas retas tangentes x menos y igual a mais ou menos 3 raiz de 2'),
 'B) A ∩ B ≠ Ø se m ≥ 3√2',
 'achar que a B está errada porque a interseção também existe para outros valores de m. Ela diz “se”, não “somente se”: basta valer para m ≥ 3√2.',
 'para saber o lado de uma desigualdade, teste a origem: 0 − 0 ≤ m só vale quando m ≥ 0.'))

RESUMO = [
 ('1','B','Mesmo coeficiente em x² e y², sem xy; o lado direito é r², não r.'),
 ('2','A','Traduza a frase em equação (OP = 3·PA) e complete quadrados.'),
 ('3','C','Centro e raio primeiro; o ponto mais baixo é o centro descendo um raio.'),
 ('4','B','Concêntricas: só muda o número solto da equação.'),
 ('5','B','Raio, distância e meia corda formam triângulo retângulo (3, 4, 5).'),
 ('6','C','O segmento do centro ao meio da corda é perpendicular a ela.'),
 ('7','D','Subtraia as equações: sobra a reta dos pontos de interseção.'),
 ('8','B','Disco e semiplano: ache quando a reta fica tangente (d = r).'),
]

SCRIPT = HELP + r'''
fig('g1',{xmin:-3,xmax:5,ymin:-6,ymax:2,ticks:[[1,'1'],[4,'4']],yticks:[[-2,'−2']]},[],(g,s)=>{
  circ(g,s,1,-2,3,AZ);seg(g,s,[1,-2],[4,-2],VM,'',2.6);txt(g,s,2.1,-1.75,'raio 3',VM);pt(g,s,1,-2,'C(1, −2)',PR,-26,20);
  txt(g,s,-2.9,1.45,'(x − 1)² + (y + 2)² = 9',AZ);});
fig('g2',{xmin:-1,xmax:13,ymin:-4,ymax:4,ticks:[[6,'6'],[12,'12']],yticks:[[3,'3']]},[],(g,s)=>{
  circ(g,s,9,0,3,AZ);seg(g,s,[0,0],[9,3],OU,'',2.4);seg(g,s,[8,0],[9,3],VE,'',2.4);
  txt(g,s,3,1.9,'OP (o triplo)',OU,'middle');txt(g,s,8.75,1.3,'PA',VE);
  pt(g,s,0,0,'O',PR,-14,16);pt(g,s,8,0,'A(8, 0)',VE,-34,-9);pt(g,s,9,0,'centro (9, 0)',AZ,-4,18);pt(g,s,9,3,'P',VM,6,-8);pt(g,s,6,0,'',RX);pt(g,s,12,0,'',RX);});
fig('g3',{xmin:0,xmax:7,ymin:0,ymax:8,ticks:[[3,'3'],[5,'5']],yticks:[[3,'3'],[5,'5'],[7,'7']]},[],(g,s)=>{
  [[[1,3],[5,3]],[[5,3],[5,7]],[[5,7],[1,7]],[[1,7],[1,3]]].forEach(l=>seg(g,s,l[0],l[1],CI,'5 4',1.6));
  circ(g,s,3,5,2,AZ);seg(g,s,[3,5],[3,3],VM,'',2.6);txt(g,s,3.15,3.9,'desce 2',VM);
  pt(g,s,3,5,'C(3, 5)');pt(g,s,3,3,'(3, 3) mais baixo',VM,-70,19);pt(g,s,4,3,'P(4, 3) fora',VE,8,19);txt(g,s,3,7.25,'quadrado de lado 4',CI,'middle');});
fig('g4',{xmin:-7,xmax:3,ymin:-10,ymax:2,ticks:[[-2,'−2']],yticks:[[-5,'−5']]},[],(g,s)=>{
  circ(g,s,-2,-5,Math.sqrt(17),AZ);circ(g,s,-2,-5,2,CI,.08,'5 4');seg(g,s,[-1,1],[-1,-1],RX,'4 4',1.8);seg(g,s,[-2,-5],[-1,-1],VM,'',2.6);
  txt(g,s,-1.05,-2.6,'√17',VM);pt(g,s,-2,-5,'C(−2, −5)',PR,-30,20);pt(g,s,-1,1,'(−1, 1)',RX,-52,-4);pt(g,s,-1,-1,'P(−1, −1)',VM,9,-6);
  txt(g,s,-2,-7.45,'λ (raio 2)',CI,'middle');txt(g,s,-2,-9.7,'(x + 2)² + (y + 5)² = 17',AZ,'middle');});
fig('g5',{xmin:-5,xmax:7,ymin:-4,ymax:8,ticks:[[1,'1'],[6,'6']],yticks:[[2,'2']]},[{f:x=>(26-3*x)/4,cor:OU}],(g,s)=>{
  const C=[1,2],A=[6,2],B=[-.4,6.8],M=[2.8,4.4];circ(g,s,1,2,5,AZ,.06);area(g,s,[A,B,C],VE,.2);seg(g,s,A,B,VM,'',3);seg(g,s,C,A,AZ,'',2.2);seg(g,s,C,B,AZ,'',2.2);seg(g,s,C,M,VE,'5 4',2.2);
  reto(g,s,M,[4,-3],[-3,-4],VE,.5);txt(g,s,1.35,3.4,'3',VE);txt(g,s,4.6,3.5,'4',VM);txt(g,s,1.4,6,'4',VM);txt(g,s,3.5,1.35,'5',AZ);
  pt(g,s,1,2,'C(1, 2)',PR,-32,19);pt(g,s,6,2,'A',VM,8,-4);pt(g,s,-.4,6.8,'B',VM,-18,-4);pt(g,s,2.8,4.4,'',VE);txt(g,s,2.5,7.4,'3x + 4y − 26 = 0',OU);});
fig('g6',{xmin:-2,xmax:4,ymin:-3,ymax:3,ticks:[],yticks:[[1,'1'],[2,'2']]},[{f:x=>3-x,cor:VM}],(g,s)=>{
  circ(g,s,1,0,2,AZ);seg(g,s,[1,0],[1,2],CI,'4 4',1.6);seg(g,s,[1,0],[2,1],AZ,'',2.6);reto(g,s,[2,1],[-1,-1],[1,-1],AZ,.22);
  pt(g,s,1,0,'C(1, 0)',PR,-22,19);pt(g,s,2,1,'M(2, 1)',AZ,9,-5);pt(g,s,1,2,'A(1, 2)',VM,8,-8);pt(g,s,3,0,'B(3, 0)',VM,7,-8);
  txt(g,s,-1.9,2.6,'y = −x + 3',VM);txt(g,s,1.08,.85,'raio',CI);});
fig('g7',{xmin:-2,xmax:5,ymin:-3,ymax:4,ticks:[[1,'1'],[2,'2']],yticks:[[1,'1'],[2,'2']]},[{f:x=>(x+4)/3,cor:VM}],(g,s)=>{
  circ(g,s,1,1,Math.SQRT2,AZ,.12);circ(g,s,1.5,-.5,Math.sqrt(6.5),OU,.08);
  pt(g,s,2,2,'(2, 2)',VM,-8,-12);pt(g,s,-.4,1.2,'(−2/5, 6/5)',VM,-66,-14);txt(g,s,2.7,3.05,'x − 3y + 4 = 0',VM);txt(g,s,1,.5,'1ª',AZ,'middle');txt(g,s,2.6,-2,'2ª',OU);});
fig('g8',{xmin:-6,xmax:6,ymin:-6,ymax:6,ticks:[[3,'3']],yticks:[[3,'3']]},[{f:x=>x+3*Math.SQRT2,cor:VM},{f:x=>x-3*Math.SQRT2,cor:OU}],(g,s)=>{
  const k=3*Math.SQRT2,t=3/Math.SQRT2;area(g,s,[[-6,-6+k],[6-k,6],[-6,6]],VM,.12);circ(g,s,0,0,3,AZ,.18);
  pt(g,s,-t,t,'',VM);pt(g,s,t,-t,'',OU);txt(g,s,-5.8,5.3,'m = −3√2: B é',VM);txt(g,s,-5.8,4.6,'só esta parte',VM);
  txt(g,s,5.8,-3.3,'m = 3√2: B é tudo',OU,'end');txt(g,s,5.8,-4,'acima desta reta',OU,'end');txt(g,s,-1.2,-1.3,'disco A',AZ,'middle');});
'''
