from gab import *

PASTA = 'modular-aprofundamento'
KEY = 'mod-aprof-respostas'
TITULO = 'Função Modular'
CURTO = 'Modular'
PAGE_TITLE = 'Função Modular – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Função Modular (aprofundamento): distância na reta, equações e inequações com módulo, imagem, área, gráficos com f(|x|) e |f(x)| e módulos encaixados.'
BANCAS = 'EsPCEx · treino'
RODAPE = 'A questão 3 é da EsPCEx 2009; as demais são questões de treino.'

LADDER = [
 (1, '|x − 1| &lt; |x + 3|', 'módulo como distância', 2),
 (2, '|x − 1| + |x − 7| = 10', 'soma de distâncias', 2),
 (3, 'Afim decrescente', 'EsPCEx 2009 · coeficiente negativo', 2),
 (4, 'Imagem de |2x − 4| − |x + 1|', 'função por partes', 3),
 (5, 'Área sob y = 6', 'gráfico em “banheira” · trapézio', 3),
 (6, 'Inequação com três módulos', 'pontos críticos e intervalos', 4),
 (7, 'f(|x|) e |f(x)|', 'transformações de gráfico', 4),
 (8, '| ||x| − 1| − 1 | = 1/2', 'módulos encaixados, de fora para dentro', 3),
 (9, 'f(f(x)) = 0', 'composição: resolva em camadas', 3),
]

KIT = [
 tool('Definição', '|a| = a se a ≥ 0; |a| = −a se a &lt; 0',
      'O módulo “apaga o sinal”. Por isso |a| ≥ 0 sempre. Questões 3, 4 e 6.',
      '|5| = 5, |−5| = 5, |0| = 0.'),
 tool('Módulo é distância', '|x − a| = distância de x até a',
      'Pensar em distância resolve muita coisa sem conta. Questões 1 e 2.',
      '|x − 2| = 3: pontos a 3 unidades do 2 ⇒ x = −1 ou x = 5.'),
 tool('Equação e inequação', '|u| = k ⇔ u = ±k  ·  |u| &lt; k ⇔ −k &lt; u &lt; k',
      'Só vale com k ≥ 0. E |u| &gt; k ⇔ u &lt; −k ou u &gt; k. Questões 3, 8 e 9.',
      '|x − 1| &lt; 2 ⇔ −2 &lt; x − 1 &lt; 2 ⇔ −1 &lt; x &lt; 3.'),
 tool('Pontos críticos', 'onde cada módulo zera',
      'Com vários módulos, marque os zeros na reta e resolva intervalo por intervalo, sem módulo. Questões 4, 5 e 6.',
      '|x| + |x − 2|: zeros em 0 e 2. Entre eles vale x + (2 − x) = 2.'),
 tool('f(|x|)', 'copia a parte x ≥ 0 no lado esquerdo',
      'Apaga o que existe em x &lt; 0 e espelha o lado direito no eixo y. Questão 7.',
      'f(x) = x − 1 ⇒ f(|x|) = |x| − 1: um “V” com vértice em (0, −1).'),
 tool('|f(x)|', 'rebate para cima o que está abaixo do eixo x',
      'O gráfico nunca fica negativo. Questões 7 e 8.',
      '|x − 1|: a reta x − 1 com a parte negativa (x &lt; 1) virada para cima.'),
]

ARTS = []
ARTS.append(art(1, 'c', '|x − 1| &lt; |x + 3|', '', 2,
 'Quantos números inteiros x satisfazem, simultaneamente, as condições<br>|x − 1| &lt; |x + 3| e |x| ≤ 4?',
 [('a','3'),('b','4'),('c','5'),('d','6'),('e','9')],
 'Quantos inteiros cumprem as duas condições ao mesmo tempo.',
 '|x − 1| é a distância de x até 1 e |x + 3| é a distância de x até −3. A primeira condição diz: “x está mais perto de 1 do que de −3”. O ponto que fica no meio dos dois é −1.',
 '|x − 0| &lt; |x − 4| (mais perto de 0 que de 4): o meio é 2, então x &lt; 2. Teste x = 1: 1 &lt; 3 ✔; x = 3: 3 &lt; 1 ✘.',
 ['Ponto médio entre −3 e 1: (−3 + 1)/2 = −1. Mais perto de 1 ⇒ <b>x &gt; −1</b>.',
  'Pela conta: elevando ao quadrado (os dois lados são ≥ 0), x² − 2x + 1 &lt; x² + 6x + 9 ⇒ −8x &lt; 8 ⇒ x &gt; −1.',
  '|x| ≤ 4 ⇔ −4 ≤ x ≤ 4.',
  'Juntando: −1 &lt; x ≤ 4 ⇒ inteiros 0, 1, 2, 3, 4 ⇒ <b>5</b>.'],
 '', 'C) 5',
 'contar o −1 (lá as distâncias são iguais, 2 = 2, e a desigualdade é estrita) ou marcar 9, que é só a contagem de |x| ≤ 4.',
 '|x − a| &lt; |x − b| ⇔ x está do lado de a em relação ao ponto médio (a + b)/2.'))

