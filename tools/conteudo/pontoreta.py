from gab import *

PASTA = 'ponto-reta-aprofundamento'
KEY = 'pr-aprof-respostas'
TITULO = 'Ponto e Reta'
CURTO = 'Ponto e Reta'
PAGE_TITLE = 'Ponto e Reta – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Ponto e Reta (aprofundamento): coeficiente angular, retas paralelas e perpendiculares, ortocentro, distância de ponto a reta, mediatriz, bissetrizes, reflexão e região do plano, tudo com figura e passo a passo.'
BANCAS = 'EsPCEx · AFA · ITA · EsFCEx · autorais'
RODAPE = 'Questões de concursos (EsPCEx, AFA, ITA, EsFCEx) e autorais. Todas as figuras foram desenhadas em escala.'

def box(id_, w, xr, yr, label):
    """svg com a mesma escala em x e em y (ângulos retos aparecem retos)."""
    h = round(56 + (w - 56) * yr / xr)
    return svgbox(id_, w, h, label, scroll=False)

def sq(x): return f'{x}<sup>2</sup>'

LADDER = [
 (1, 'Perpendicular + área com os eixos', 'EsPCEx 2025 · m₁·m₂ = −1', 2),
 (2, 'Ortocentro', 'ITA 1978 (adaptada) · encontro de duas alturas', 3),
 (3, 'Posição relativa com parâmetro', 'AFA 2018 · comparar coeficientes', 3),
 (4, 'Máximo de 2x + 3y numa região', 'Autoral · o máximo mora num vértice', 3),
 (5, 'Pontos a 2 unidades de uma reta', 'Autoral · fórmula da distância com módulo', 3),
 (6, 'Mediatriz e distância', 'EsPCEx 2016 · ponto médio + perpendicular', 3),
 (7, 'Bissetrizes', 'Autoral · mesma distância das duas retas', 4),
 (8, 'Menor PA + PB', 'EsPCEx 2014 (adaptada) · espelhar um ponto', 4),
 (9, 'Retas a 45°', 'Autoral · tangente do ângulo entre retas', 4),
 (10, 'Retas a 2 de P e a 3 de Q', 'EsFCEx 2022 · circunferências tangentes', 4),
]

KIT = [
 tool('Coeficiente angular m', 'm = Δy/Δx = (y₂ − y₁)/(x₂ − x₁)',
      'É a <b>inclinação</b>: quanto y muda quando x anda 1. m &gt; 0 sobe, m &lt; 0 desce, m = 0 é horizontal; reta vertical não tem m. Em y = mx + n, o m é o número que multiplica x e o n é onde a reta corta o eixo y. Em ax + by + c = 0, isole y: m = −a/b.',
      'A(1, 2) e B(3, 8): m = (8 − 2)/(3 − 1) = 3. Andou 1 para a direita, subiu 3.'),
 tool('Equação da reta', 'y − y₀ = m(x − x₀)',
      'Com um ponto (x₀, y₀) e a inclinação m, a reta está pronta. Questões 2, 6 e 9.',
      'Passa por (2, 1) com m = 3: y − 1 = 3(x − 2) ⇒ y = 3x − 5, ou 3x − y − 5 = 0.'),
 tool('Paralelas e perpendiculares', 'paralelas: m₁ = m₂  ·  perpendiculares: m₁·m₂ = −1',
      'Perpendicular = “inverte e troca o sinal” do m. Atalho: a perpendicular a ax + by + c = 0 tem a forma bx − ay + k = 0. Questões 1, 2, 3 e 6.',
      'y = 2x + 1 e y = −x/2 + 4 são perpendiculares: 2·(−1/2) = −1.'),
 tool('Ponto médio e distância', 'M = ((x₁ + x₂)/2, (y₁ + y₂)/2)  ·  d = √[(Δx)² + (Δy)²]',
      'A distância é o Pitágoras dos “degraus” Δx e Δy. Questões 5, 6 e 8.',
      'A(1, 1) e B(4, 5): M = (2,5; 3) e d = √(3² + 4²) = 5.'),
 tool('Distância de ponto a reta', 'd = |a·x₀ + b·y₀ + c| / √(a² + b²)',
      'Reta na forma ax + by + c = 0, ponto (x₀, y₀). É a menor distância, medida na perpendicular. Questões 5, 6, 7, 9 e 10.',
      'P(1, 2) e 3x + 4y − 1 = 0: |3 + 8 − 1|/√25 = 10/5 = 2.'),
 tool('Lado da reta', 'sinal de a·x₀ + b·y₀ + c',
      'Pontos do mesmo lado da reta dão o mesmo sinal; lados opostos, sinais opostos. Questões 4 e 8.',
      'x + y − 2 = 0: (0, 0) dá −2 e (3, 3) dá +4 ⇒ lados opostos.'),
 tool('Ângulo entre retas', 'tg θ = |(m₁ − m₂)/(1 + m₁m₂)|',
      'θ é o ângulo agudo entre elas. Se 1 + m₁m₂ = 0, são perpendiculares. Questão 9.',
      'm₁ = 3 e m₂ = 1/2: tg θ = |2,5 / 2,5| = 1 ⇒ θ = 45°.'),
 tool('Interseção', 'resolva o sistema das duas equações',
      'O ponto de encontro satisfaz as duas ao mesmo tempo. Sistema sem solução: paralelas; infinitas soluções: coincidentes. Questões 2, 3 e 4.',
      'x + y = 5 e x − y = 1 ⇒ somando, 2x = 6 ⇒ (3, 2).'),
 tool('Reflexão de um ponto numa reta', "A' = 2M − A",
      'M é o pé da perpendicular de A até a reta. Roteiro: perpendicular por A → cruza com a reta (M) → dobra o caminho. A reta vira a mediatriz de AA\'. Questão 8.',
      'A(1, 3) refletido em y = x: a perpendicular é y = −x + 4, que cruza y = x em M(2, 2); A\' = (4 − 1, 4 − 3) = (3, 1). Em y = x, refletir é trocar x e y.'),
]

ARTS = []

ARTS.append(art(1, 'e', 'Perpendicular + área com os eixos', 'EsPCEx 2025', 2,
 'Considere as retas r: 4x + 5y = 0 e s: y = ax + b. Sabendo-se que b &lt; 0, r é perpendicular a s e que a reta s forma com os eixos coordenados um triângulo de área 10 u.a. (unidade de área), o valor de a + b é igual a:',
 [('a','−21/5'),('b','25/4'),('c','−25/4'),('d','15/4'),('e','−15/4')],
 'O valor de a + b, onde a é a inclinação de s e b é onde s corta o eixo y.',
 'são duas informações, e cada uma entrega uma letra. <b>Perpendicular</b> entrega a (inclinação). <b>Área com os eixos</b> entrega b. A reta s corta os dois eixos e forma um triângulo retângulo com eles, com o ângulo reto na origem.',
 'reta y = 2x − 4: corta o eixo y em (0, −4) (faça x = 0) e o eixo x em (2, 0) (faça y = 0). Triângulo de catetos 4 e 2, área 4·2/2 = 4.',
 ['<b>Inclinação de r:</b> 4x + 5y = 0 ⇒ y = −4x/5 ⇒ m<sub>r</sub> = −4/5.',
  '<b>Perpendicular:</b> m<sub>r</sub>·a = −1 ⇒ (−4/5)·a = −1 ⇒ <b>a = 5/4</b> (inverte e troca o sinal).',
  '<b>Cortes de s nos eixos:</b> x = 0 dá y = b, ponto (0, b). y = 0 dá 0 = 5x/4 + b ⇒ x = −4b/5, ponto (−4b/5, 0).',
  f'<b>Área:</b> catetos |b| e |4b/5| ⇒ (1/2)·|b|·|4b/5| = 2{sq("b")}/5 = 10 ⇒ {sq("b")} = 25 ⇒ b = ±5.',
  'Como b &lt; 0, <b>b = −5</b>. Então s: y = 5x/4 − 5, que corta os eixos em (0, −5) e (4, 0). Área = 5·4/2 = 10 ✔.',
  'a + b = 5/4 − 5 = 5/4 − 20/4 = <b>−15/4</b>.'],
 box('g1', 400, 9, 9, 'Retas r e s perpendiculares; s forma com os eixos um triângulo de catetos 4 e 5'),
 'E) −15/4',
 'esquecer que b &lt; 0 e usar b = +5: dá 5/4 + 5 = 25/4 (alternativa B). Ou usar a inclinação de r (−4/5) no lugar da de s.',
 'área de reta com os eixos: ache os dois cortes (x = 0 e y = 0) e use cateto × cateto / 2. Como a área é positiva, use módulo.'))

ARTS.append(art(2, 'e', 'Ortocentro', 'ITA 1978 · adaptada', 3,
 'Os vértices de um triângulo são os pontos A(1, 2), B(2, 4) e C(4, 1). O ponto de encontro das alturas desse triângulo (ortocentro) é',
 [('a','(7/3, 7/3)'),('b','(39/14, 33/14)'),('c','(16/7, 10/7)'),('d','(2, 2)'),('e','(10/7, 16/7)')],
 'O ponto onde as três alturas do triângulo se cruzam.',
 '<b>altura</b> é a reta que sai de um vértice e chega no lado oposto fazendo 90°. Basta achar <b>duas</b> alturas e cruzar (a terceira passa pelo mesmo ponto). Para cada altura: inclinação do lado oposto → inverte e troca o sinal → reta pelo vértice.',
 'triângulo O(0, 0), P(4, 0), Q(0, 3): os lados OP e OQ já são perpendiculares, então as alturas de P e de Q são os próprios eixos, e o ortocentro é o vértice do ângulo reto, (0, 0).',
 ['<b>Lado BC:</b> m = (1 − 4)/(4 − 2) = −3/2. Altura de A é perpendicular a BC ⇒ m = 2/3.',
  'Altura de A: y − 2 = (2/3)(x − 1) ⇒ 3y − 6 = 2x − 2 ⇒ <b>2x − 3y + 4 = 0</b>.',
  '<b>Lado AC:</b> m = (1 − 2)/(4 − 1) = −1/3. Altura de B é perpendicular a AC ⇒ m = 3.',
  'Altura de B: y − 4 = 3(x − 2) ⇒ <b>y = 3x − 2</b>.',
  'Cruzando: 2x − 3(3x − 2) + 4 = 0 ⇒ 2x − 9x + 6 + 4 = 0 ⇒ −7x = −10 ⇒ x = 10/7 e y = 30/7 − 14/7 = 16/7.',
  '<b>H = (10/7, 16/7)</b>. Conferindo com a 3ª altura (a de C, perpendicular a AB, m<sub>AB</sub> = 2 ⇒ m = −1/2): y − 1 = −(1/2)(x − 4) em x = 10/7 dá y = 1 + 9/7 = 16/7 ✔.'],
 box('g2', 380, 5, 5, 'Triângulo ABC com as três alturas se encontrando no ortocentro H'),
 'E) (10/7, 16/7)',
 'marcar C, que tem as coordenadas trocadas. Ou usar a inclinação do próprio lado na altura, esquecendo de “inverter e trocar o sinal”.',
 'cuidado com os nomes: <b>altura</b> (perpendicular ao lado, pelo vértice) dá ortocentro; <b>mediana</b> (vértice até o ponto médio) dá baricentro, que é a média das coordenadas: (7/3, 7/3), a alternativa A, que serve de pegadinha.'))