ARTS.append(art(2, 'b', '|x − 1| + |x − 7| = 10', '', 2,
 'A soma das soluções reais da equação |x − 1| + |x − 7| = 10 é',
 [('a','6'),('b','8'),('c','9'),('d','10'),('e','16')],
 'A soma de todos os x que resolvem a equação.',
 'é a soma das distâncias de x até 1 e até 7. Entre 1 e 7 essa soma vale sempre 6 (a distância entre eles). Para chegar a 10, x precisa sair do intervalo e “sobrar” 2 de cada lado.',
 '|x| + |x − 4| = 6: entre 0 e 4 a soma é 4; sobram 2, divididos em 1 para cada lado ⇒ x = −1 ou x = 5. Soma = 4.',
 ['Pontos críticos: 1 e 7.',
  'x ≥ 7: (x − 1) + (x − 7) = 10 ⇒ 2x = 18 ⇒ x = 9 ✔.',
  '1 ≤ x &lt; 7: (x − 1) + (7 − x) = 6 ≠ 10 ⇒ nenhuma solução.',
  'x &lt; 1: (1 − x) + (7 − x) = 10 ⇒ −2x = 2 ⇒ x = −1 ✔.',
  'Soma: 9 + (−1) = <b>8</b>.'],
 '', 'B) 8',
 'resolver só “abrindo tudo com sinal +” (dá x = 9) e esquecer o caso x &lt; 1. Ou aceitar raiz de um intervalo onde ela não cai.',
 'as soluções de |x − a| + |x − b| = k são simétricas em relação a (a + b)/2. Então a soma é a + b = 1 + 7 = 8, direto.'))

ARTS.append(art(3, 'd', 'Afim decrescente', 'EsPCEx 2009', 2,
 'Dada a função real modular f(x) = 8 + (|4k − 3| − 7) x, em que k é real. Todos os valores de k para que a função dada seja decrescente pertencem ao conjunto',
 [('a','k &gt; 2,5'),('b','k &lt; −1'),('c','−2,5 &lt; k &lt; −1'),('d','−1 &lt; k &lt; 2,5'),('e','k &lt; −1 ou k &gt; 2,5')],
 'Os k que deixam a função decrescente.',
 'apesar do nome, f é uma função <b>afim</b> em x: f(x) = 8 + a·x, com a = |4k − 3| − 7. Afim é decrescente quando o coeficiente de x é negativo.',
 'f(x) = 8 + (|k| − 2)x decresce se |k| &lt; 2 ⇔ −2 &lt; k &lt; 2. Teste k = 0: f(x) = 8 − 2x, decresce ✔.',
 ['Decrescente ⇔ |4k − 3| − 7 &lt; 0 ⇔ |4k − 3| &lt; 7.',
  '−7 &lt; 4k − 3 &lt; 7 ⇒ −4 &lt; 4k &lt; 10 ⇒ <b>−1 &lt; k &lt; 2,5</b>.',
  'Conferindo com k = 0: coeficiente |−3| − 7 = −4 &lt; 0 ✔. Com k = 3: |9| − 7 = 2 &gt; 0, cresce.'],
 '', 'D) −1 &lt; k &lt; 2,5',
 'marcar E: resolveu |4k − 3| &gt; 7, que é a condição para a função ser crescente.',
 '|u| &lt; k vira um “sanduíche” −k &lt; u &lt; k; |u| &gt; k vira “ou”.'))

ARTS.append(art(4, 'a', 'Imagem de |2x − 4| − |x + 1|', '', 3,
 'Considere a função f: ℝ → ℝ dada por f(x) = |2x − 4| − |x + 1|. O conjunto imagem de f é',
 [('a','[−3, +∞['),('b','[−3, 3]'),('c','[0, +∞['),('d','[6, +∞['),('e','ℝ')],
 'Todos os valores que f(x) assume.',
 'com dois módulos, quebre a reta nos zeros (x = −1 e x = 2). Em cada pedaço f vira uma reta comum. Desenhe e veja até onde o gráfico desce e sobe.',
 'g(x) = |x| − 1 tem mínimo −1 em x = 0 e sobe para os dois lados ⇒ Im = [−1, +∞[.',
 ['x &lt; −1: (4 − 2x) − (−x − 1) = −x + 5. Vai de +∞ até 6 (em x = −1).',
  '−1 ≤ x &lt; 2: (4 − 2x) − (x + 1) = −3x + 3. Desce de 6 até −3 (em x = 2).',
  'x ≥ 2: (2x − 4) − (x + 1) = x − 5. Sobe de −3 até +∞.',
  'Menor valor: f(2) = −3; não há teto. <b>Im = [−3, +∞[</b>.'],
 svgbox('g4', 420, 300, 'Gráfico de módulo de 2x menos 4 menos módulo de x mais 1, com mínimo menos 3 em x igual a 2', scroll=False),
 'A) [−3, +∞[',
 'marcar C achando que “módulo nunca dá negativo”: aqui é uma <b>diferença</b> de módulos, que pode ser negativa.',
 'soma ou diferença de módulos é uma poligonal: o mínimo (ou máximo) está sempre em um dos pontos críticos. Basta calcular f neles e olhar as pontas.'))

ARTS.append(art(5, 'a', 'Área sob y = 6', '', 3,
 'A área da região do plano limitada pelo gráfico da função f(x) = |x + 1| + |x − 3| e pela reta y = 6 é igual a',
 [('a','10'),('b','12'),('c','16'),('d','20'),('e','24')],
 'A área entre o gráfico de f e a reta horizontal y = 6.',
 'entre −1 e 3, f vale sempre 4 (distância entre −1 e 3). Fora disso sobe com inclinação 2. O gráfico tem forma de “banheira”, e a região até y = 6 é um trapézio.',
 '|x| + |x − 2| e a reta y = 4: fundo plano y = 2 de 0 a 2; corta y = 4 em x = −1 e x = 3. Trapézio de bases 4 e 2, altura 2: área (4 + 2)·2/2 = 6.',
 ['−1 ≤ x ≤ 3: f(x) = (x + 1) + (3 − x) = 4.',
  'x &gt; 3: f(x) = 2x − 2 = 6 ⇒ x = 4. x &lt; −1: f(x) = −2x + 2 = 6 ⇒ x = −2.',
  'Trapézio entre y = 4 e y = 6: base maior de −2 a 4 (6), base menor de −1 a 3 (4), altura 6 − 4 = 2.',
  'Área = (6 + 4)·2/2 = <b>10</b>.'],
 svgbox('g5', 420, 300, 'Gráfico em forma de banheira com o trapézio entre y igual a 4 e y igual a 6 destacado', scroll=False),
 'A) 10',
 'calcular a área até o eixo x (a região é limitada pelo gráfico e pela reta, não pelo eixo) ou tratar a figura como triângulo, ignorando o fundo plano.',
 '|x − a| + |x − b| tem fundo plano de altura |a − b| entre a e b, e sobe com inclinação 2 fora. Desenhe antes de calcular área.'))