ARTS.append(art(3, 'd', 'Posição relativa com parâmetro', 'AFA 2018', 3,
 'Considere no plano cartesiano as retas r e s dadas pelas equações r: 3x + 3py + p = 0 e s: px + 9y − 3 = 0, onde p ∈ ℝ. Baseado nessas informações, marque a alternativa INCORRETA.',
 [('a','r e s são retas concorrentes se |p| ≠ 3.'),('b','Existe um valor de p para o qual r é equação do eixo das ordenadas e s é perpendicular a r.'),('c','r e s são paralelas distintas para dois valores reais de p.'),('d','r e s são retas coincidentes para algum valor de p.')],
 'A única afirmação falsa.',
 'duas retas podem ser <b>concorrentes</b> (se cruzam num ponto), <b>paralelas distintas</b> (nunca se cruzam) ou <b>coincidentes</b> (são a mesma reta). Compare os coeficientes: se a/a\' = b/b\' elas têm a mesma inclinação (paralelas ou coincidentes); se ainda por cima a/a\' = b/b\' = c/c\', são a mesma reta.',
 'x + 2y − 3 = 0 e 2x + 4y − 6 = 0: 1/2 = 2/4 = −3/−6 ⇒ coincidentes (a 2ª é a 1ª vezes 2). Já x + 2y − 3 = 0 e 2x + 4y + 1 = 0: 1/2 = 2/4 ≠ −3/1 ⇒ paralelas distintas.',
 ['<b>Mesma inclinação</b> quando 3/p = 3p/9, ou seja, 3·9 = 3p·p ⇒ p² = 9 ⇒ p = 3 ou p = −3. Para |p| ≠ 3 as inclinações diferem ⇒ concorrentes. A é verdadeira.',
  '<b>p = 0:</b> r vira 3x = 0, isto é, x = 0 (o eixo das ordenadas, vertical). s vira 9y − 3 = 0, isto é, y = 1/3 (horizontal). Vertical e horizontal são perpendiculares. B é verdadeira.',
  '<b>p = 3:</b> r: 3x + 9y + 3 = 0 ⇒ x + 3y + 1 = 0; s: 3x + 9y − 3 = 0 ⇒ x + 3y − 1 = 0. Mesmo “x + 3y”, constantes diferentes ⇒ paralelas distintas.',
  '<b>p = −3:</b> r: 3x − 9y − 3 = 0 ⇒ x − 3y − 1 = 0; s: −3x + 9y − 3 = 0 ⇒ x − 3y + 1 = 0. De novo paralelas distintas. C é verdadeira (dois valores).',
  'Coincidentes exigiria p = ±3 <b>e</b> constantes proporcionais, mas nos dois casos as constantes ficaram diferentes. Nunca coincidem: <b>D é a incorreta</b>.'],
 box('g3', 420, 8, 4, 'Com p igual a 3, as retas r e s são paralelas distintas'),
 'D) é a incorreta',
 'parar em “p² = 9” e achar que nesses valores as retas são coincidentes. Mesma inclinação só garante paralelas; para coincidir, a constante também tem que bater.',
 'para comparar duas retas, deixe as duas “no mesmo formato” (divida para o coeficiente de x ficar igual) e compare o resto.'))

ARTS.append(art(4, 'b', 'Máximo de 2x + 3y numa região', 'Autoral', 3,
 'Considere a região R do plano cartesiano formada pelos pontos (x, y) que satisfazem simultaneamente as inequações x ≥ 0, y ≥ 0, x + 2y ≤ 8 e 3x + y ≤ 9. O maior valor que a expressão 2x + 3y assume para (x, y) em R é',
 [('a','12'),('b','13'),('c','14'),('d','16'),('e','18')],
 'O maior valor de 2x + 3y entre todos os pontos da região.',
 'cada inequação “corta” o plano ao meio pela sua reta. A região R é o pedaço que sobra: um polígono. Uma expressão do tipo 2x + 3y cresce sempre na mesma direção, então o máximo acontece num <b>canto</b> (vértice) do polígono. Basta testar os vértices.',
 'região 0 ≤ x ≤ 2 e 0 ≤ y ≤ 1 (um retângulo). x + y é máximo no canto (2, 1), valendo 3. Nenhum ponto de dentro passa disso.',
 ['<b>Desenhar:</b> x + 2y = 8 corta os eixos em (8, 0) e (0, 4). 3x + y = 9 corta em (3, 0) e (0, 9). Para saber o lado certo, teste (0, 0): 0 ≤ 8 ✔ e 0 ≤ 9 ✔ ⇒ a região fica do lado da origem.',
  '<b>Vértices:</b> (0, 0), (3, 0), (0, 4) e o encontro das duas retas: de 3x + y = 9 vem y = 9 − 3x; em x + 2y = 8: x + 18 − 6x = 8 ⇒ x = 2, y = 3 ⇒ (2, 3).',
  '<b>Testando 2x + 3y:</b> (0, 0) → 0; (3, 0) → 6; (0, 4) → 12; (2, 3) → 4 + 9 = <b>13</b>.',
  'Máximo: <b>13</b>, no vértice (2, 3).',
  'Visual: as retas 2x + 3y = k são paralelas. Aumentando k, a reta se afasta da origem; a última que ainda toca a região passa por (2, 3).'],
 box('g4', 380, 6, 6, 'Região poligonal com vértices 0 0, 3 0, 2 3 e 0 4 e retas de nível de 2x mais 3y'),
 'B) 13',
 'testar só os cortes nos eixos (dá 12, em (0, 4)) e esquecer o vértice do meio, que é a interseção das duas retas. Ou usar (0, 9) e (8, 0), que estão fora da região.',
 'máximo ou mínimo de ax + by numa região de retas: liste os vértices (interseções) e teste um por um.'))