ARTS.append(art(6, 'd', 'Inequação com três módulos', '', 4,
 'O conjunto solução, em ℝ, da inequação |x − 1| + |x + 3| ≤ |2x + 1| + 2 é',
 [('a','[−3/2, 1/2]'),('b',']−∞, −3] ∪ [1, +∞['),('c','ℝ'),('d',']−∞, −3/2] ∪ [1/2, +∞['),('e','[−3, −3/2] ∪ [1/2, 1]')],
 'Todos os x que satisfazem a desigualdade.',
 'pontos críticos: −3, −1/2 e 1. Eles dividem a reta em 4 intervalos; em cada um os módulos “abrem” com sinal fixo e sobra uma inequação do 1º grau.',
 '|x| ≤ |x − 2|: zeros 0 e 2. x &lt; 0: −x ≤ 2 − x sempre ✔; 0 ≤ x &lt; 2: x ≤ 2 − x ⇒ x ≤ 1; x ≥ 2: x ≤ x − 2 nunca. S = ]−∞, 1].',
 ['x &lt; −3: (1 − x) + (−x − 3) ≤ (−2x − 1) + 2 ⇒ −2x − 2 ≤ −2x + 1 ⇒ −2 ≤ 1, <b>sempre</b> ✔.',
  '−3 ≤ x &lt; −1/2: (1 − x) + (x + 3) ≤ (−2x − 1) + 2 ⇒ 4 ≤ −2x + 1 ⇒ x ≤ −3/2. Fica [−3, −3/2].',
  '−1/2 ≤ x &lt; 1: 4 ≤ (2x + 1) + 2 ⇒ x ≥ 1/2. Fica [1/2, 1[.',
  'x ≥ 1: (x − 1) + (x + 3) ≤ 2x + 3 ⇒ 2x + 2 ≤ 2x + 3, <b>sempre</b> ✔.',
  'União: <b>]−∞, −3/2] ∪ [1/2, +∞[</b>. Teste x = 0 (fora): 1 + 3 = 4 ≤ 1 + 2 = 3? ✘, coerente.'],
 table([['intervalo','vira','solução'],['x &lt; −3','−2 ≤ 1','todo o intervalo'],['−3 ≤ x &lt; −1/2','x ≤ −3/2','[−3, −3/2]'],['−1/2 ≤ x &lt; 1','x ≥ 1/2','[1/2, 1['],['x ≥ 1','2 ≤ 3','todo o intervalo']]),
 'D) ]−∞, −3/2] ∪ [1/2, +∞[',
 'marcar E: resolveu só os dois intervalos do meio e esqueceu que nos de fora a desigualdade vale sempre.',
 'quando um intervalo vira algo como “−2 ≤ 1”, o intervalo <b>inteiro</b> entra na solução; se vira “3 ≤ 1”, nenhum ponto dele entra.'))

ARTS.append(art(7, 'e', 'f(|x|) e |f(x)|', '', 4,
 'O gráfico abaixo representa a função f: [−3, 3] → ℝ, formada por três segmentos de reta.{FIG}Considere as afirmações:<br>I. A equação f(|x|) = 1 tem exatamente duas soluções.<br>II. A equação |f(x)| = 1 tem exatamente seis soluções.<br>III. f(|x|) = f(x) para todo x ∈ [−3, 3].<br>IV. A equação f(|x|) = 2 tem exatamente duas soluções.<br>Estão corretas apenas',
 [('a','I e III.'),('b','II e III.'),('c','I, II e IV.'),('d','II, III e IV.'),('e','I e II.')],
 'Quais afirmações são verdadeiras.',
 'leia os pontos do gráfico: (−3, −1), (−1, 2), (1, −2), (3, 1). Para f(|x|), vale só a parte x ≥ 0, espelhada para a esquerda. Para |f(x)|, a parte abaixo do eixo x sobe.',
 'g(x) = x em [−2, 2]: g(|x|) = |x| (um “V”) e |g(x)| = |x| também. Mas g(|x|) = g(x) só para x ≥ 0: g(−1) = −1 e g(|−1|) = 1.',
 ['Na parte x ≥ 0, f desce de 0 até −2 (em x = 1) e sobe até 1 (em x = 3). O maior valor ali é 1, só em x = 3.',
  'I. f(|x|) = 1 ⇔ |x| = 3 ⇔ x = ±3: <b>duas</b> soluções ✔.',
  'II. |f(x)| = 1 ⇔ f(x) = 1 ou f(x) = −1. f = 1 em x = −5/3, x = −1/2 e x = 3; f = −1 em x = −3, x = 1/2 e x = 5/3: <b>seis</b> ✔.',
  'III. x = −1: f(|−1|) = f(1) = −2, mas f(−1) = 2 ✘.',
  'IV. Em x ≥ 0, f nunca chega a 2, então f(|x|) = 2 não tem solução ✘.'],
 svgbox('g7', 440, 300, 'Gráfico de f com as retas y igual a 1 e y igual a menos 1 marcando as seis soluções de módulo de f igual a 1', scroll=False),
 'E) I e II',
 'em IV, olhar o pico 2 que aparece em x = −1: em f(|x|) a parte esquerda original é <b>apagada</b> e trocada pelo espelho da direita.',
 'f(|x|): use só x ≥ 0 e espelhe. |f(x)|: rebata para cima. Em |f(x)| = k, conte os cortes com y = k e com y = −k.',
 fig=img('q7.png', 'Gráfico de f formado por três segmentos de reta', 380)))