ARTS.append(art(5, 'c', 'Pontos a 2 unidades de uma reta', 'Autoral', 3,
 'Os pontos da reta y = 2x que distam 2 unidades da reta r: 3x − 4y + 10 = 0 são P e Q. A distância entre P e Q é',
 [('a','2√5'),('b','4'),('c','4√5'),('d','8'),('e','2√10')],
 'A distância entre os dois pontos de y = 2x que ficam a 2 unidades de r.',
 'todo ponto de y = 2x tem a forma (t, 2t). Coloque esse ponto na fórmula da distância a r e iguale a 2. O <b>módulo</b> da fórmula gera duas soluções: uma de cada lado de r.',
 'pontos (t, 0) do eixo x a 1 unidade da reta x = 3: |t − 3| = 1 ⇒ t = 2 ou t = 4. Um de cada lado da reta.',
 ['Ponto genérico de y = 2x: (t, 2t).',
  'Distância a r: |3t − 4·2t + 10| / √(3² + 4²) = |10 − 5t| / 5.',
  '|10 − 5t| / 5 = 2 ⇒ |10 − 5t| = 10 ⇒ 10 − 5t = 10 ou 10 − 5t = −10 ⇒ t = 0 ou t = 4.',
  'P = (0, 0) e Q = (4, 8).',
  f'PQ = √({sq("(4 − 0)")} + {sq("(8 − 0)")}) = √(16 + 64) = √80 = <b>4√5</b>.'],
 box('g5', 360, 8, 10, 'Reta y igual a 2x cortando as duas retas paralelas a r que ficam a 2 unidades dela, nos pontos P e Q'),
 'C) 4√5',
 'tirar o módulo e achar só t = 0 (ou só t = 4). O módulo existe justamente porque há pontos dos dois lados da reta.',
 'os pontos a distância d de uma reta formam <b>duas paralelas</b> a ela, uma de cada lado. Equação com |…| = k: sempre teste +k e −k.'))

ARTS.append(art(6, 'b', 'Mediatriz e distância', 'EsPCEx 2016', 3,
 'Considere a reta t mediatriz do segmento cujos extremos são os pontos em que a reta s: 2x − 3y + 12 = 0 intercepta os eixos coordenados. Então, a distância do ponto M(1, 1) à reta t é',
 [('a','13√3/11'),('b','10√13/13'),('c','13√11/13'),('d','3√11/13'),('e','3√3/11')],
 'A distância de M(1, 1) até a mediatriz t.',
 '<b>mediatriz</b> de um segmento é a reta que passa pelo seu <b>ponto médio</b> e é <b>perpendicular</b> a ele. Roteiro: achar os extremos → ponto médio → inclinação perpendicular → equação de t → fórmula da distância.',
 'segmento de (0, 0) a (4, 0): ponto médio (2, 0); o segmento é horizontal, então a mediatriz é vertical, x = 2. Todo ponto dela está à mesma distância das pontas.',
 ['<b>Extremos:</b> x = 0 em s ⇒ −3y + 12 = 0 ⇒ y = 4 ⇒ A(0, 4). y = 0 ⇒ 2x + 12 = 0 ⇒ x = −6 ⇒ B(−6, 0).',
  '<b>Ponto médio:</b> ((0 − 6)/2, (4 + 0)/2) = (−3, 2).',
  '<b>Inclinação:</b> o segmento AB está sobre s, com m = 2/3. A perpendicular tem m = −3/2.',
  '<b>Reta t:</b> y − 2 = −(3/2)(x + 3) ⇒ 2y − 4 = −3x − 9 ⇒ <b>3x + 2y + 5 = 0</b>.',
  '<b>Distância de M(1, 1):</b> |3·1 + 2·1 + 5| / √(3² + 2²) = 10/√13 = <b>10√13/13</b> (racionalizando).'],
 box('g6', 400, 9, 8, 'Reta s cortando os eixos em A e B, mediatriz t pelo ponto médio e a distância do ponto M até t'),
 'B) 10√13/13',
 'usar a própria reta s como se fosse a mediatriz, ou esquecer de passar a equação de t para a forma ax + by + c = 0 antes de usar a fórmula da distância.',
 'mediatriz = <b>ponto médio + perpendicular</b>. Racionalizar: 10/√13 = 10√13/13.'))

ARTS.append(art(7, 'c', 'Bissetrizes', 'Autoral', 4,
 'Os pontos do plano que estão à mesma distância das retas r: 3x + 4y − 11 = 0 e s: 5x − 12y + 19 = 0 formam duas retas. Uma delas tem equação',
 [('a','7x + 4y − 15 = 0'),('b','x − 8y + 15 = 0'),('c','x + 8y − 17 = 0'),('d','4x − 7y + 10 = 0'),('e','2x + y − 4 = 0')],
 'Uma das retas formadas pelos pontos equidistantes de r e s.',
 'escreva “distância de (x, y) até r = distância de (x, y) até s” com a fórmula. Os dois módulos geram duas retas: as <b>bissetrizes</b> dos ângulos que r e s formam (as retas que cortam esses ângulos ao meio).',
 'retas y = 0 e x = 0 (os eixos): |y| = |x| ⇒ y = x ou y = −x. São as bissetrizes dos quadrantes, que cortam os ângulos de 90° em dois de 45°.',
 [f'√({sq(3)} + {sq(4)}) = 5 e √({sq(5)} + {sq(12)}) = 13.',
  '|3x + 4y − 11| / 5 = |5x − 12y + 19| / 13.',
  '<b>Sinal +:</b> 13(3x + 4y − 11) = 5(5x − 12y + 19) ⇒ 39x + 52y − 143 = 25x − 60y + 95 ⇒ 14x + 112y − 238 = 0 ⇒ (÷14) <b>x + 8y − 17 = 0</b>.',
  '<b>Sinal −:</b> 13(3x + 4y − 11) = −5(5x − 12y + 19) ⇒ 64x − 8y − 48 = 0 ⇒ (÷8) <b>8x − y − 6 = 0</b>.',
  'Conferindo: as duas passam pelo encontro de r e s, (1, 2), e são perpendiculares entre si (m = −1/8 e m = 8). Faz sentido: bissetrizes sempre são.',
  'Teste com o ponto (−7, 3) da bissetriz x + 8y − 17 = 0: distância a r = |−21 + 12 − 11|/5 = 4; a s = |−35 − 36 + 19|/13 = 4 ✔.'],
 box('g7', 380, 6, 6, 'Retas r e s se cruzando em 1 2 e as duas bissetrizes perpendiculares entre si'),
 'C) x + 8y − 17 = 0',
 'esquecer de dividir pelas raízes (5 e 13) e igualar só os numeradores: isso não dá distância. Ou fazer só o sinal + e não reconhecer a reta se a banca pusesse a outra.',
 'as duas bissetrizes passam pelo ponto de encontro das retas e são perpendiculares entre si: ótimo jeito de conferir.'))