ARTS.append(art(8, 'b', '| ||x| − 1| − 1 | = 1/2', '', 3,
 f'O número de soluções reais da equação | ||x| − 1| − 1 | = {fr("1","2")} é',
 [('a','4'),('b','6'),('c','8'),('d','10'),('e','12')],
 'Quantos x resolvem a equação.',
 'tire os módulos <b>de fora para dentro</b>, usando |u| = k ⇔ u = ±k. Em cada etapa, descarte o caso em que um módulo teria que ser negativo.',
 '||x| − 1| = 1 ⇒ |x| − 1 = ±1 ⇒ |x| = 2 ou |x| = 0 ⇒ x = ±2 ou x = 0: três soluções.',
 ['Fora: ||x| − 1| − 1 = ±1/2 ⇒ ||x| − 1| = 3/2 ou ||x| − 1| = 1/2.',
  '||x| − 1| = 3/2 ⇒ |x| − 1 = ±3/2 ⇒ |x| = 5/2 ou |x| = −1/2 (não serve) ⇒ x = ±5/2: 2 soluções.',
  '||x| − 1| = 1/2 ⇒ |x| = 3/2 ou |x| = 1/2 ⇒ x = ±3/2, ±1/2: 4 soluções.',
  'Total: <b>6</b>.'],
 svgbox('g8', 420, 260, 'Gráfico em W duplo cortado pela reta y igual a meio em seis pontos', scroll=False),
 'B) 6',
 'marcar 8 contando |x| = −1/2 como se desse ±1/2. Módulo nunca é negativo: esse ramo morre ali.',
 'cada camada de módulo pode dobrar as soluções, mas só os valores ≥ 0 sobrevivem. Conte no fim e confira no gráfico.'))

ARTS.append(art(9, 'e', 'f(f(x)) = 0', '', 3,
 'Seja f: ℝ → ℝ a função dada por f(x) = |x − 3| − 2. A soma de todas as soluções reais da equação f(f(x)) = 0 é',
 [('a','3'),('b','6'),('c','8'),('d','10'),('e','12')],
 'A soma de todos os x com f(f(x)) = 0.',
 'chame y = f(x). Primeiro descubra quais y têm f(y) = 0; depois, para cada um, resolva f(x) = y.',
 'g(x) = |x| − 1: g(y) = 0 ⇒ y = ±1. g(x) = 1 ⇒ x = ±2; g(x) = −1 ⇒ x = 0. Soluções de g(g(x)) = 0: −2, 0, 2.',
 ['f(y) = 0 ⇔ |y − 3| = 2 ⇔ y = 1 ou y = 5.',
  'f(x) = 1 ⇔ |x − 3| = 3 ⇔ x = 0 ou x = 6.',
  'f(x) = 5 ⇔ |x − 3| = 7 ⇔ x = −4 ou x = 10.',
  'Soma: 0 + 6 − 4 + 10 = <b>12</b>.'],
 table([['y com f(y) = 0','f(x) = y','soluções x'],['1','|x − 3| = 3','0 e 6'],['5','|x − 3| = 7','−4 e 10']]),
 'E) 12',
 'parar nas raízes de f (1 e 5) e somar 6. Essas são as soluções de f(x) = 0, não de f(f(x)) = 0.',
 'as soluções de |x − 3| = k são simétricas em torno de 3, e cada par soma 6. Dois pares ⇒ 12.'))

RESUMO = [
 ('1','C','Mais perto de 1 que de −3 ⇒ x &gt; −1; com |x| ≤ 4 sobram 0 a 4.'),
 ('2','B','Soma de distâncias: soluções −1 e 9, simétricas em torno de 4.'),
 ('3','D','Afim decrescente: |4k − 3| &lt; 7 ⇒ −1 &lt; k &lt; 2,5.'),
 ('4','A','Poligonal com mínimo f(2) = −3 e pontas subindo.'),
 ('5','A','Banheira: trapézio de bases 6 e 4 e altura 2.'),
 ('6','D','Quatro intervalos; os de fora valem sempre.'),
 ('7','E','f(|x|) espelha a direita; |f(x)| = 1 corta seis vezes.'),
 ('8','B','De fora para dentro: |x| = 5/2, 3/2, 1/2 ⇒ 6 soluções.'),
 ('9','E','f(y) = 0 ⇒ y = 1 ou 5; cada um gera um par que soma 6.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g4');if(!s)return;
  plot(s,{xmin:-3,xmax:7,ymin:-4,ymax:9,ticks:[[-1,'−1'],[2,'2'],[5,'5']],yticks:[[6,'6'],[-3,'−3']]},
   [{f:x=>Math.abs(2*x-4)-Math.abs(x+1),cor:'#1d4f91',rot:[5.2,1.6,'f']}],
   [[-1,6,'(−1, 6)'],[2,-3,'mínimo (2, −3)','#1f7a4d']]);
})();
(function(){const s=document.getElementById('g5');if(!s)return;
  const o={xmin:-3,xmax:5,ymin:-1,ymax:9,ticks:[[-2,'−2'],[-1,'−1'],[3,'3'],[4,'4']],yticks:[[4,'4'],[6,'6']]};
  const g=plot(s,o,[{f:x=>Math.abs(x+1)+Math.abs(x-3),cor:'#1d4f91'}],[]);
  el('polygon',{points:[[-2,6],[4,6],[3,4],[-1,4]].map(p=>g.X(p[0])+','+g.Y(p[1])).join(' '),fill:'#a67c1f','fill-opacity':.3,stroke:'#a67c1f','stroke-width':1.5},s);
  el('line',{x1:g.X(o.xmin),y1:g.Y(6),x2:g.X(o.xmax),y2:g.Y(6),stroke:'#b3261e','stroke-dasharray':'6 4','stroke-width':1.5},s);
  el('text',{x:g.X(4.2),y:g.Y(6.4),'font-size':12,'font-weight':700,fill:'#b3261e'},s,'y = 6');
  el('text',{x:g.X(0.2),y:g.Y(4.8),'font-size':12,'font-weight':700,fill:'#7a5a12'},s,'área 10');
})();
(function(){const s=document.getElementById('g7');if(!s)return;
  const o={xmin:-3.5,xmax:3.5,ymin:-2.5,ymax:2.5,ticks:[[-3,'−3'],[-1,'−1'],[1,'1'],[3,'3']],yticks:[[1,'1'],[-1,'−1']]};
  const f=x=>x<-1?-1+1.5*(x+3):x<1?-2*x:-2+1.5*(x-1);
  const g=plot(s,o,[{f:x=>(x<-3||x>3)?NaN:f(x),cor:'#1d4f91'}],
   [[-5/3,1,'','#1f7a4d'],[-0.5,1,'','#1f7a4d'],[3,1,'','#1f7a4d'],[-3,-1,'','#b3261e'],[0.5,-1,'','#b3261e'],[5/3,-1,'','#b3261e']]);
  [[1,'#1f7a4d','y = 1'],[-1,'#b3261e','y = −1']].forEach(([v,c,t])=>{
    el('line',{x1:g.X(o.xmin),y1:g.Y(v),x2:g.X(o.xmax),y2:g.Y(v),stroke:c,'stroke-dasharray':'6 4','stroke-width':1.3},s);
    el('text',{x:g.X(-3.4),y:g.Y(v)-6,'font-size':12,'font-weight':700,fill:c},s,t);});
})();
(function(){const s=document.getElementById('g8');if(!s)return;
  const o={xmin:-3.2,xmax:3.2,ymin:-0.3,ymax:1.6,ticks:[[-2.5,'−5/2'],[-1.5,'−3/2'],[-0.5,'−1/2'],[0.5,'1/2'],[1.5,'3/2'],[2.5,'5/2']],yticks:[[0.5,'1/2'],[1,'1']]};
  const g=plot(s,o,[{f:x=>Math.abs(Math.abs(Math.abs(x)-1)-1),cor:'#1d4f91'}],
   [-2.5,-1.5,-0.5,0.5,1.5,2.5].map(x=>[x,0.5,'','#1f7a4d']));
  el('line',{x1:g.X(o.xmin),y1:g.Y(.5),x2:g.X(o.xmax),y2:g.Y(.5),stroke:'#1f7a4d','stroke-dasharray':'6 4','stroke-width':1.3},s);
})();
'''