ARTS.append(art(8, 'a', 'Menor PA + PB', 'EsPCEx 2014 · adaptada', 4,
 'Considere a reta r de equação 2x + 3y − 4 = 0 e os pontos A(1, 5) e B(3, 5). Para um ponto P que percorre a reta r, o menor valor possível da soma PA + PB é',
 [('a','6√2'),('b','2√13'),('c','√73'),('d','8'),('e','4√5')],
 'O menor caminho A → P → B, com P obrigado a estar sobre r.',
 'A e B estão do <b>mesmo lado</b> de r. Truque do espelho: reflita A em r, gerando A\'. Para qualquer P da reta, PA = PA\'. Aí PA + PB = PA\' + PB, e o caminho mais curto entre A\' e B é a <b>linha reta</b>.',
 'é o caminho da luz num espelho: ela vai de A até o espelho e volta para B pelo trajeto mais curto, com ângulo de ida igual ao de volta.',
 ['<b>Mesmo lado?</b> Em 2x + 3y − 4: A dá 2 + 15 − 4 = 13 e B dá 6 + 15 − 4 = 17. Os dois positivos ⇒ mesmo lado.',
  '<b>Refletir A (o que é):</b> A\' é o “A do outro lado do espelho”. A reta r fica exatamente no meio do caminho entre A e A\', e o segmento AA\' cruza r em 90°. Então: (1) saio de A andando perpendicular a r, (2) acho onde bato em r (o ponto M) e (3) ando a mesma distância de novo, do outro lado.',
  '<b>(1) Perpendicular a r por A:</b> r tem m = −2/3, então a perpendicular tem m = 3/2. Por A(1, 5): y − 5 = (3/2)(x − 1) ⇒ 2y − 10 = 3x − 3 ⇒ <b>3x − 2y + 7 = 0</b>.',
  '<b>(2) Onde ela bate em r:</b> resolva 2x + 3y = 4 e 3x − 2y = −7. Multiplicando a 1ª por 2 e a 2ª por 3: 4x + 6y = 8 e 9x − 6y = −21. Somando: 13x = −13 ⇒ x = −1 e y = 2. <b>M = (−1, 2)</b>.',
  '<b>(3) Andar o mesmo tanto do outro lado:</b> de A até M, x foi de 1 para −1 (andou −2) e y foi de 5 para 2 (andou −3). Andando mais −2 e −3 a partir de M: A\' = (−1 − 2, 2 − 3) = <b>(−3, −1)</b>. Atalho: M é o ponto médio de AA\', então A\' = 2M − A = (−2 − 1, 4 − 5).',
  'Por que funciona: qualquer ponto P de r está à mesma distância de A e de A\' (r é a mediatriz de AA\'). Logo PA = PA\' e trocar A por A\' não muda a soma.',
  f'<b>Menor soma:</b> A\'B = √({sq("(3 + 3)")} + {sq("(5 + 1)")}) = √(36 + 36) = √72 = <b>6√2</b>.',
  'O ponto P ótimo é onde A\'B cruza r: a reta A\'B é y = x + 2; com 2x + 3y = 4 ⇒ 5x + 6 = 4 ⇒ P = (−0,4; 1,6).'],
 box('g8', 400, 8, 8, 'Reflexão do ponto A na reta r gerando A linha; o caminho mais curto passa em linha reta de A linha até B'),
 'A) 6√2',
 'calcular a distância de A a B (dá 2) ou a soma das distâncias de A e B até a reta. Nenhuma delas é o caminho que passa pela reta.',
 'ponto que anda numa reta e soma de duas distâncias: se os pontos estão do mesmo lado, espelhe um deles; se estão em lados opostos, ligue direto.'))

ARTS.append(art(9, 'b', 'Retas a 45°', 'Autoral', 4,
 'Pelo ponto P(5, 5) traçam-se as duas retas que formam um ângulo de 45° com a reta u: 3x + 4y − 10 = 0. A área do triângulo determinado por essas duas retas e pela reta u é',
 [('a','25/2'),('b','25'),('c','50'),('d','25√2'),('e','75/2')],
 'A área do triângulo formado pelas duas retas que saem de P e pela reta u.',
 'as duas retas fazem 45° com u, uma “para cada lado”. Então entre elas sobra 180° − 45° − 45° = 90°: o triângulo é <b>retângulo e isósceles</b>, com o ângulo reto em P. A altura dele, de P até u, é a distância de P a u.',
 'triângulo retângulo isósceles com altura (do ângulo reto até a hipotenusa) igual a 3: a hipotenusa é o dobro, 6, e a área é 6·3/2 = 9.',
 ['<b>Inclinação de u:</b> m = −3/4.',
  '<b>45°:</b> tg 45° = 1 = |(m − (−3/4)) / (1 + m·(−3/4))|. Resolvendo os dois sinais: m = 1/7 ou m = −7.',
  'As duas retas são perpendiculares: (1/7)·(−7) = −1 ✔ (como a ideia previa).',
  '<b>Altura:</b> distância de P(5, 5) a u = |15 + 20 − 10|/5 = 5.',
  'No triângulo retângulo isósceles, a altura relativa à hipotenusa vai até o ponto médio dela e vale metade da hipotenusa ⇒ hipotenusa = 10.',
  'Área = 10·5/2 = <b>25</b>. Conferindo pelos vértices: as retas cortam u em (−2, 4) e (6, −2); a distância entre eles é √(64 + 36) = 10 ✔.'],
 box('g9', 420, 11, 10, 'Duas retas perpendiculares saindo de P e fazendo 45 graus com a reta u, formando um triângulo retângulo isósceles'),
 'B) 25',
 'achar as duas inclinações e travar nas contas de interseção. Com a geometria (retângulo isósceles + distância), quase não há conta.',
 'retas a 45° de uma reta, saindo do mesmo ponto, são sempre perpendiculares entre si. Desenhe antes de calcular.'))

ARTS.append(art(10, 'b', 'Retas a 2 de P e a 3 de Q', 'EsFCEx 2022', 4,
 'Os pontos P e Q pertencem a um plano cartesiano de eixos ortogonais e distam 5 unidades um do outro. A quantidade de retas, pertencentes a esse plano, que distam 2 unidades de P e 3 unidades de Q é igual a',
 [('a','zero.'),('b','três.'),('c','duas.'),('d','uma.'),('e','quatro.')],
 'Quantas retas ficam a 2 de P e a 3 de Q ao mesmo tempo.',
 'uma reta está a distância 2 de P exatamente quando ela <b>tangencia</b> a circunferência de centro P e raio 2. Então procuramos as retas tangentes ao mesmo tempo às circunferências (P, 2) e (Q, 3). Como 2 + 3 = 5 = PQ, elas se tocam por fora num ponto.',
 'duas moedas encostadas lado a lado sobre a mesa: dá para apoiar uma régua em cima das duas, outra embaixo das duas, e uma terceira em pé, no ponto onde elas se encostam. São 3 tangentes comuns.',
 ['Circunferência de centro P e raio 2; circunferência de centro Q e raio 3.',
  'Distância entre os centros: 5 = 2 + 3 ⇒ <b>tangentes externamente</b> (encostam num único ponto).',
  'Tangentes comuns: duas “por fora” (passando por cima e por baixo das duas) e uma no ponto de contato, perpendicular a PQ.',
  'Total: <b>3</b> retas.'],
 box('g10', 440, 12, 8, 'Duas circunferências tangentes externamente com as três retas tangentes comuns'),
 'B) três.',
 'responder 4 (o caso de circunferências separadas, PQ &gt; 5) ou 2 (o caso de circunferências que se cortam).',
 'retas a distância d de um ponto = tangentes à circunferência de raio d. Tangentes comuns a duas circunferências: separadas 4, tangentes por fora 3, secantes 2, tangentes por dentro 1, uma dentro da outra 0.'))

RESUMO = [
 ('1','E','Perpendicular dá a = 5/4; área 2b²/5 = 10 com b &lt; 0 dá b = −5.'),
 ('2','E','Ortocentro = encontro de duas alturas (perpendiculares aos lados pelos vértices).'),
 ('3','D','p = ±3 dá paralelas distintas; nunca coincidem.'),
 ('4','B','Máximo de ax + by numa região: teste os vértices; (2, 3) dá 13.'),
 ('5','C','Ponto (t, 2t) na fórmula da distância; o módulo dá t = 0 e t = 4.'),
 ('6','B','Mediatriz = ponto médio + perpendicular: 3x + 2y + 5 = 0.'),
 ('7','C','Mesma distância de duas retas = bissetrizes: iguale as distâncias com ±.'),
 ('8','A','Mesmo lado: espelhe A na reta e ligue A\' a B em linha reta.'),
 ('9','B','Retas a 45° de u pelo mesmo ponto são perpendiculares: triângulo retângulo isósceles.'),
 ('10','B','Distância d de um ponto = tangente à circunferência; tangentes por fora têm 3 tangentes comuns.'),
]

SCRIPT = r'''
const AZ='#1d4f91',OU='#a67c1f',VE='#1f7a4d',VM='#b3261e',RX='#7a3db8',CI='#8a8a8a';
function seg(g,s,a,b,c,d,w){el('line',{x1:g.X(a[0]),y1:g.Y(a[1]),x2:g.X(b[0]),y2:g.Y(b[1]),stroke:c,'stroke-width':w||2,'stroke-dasharray':d||'','stroke-linecap':'round'},s);}
function txt(g,s,x,y,t,c,anc){el('text',{x:g.X(x),y:g.Y(y),'font-size':12.5,'font-weight':700,fill:c||'#222','text-anchor':anc||'start','paint-order':'stroke',stroke:'#fffdf8','stroke-width':4},s,t);}
function area(g,s,pts,c,op){el('polygon',{points:pts.map(p=>g.X(p[0])+','+g.Y(p[1])).join(' '),fill:c,'fill-opacity':op||.22,stroke:'none'},s);}
function pt(g,s,x,y,t,c,dx,dy){el('circle',{cx:g.X(x),cy:g.Y(y),r:4.5,fill:c||'#0d0d0d',stroke:'#fff','stroke-width':1.5},s);
  if(t)el('text',{x:g.X(x)+(dx==null?7:dx),y:g.Y(y)+(dy==null?-7:dy),'font-size':12.5,'font-weight':700,fill:c||'#0d0d0d','paint-order':'stroke',stroke:'#fffdf8','stroke-width':4},s,t);}
function reto(g,s,v,u1,u2,c){const k=.32;const p1=[v[0]+u1[0]*k,v[1]+u1[1]*k],p2=[v[0]+u2[0]*k,v[1]+u2[1]*k],p3=[p1[0]+u2[0]*k,p1[1]+u2[1]*k];
  el('polyline',{points:[p1,p3,p2].map(p=>g.X(p[0])+','+g.Y(p[1])).join(' '),fill:'none',stroke:c||'#555','stroke-width':1.4},s);}
function un(v){const n=Math.hypot(v[0],v[1]);return [v[0]/n,v[1]/n];}
const reta=(a,b,c)=>x=>(-c-a*x)/b;

(function(){const s=document.getElementById('g1');if(!s)return;
  const g=plot(s,{xmin:-3,xmax:6,ymin:-6,ymax:3,ticks:[[4,'4']],yticks:[[-5,'−5']]},
   [{f:reta(4,5,0),cor:OU},{f:x=>1.25*x-5,cor:AZ}],[]);
  area(g,s,[[0,0],[4,0],[0,-5]],AZ,.18);
  reto(g,s,[0,0],[1,0],[0,-1]);
  txt(g,s,-2.8,2.6,'r: 4x + 5y = 0',OU); txt(g,s,4.3,1.9,'s: y = 5x/4 − 5',AZ);
  txt(g,s,0.6,-1.4,'área 10',AZ);
  pt(g,s,0,-5,'(0, −5)',AZ,8,4); pt(g,s,4,0,'(4, 0)',AZ,4,-8);
})();

(function(){const s=document.getElementById('g2');if(!s)return;
  const A=[1,2],B=[2,4],C=[4,1],H=[10/7,16/7];
  const g=plot(s,{xmin:0,xmax:5,ymin:0,ymax:5,ticks:[[1,'1'],[2,'2'],[3,'3'],[4,'4']],yticks:[[1,'1'],[2,'2'],[3,'3'],[4,'4']]},[],[]);
  area(g,s,[A,B,C],OU,.16); seg(g,s,A,B,'#333');seg(g,s,B,C,'#333');seg(g,s,C,A,'#333');
  function pe(P,Q,R){const d=[R[0]-Q[0],R[1]-Q[1]],t=((P[0]-Q[0])*d[0]+(P[1]-Q[1])*d[1])/(d[0]*d[0]+d[1]*d[1]);return [Q[0]+t*d[0],Q[1]+t*d[1]];}
  [[A,B,C,AZ],[B,A,C,VM],[C,A,B,VE]].forEach(([P,Q,R,c])=>{const F=pe(P,Q,R);
    seg(g,s,P,F,c,'',2);
    if(Math.hypot(H[0]-P[0],H[1]-P[1])>Math.hypot(F[0]-P[0],F[1]-P[1]))seg(g,s,F,H,c,'5 4',1.6);
    reto(g,s,F,un([P[0]-F[0],P[1]-F[1]]),un([R[0]-Q[0],R[1]-Q[1]]),c);});
  pt(g,s,A[0],A[1],'A(1, 2)','#0d0d0d',-58,14);pt(g,s,B[0],B[1],'B(2, 4)','#0d0d0d',6,-8);pt(g,s,C[0],C[1],'C(4, 1)','#0d0d0d',4,16);
  pt(g,s,H[0],H[1],'H(10/7, 16/7)',VE,-104,-8);
  txt(g,s,2.2,0.35,'cada altura sai de um vértice',CI);
})();

(function(){const s=document.getElementById('g3');if(!s)return;
  const g=plot(s,{xmin:-4,xmax:4,ymin:-2,ymax:2,ticks:[[-1,'−1'],[1,'1']],yticks:[[1,'1'],[-1,'−1']]},
   [{f:reta(1,3,1),cor:AZ},{f:reta(1,3,-1),cor:OU}],[]);
  txt(g,s,-3.9,1.45,'s: x + 3y − 1 = 0',OU); txt(g,s,-3.9,0.65,'r: x + 3y + 1 = 0',AZ);
  txt(g,s,-3.9,-1.65,'p = 3: mesma inclinação, nunca se encontram',CI);
})();

(function(){const s=document.getElementById('g4');if(!s)return;
  const g=plot(s,{xmin:-0.5,xmax:5.5,ymin:-0.5,ymax:5.5,ticks:[[2,'2'],[3,'3'],[4,'4']],yticks:[[3,'3'],[4,'4']]},
   [{f:reta(1,2,-8),cor:AZ},{f:reta(3,1,-9),cor:OU}],[]);
  area(g,s,[[0,0],[3,0],[2,3],[0,4]],VE,.25);
  [[6,'6'],[12,'12'],[13,'13']].forEach(([k,t])=>{const f=reta(2,3,-k);seg(g,s,[-0.5,f(-0.5)],[5.5,f(5.5)],k==13?VM:CI,'6 4',k==13?2:1.3);});
  txt(g,s,4.2,1.6,'x + 2y = 8',AZ); txt(g,s,2.95,4.7,'3x + y = 9',OU);
  txt(g,s,0.6,0.9,'região R',VE); txt(g,s,3.4,3.35,'2x + 3y = 13',VM);
  pt(g,s,0,0,'(0, 0) → 0','#0d0d0d',8,-8);pt(g,s,3,0,'(3, 0) → 6','#0d0d0d',8,-8);pt(g,s,0,4,'(0, 4) → 12','#0d0d0d',8,-8);pt(g,s,2,3,'(2, 3) → 13',VM,8,-8);
})();

(function(){const s=document.getElementById('g5');if(!s)return;
  const g=plot(s,{xmin:-2,xmax:6,ymin:-1,ymax:9,ticks:[[2,'2'],[4,'4']],yticks:[[4,'4'],[8,'8']]},
   [{f:x=>(3*x+10)/4,cor:OU},{f:x=>3*x/4,cor:OU},{f:x=>(3*x+20)/4,cor:OU},{f:x=>2*x,cor:AZ}],[]);
  txt(g,s,3.2,6.9,'r',OU);txt(g,s,-1.9,4.6,'paralela a 2 de r',CI);txt(g,s,3.6,1.9,'paralela a 2 de r',CI);
  txt(g,s,1.1,3.3,'y = 2x',AZ);
  pt(g,s,0,0,'P(0, 0)',VM,8,14);pt(g,s,4,8,'Q(4, 8)',VM,-62,-4);seg(g,s,[0,0],[4,8],VM,'',3.2);
})();

(function(){const s=document.getElementById('g6');if(!s)return;
  const g=plot(s,{xmin:-7,xmax:2,ymin:-3,ymax:5,ticks:[[-6,'−6'],[-3,'−3'],[1,'1']],yticks:[[2,'2'],[4,'4']]},
   [{f:reta(2,-3,12),cor:OU},{f:reta(3,2,5),cor:AZ}],[]);
  const Mt=[1,1],F=[-17/13,-7/13],Md=[-3,2];
  seg(g,s,Mt,F,VM,'',2.6); reto(g,s,F,un([2,-3]),un([Mt[0]-F[0],Mt[1]-F[1]]),VM);
  reto(g,s,Md,un([6,4]),un([-2,3]),AZ);
  pt(g,s,0,4,'A(0, 4)','#0d0d0d',6,-6);pt(g,s,-6,0,'B(−6, 0)','#0d0d0d',-10,16);pt(g,s,-3,2,'ponto médio (−3, 2)',AZ,-128,-10);
  pt(g,s,1,1,'M(1, 1)',VM,6,-8);
  txt(g,s,-6.8,4.4,'s: 2x − 3y + 12 = 0',OU);txt(g,s,-2.6,-2.5,'t: 3x + 2y + 5 = 0',AZ);txt(g,s,-0.1,-0.75,'d',VM);
})();

(function(){const s=document.getElementById('g7');if(!s)return;
  const g=plot(s,{xmin:-2,xmax:4,ymin:-1,ymax:5,ticks:[[1,'1']],yticks:[[2,'2']]},
   [{f:reta(3,4,-11),cor:AZ},{f:reta(5,-12,19),cor:OU},{f:reta(1,8,-17),cor:VE},{f:reta(8,-1,-6),cor:VE}],[]);
  reto(g,s,[1,2],un([-8,1]),un([1,8]),VE);
  txt(g,s,-1.9,4.6,'r: 3x + 4y − 11 = 0',AZ);txt(g,s,3.3,3.25,'s: 5x − 12y + 19 = 0',OU,'end');
  txt(g,s,-1.9,2.45,'x + 8y − 17 = 0',VE);txt(g,s,1.55,4.6,'8x − y − 6 = 0',VE);
  pt(g,s,1,2,'(1, 2)','#0d0d0d',8,16);
})();

(function(){const s=document.getElementById('g8');if(!s)return;
  const g=plot(s,{xmin:-4,xmax:4,ymin:-2,ymax:6,ticks:[[-3,'−3'],[1,'1'],[3,'3']],yticks:[[5,'5']]},[{f:reta(2,3,-4),cor:OU}],[]);
  const A=[1,5],B=[3,5],Ar=[-3,-1],P=[-0.4,1.6];
  seg(g,s,A,Ar,RX,'4 4',1.5); reto(g,s,[-1,2],un([3,-2]),un([2,3]),RX);
  seg(g,s,Ar,P,CI,'6 4',1.8); seg(g,s,A,P,VM,'',2.4); seg(g,s,P,B,VM,'',2.4);
  pt(g,s,A[0],A[1],'A(1, 5)','#0d0d0d',-58,-6);pt(g,s,B[0],B[1],'B(3, 5)','#0d0d0d',6,-6);pt(g,s,Ar[0],Ar[1],"A'(−3, −1)",RX,6,16);
  pt(g,s,P[0],P[1],'P',VM,8,14);pt(g,s,-1,2,'M(−1, 2)',RX,-78,-6);
  txt(g,s,1.5,-0.6,'r: 2x + 3y − 4 = 0',OU);txt(g,s,-3.8,3.1,"PA = PA'",RX);
})();

(function(){const s=document.getElementById('g9');if(!s)return;
  const g=plot(s,{xmin:-3,xmax:8,ymin:-3,ymax:7,ticks:[[-2,'−2'],[5,'5'],[6,'6']],yticks:[[4,'4'],[5,'5'],[-2,'−2']]},
   [{f:reta(3,4,-10),cor:OU},{f:x=>5+(x-5)/7,cor:AZ},{f:x=>5-7*(x-5),cor:AZ}],[]);
  const P=[5,5],X=[-2,4],Y=[6,-2],Ft=[2,1];
  area(g,s,[P,X,Y],AZ,.16); seg(g,s,P,Ft,VM,'5 4',2); reto(g,s,P,un([-7,-1]),un([1,-7]),AZ); reto(g,s,Ft,un([4,-3]),un([3,4]),VM);
  pt(g,s,5,5,'P(5, 5)',AZ,8,-6);pt(g,s,-2,4,'(−2, 4)','#0d0d0d',-14,-10);pt(g,s,6,-2,'(6, −2)','#0d0d0d',8,4);
  txt(g,s,3.0,2.7,'altura 5',VM);txt(g,s,-2.9,-2.4,'u: 3x + 4y − 10 = 0',OU);txt(g,s,-0.75,3.95,'45°',AZ);txt(g,s,5.0,-0.75,'45°',AZ);txt(g,s,4.0,4.2,'90°',AZ);
})();

(function(){const s=document.getElementById('g10');if(!s)return;
  const g=plot(s,{xmin:-3,xmax:9,ymin:-4,ymax:4,ticks:[[5,'5']],yticks:[]},[],[]);
  const u=g.X(1)-g.X(0);
  el('circle',{cx:g.X(0),cy:g.Y(0),r:2*u,fill:AZ,'fill-opacity':.1,stroke:AZ,'stroke-width':2},s);
  el('circle',{cx:g.X(5),cy:g.Y(0),r:3*u,fill:OU,'fill-opacity':.1,stroke:OU,'stroke-width':2},s);
  const k=0.2/Math.sqrt(0.96);
  [k,-k].forEach(m=>seg(g,s,[-3,m*7],[9,m*19],VM,'',2.2));
  seg(g,s,[2,-4],[2,4],VM,'',2.2);
  seg(g,s,[0,0],[2,0],AZ,'4 3',1.6);seg(g,s,[2,0],[5,0],OU,'4 3',1.6);
  pt(g,s,0,0,'P',AZ,-14,-8);pt(g,s,5,0,'Q',OU,-14,-8);
  txt(g,s,0.6,0.45,'2',AZ);txt(g,s,3.3,0.45,'3',OU);txt(g,s,2.15,3.5,'3 tangentes comuns',VM);
})();
'''
