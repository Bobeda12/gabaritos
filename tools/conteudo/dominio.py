from gab import *

PASTA = 'dominio-aprofundamento'
KEY = 'dom-aprof-respostas'
TITULO = 'Domínio, Contradomínio e Imagem'
CURTO = 'Domínio'
PAGE_TITLE = 'Domínio, Contradomínio e Imagem – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Domínio, Contradomínio e Imagem (aprofundamento): raízes e frações, domínio de composta, imagem de função racional, leitura de gráficos e transformações.'
BANCAS = 'Escola Naval · treino'
RODAPE = 'A questão 2 é adaptada da Escola Naval 2013; as demais são questões de treino.'

LADDER = [
 (1, '√(3 − √(x + 1))', 'raiz dentro de raiz', 2),
 (2, 'Domínio de f ∘ g', 'Escola Naval 2013 · duas restrições', 3),
 (3, 'Exatamente três inteiros', 'ajustar m na ponta do intervalo', 3),
 (4, 'Imagem de (2x + 1)/(x − 3)', 'o valor que nunca aparece', 2),
 (5, 'Mesma lei, contradomínios diferentes', 'imagem × contradomínio', 2),
 (6, 'f(x) = k − 2x em [1, 5] → [0, 10]', 'a imagem tem que caber', 3),
 (7, 'Domínio de 1/√f(x)', 'onde o gráfico está acima do eixo', 3),
 (8, 'Gráfico em três pedaços', 'bolinhas abertas e fechadas', 4),
 (9, 'g(x) = 3 − f(2x + 1)', 'transformações no domínio e na imagem', 4),
]

KIT = [
 tool('Domínio “natural”', 'os x em que a conta faz sentido',
      'Três vilões: denominador ≠ 0; raiz de índice par ≥ 0; raiz par no denominador &gt; 0. Questões 1, 2, 3 e 7.',
      '√(x − 2)/(x − 5): x ≥ 2 e x ≠ 5.'),
 tool('Contradomínio × imagem', 'Im(f) ⊂ CD(f)',
      'O contradomínio é o “alvo” declarado; a imagem é o que de fato é atingido. Questões 5 e 6.',
      'f: ℝ → ℝ, f(x) = x²: CD = ℝ, Im = [0, +∞[.'),
 tool('Para ser função', 'toda imagem precisa estar no contradomínio',
      'Se algum x do domínio cai fora do contradomínio, a lei não define função. Questões 5 e 6.',
      'x ↦ x² não define função de [−1, 1] em [0,5; 1]: f(0) = 0 fica fora.'),
 tool('Imagem de (ax + b)/(cx + d)', 'Im = ℝ − {a/c}',
      'Isole x em y = f(x); o valor de y que zera o denominador não é atingido. Questão 4.',
      '(x + 1)/(x − 2): y = 1 nunca aparece, Im = ℝ − {1}.'),
 tool('Ler no gráfico', 'domínio no eixo x · imagem no eixo y',
      'Projete o gráfico nos eixos. Bolinha aberta exclui o ponto. Questões 7 e 8.',
      'Segmento de (0, 1) fechado a (2, 3) aberto: D = [0, 2[, Im = [1, 3[.'),
 tool('Transformações', 'f(2x + 1) mexe no x; 3 − f(…) mexe no y',
      'Para o domínio, exija que o “de dentro” esteja no domínio de f. Para a imagem, aplique a conta de fora na imagem de f. Questão 9.',
      'D(f) = [0, 4]: f(2x) exige 0 ≤ 2x ≤ 4 ⇒ x ∈ [0, 2].'),
]

ARTS = []
ARTS.append(art(1, 'c', '√(3 − √(x + 1))', '', 2,
 f'Considere a função real definida por f(x) = {raiz("3 − " + raiz("x + 1"))}. A quantidade de números inteiros que pertencem ao domínio de f é:',
 [('a','4'),('b','9'),('c','10'),('d','11'),('e','infinita')],
 'Quantos inteiros estão no domínio.',
 'são duas raízes quadradas: a de dentro exige x + 1 ≥ 0, e a de fora exige 3 − √(x + 1) ≥ 0.',
 f'{raiz("2 − " + raiz("x"))}: x ≥ 0 e √x ≤ 2 ⇒ x ≤ 4. Domínio [0, 4], com 5 inteiros.',
 ['Raiz de dentro: x + 1 ≥ 0 ⇒ x ≥ −1.',
  'Raiz de fora: √(x + 1) ≤ 3 ⇒ x + 1 ≤ 9 ⇒ x ≤ 8.',
  'D(f) = [−1, 8]. Inteiros: −1, 0, 1, …, 8 ⇒ <b>10</b>.'],
 '', 'C) 10',
 'contar de 0 a 8 (9 inteiros) e esquecer o −1, ou esquecer a raiz de dentro e marcar “infinita”.',
 'raiz dentro de raiz: resolva de dentro para fora, juntando as condições.'))

ARTS.append(art(2, 'd', 'Domínio de f ∘ g', 'Escola Naval 2013 · adaptada', 3,
 f'Considere f e g funções reais de variável real definidas por f(x) = {fr("1","4x − 1")} e g(x) = {fr("1","x")}. Qual é o domínio da função composta (f ∘ g)(x)?',
 [('a','ℝ − {4}'),('b','ℝ − {1/4}'),('c','ℝ − {0, 1/4}'),('d','ℝ − {0, 4}'),('e','ℝ − {0, 1/4, 4}')],
 'Os x para os quais f(g(x)) existe.',
 'para calcular f(g(x)), primeiro g(x) precisa existir (x ≠ 0), e depois g(x) precisa estar no domínio de f (g(x) ≠ 1/4).',
 'f(x) = 1/(x − 2), g(x) = x²: precisa x² ≠ 2 ⇒ x ≠ ±√2. Nenhuma restrição vem de g.',
 ['g(x) existe ⇔ <b>x ≠ 0</b>.',
  f'f(g(x)) = {fr("1","4/x − 1")} exige 4/x − 1 ≠ 0 ⇒ <b>x ≠ 4</b>.',
  'D(f ∘ g) = ℝ − {0, 4}.',
  'Cuidado: simplificando dá x/(4 − x), que “esconde” a restrição x ≠ 0. Ela continua valendo.'],
 '', 'D) ℝ − {0, 4}',
 'simplificar para x/(4 − x) e marcar A, perdendo o x ≠ 0. Ou copiar a restrição de f (1/4) para x e marcar E.',
 'domínio da composta = x no domínio de g E g(x) no domínio de f. Tire as restrições antes de simplificar.'))

ARTS.append(art(3, 'b', 'Exatamente três inteiros', '', 3,
 f'Seja m um número real e considere a função f(x) = {fr(raiz("x − m"), raiz("7 − x"))}. Sabendo que o domínio de f contém exatamente três números inteiros, o conjunto de todos os valores possíveis de m é:',
 [('a','{m ∈ ℝ | 3 ≤ m &lt; 4}'),('b','{m ∈ ℝ | 3 &lt; m ≤ 4}'),('c','{m ∈ ℝ | 3 &lt; m &lt; 4}'),('d','{m ∈ ℝ | 4 &lt; m ≤ 5}'),('e','{4}')],
 'Para quais m o domínio tem exatamente 3 inteiros.',
 'o domínio é [m, 7[: x ≥ m pela raiz de cima e x &lt; 7 pela raiz de baixo (que não pode ser zero). Os três inteiros, contando do 6 para baixo, têm que ser 6, 5 e 4.',
 '[m, 3[ com exatamente dois inteiros: 2 e 1. Precisa 0 &lt; m ≤ 1. Teste m = 1: [1, 3[ tem 1 e 2 ✔; m = 0: tem 0, 1, 2 ✘.',
 ['x − m ≥ 0 ⇒ x ≥ m. 7 − x &gt; 0 ⇒ x &lt; 7. D = [m, 7[.',
  'Os inteiros que entram são 6, 5, 4 e só eles: 4 precisa entrar (m ≤ 4) e 3 não pode (m &gt; 3).',
  'Logo <b>3 &lt; m ≤ 4</b>.',
  'Testes: m = 4 ⇒ [4, 7[ ⊃ {4, 5, 6} ✔. m = 3 ⇒ entra o 3 também ✘.'],
 '', 'B) 3 &lt; m ≤ 4',
 'usar 7 − x ≥ 0 (esquecendo que está no denominador) e contar o 7. Ou errar a ponta: com m = 4 o 4 entra, porque a raiz de cima aceita zero.',
 'raiz par no numerador: ≥ 0. No denominador: &gt; 0. Depois teste as pontas com números.'))

ARTS.append(art(4, 'e', 'Imagem de (2x + 1)/(x − 3)', '', 2,
 f'Seja f : ℝ − {{3}} → ℝ a função definida por f(x) = {fr("2x + 1","x − 3")}. O conjunto imagem de f é:',
 [('a','ℝ'),('b','ℝ − {3}'),('c','ℝ − {−1/2}'),('d','ℝ − {2, 3}'),('e','ℝ − {2}')],
 'Todos os valores que f(x) assume.',
 'escreva y = f(x) e tente isolar x. O valor de y que impede isso é o único que fica fora da imagem.',
 'y = (x + 1)/(x − 2) ⇒ x = (2y + 1)/(y − 1): todo y serve, menos y = 1.',
 ['y(x − 3) = 2x + 1 ⇒ yx − 2x = 3y + 1 ⇒ x(y − 2) = 3y + 1.',
  'x = (3y + 1)/(y − 2): existe para todo y ≠ 2.',
  'y = 2 levaria a 0 = 7, impossível. <b>Im = ℝ − {2}</b>.',
  'Atalho: em (ax + b)/(cx + d), o valor proibido é a/c = 2/1.'],
 '', 'E) ℝ − {2}',
 'marcar B copiando a restrição do domínio (3). O 3 é proibido para x, não para y.',
 'função homográfica: domínio exclui o zero do denominador; imagem exclui a/c.'))

ARTS.append(art(5, 'c', 'Mesma lei, contradomínios diferentes', '', 2,
 'Considere as funções f : [−2, 2] → [0, 4] e g : [−2, 2] → [0, 10], ambas definidas pela lei x ↦ x². Analise as afirmativas:<br>I. Im(f) = Im(g) = [0, 4].<br>II. O contradomínio de g é o intervalo [0, 4].<br>III. A mesma lei x ↦ x² também define uma função h : [−2, 2] → [1, 4].<br>IV. Em f, o conjunto imagem coincide com o contradomínio; em g, o conjunto imagem é um subconjunto próprio do contradomínio.<br>Estão corretas:',
 [('a','apenas I.'),('b','apenas II e III.'),('c','apenas I e IV.'),('d','apenas I, III e IV.'),('e','apenas I, II e IV.')],
 'Quais afirmativas são verdadeiras.',
 'a imagem depende só do domínio e da lei: x² com x em [−2, 2] dá [0, 4]. O contradomínio é o que foi declarado na seta.',
 'p: {1, 2} → {1, 4, 9}, p(x) = x²: Im = {1, 4}, CD = {1, 4, 9}. O 9 está no alvo, mas ninguém acerta.',
 ['I. Mesmo domínio e mesma lei ⇒ mesma imagem [0, 4] ✔.',
  'II. O contradomínio de g foi declarado [0, 10] ✘.',
  'III. 0 está no domínio e 0² = 0 ∉ [1, 4]: não é função ✘.',
  'IV. Im(f) = [0, 4] = CD(f); Im(g) = [0, 4] ⊊ [0, 10] ✔.'],
 '', 'C) apenas I e IV',
 'confundir contradomínio com imagem na II, ou aceitar a III olhando só os valores 1 e 4 das pontas.',
 'contradomínio = o que foi escrito depois da seta. Imagem = o que a lei realmente produz.'))

ARTS.append(art(6, 'a', 'f(x) = k − 2x em [1, 5] → [0, 10]', '', 3,
 'Seja k um número real. Para que a lei f(x) = k − 2x defina uma função f : [1, 5] → [0, 10], o conjunto de todos os valores possíveis de k é:',
 [('a','[10, 12]'),('b','[0, 10]'),('c','[2, 12]'),('d','[10, 20]'),('e','[2, 20]')],
 'Para quais k todas as imagens caem dentro de [0, 10].',
 'f é decrescente: em [1, 5], vai de f(1) = k − 2 até f(5) = k − 10. Basta que esses dois extremos estejam em [0, 10].',
 'g(x) = k − x em [0, 2] → [0, 5]: g vai de k a k − 2. Precisa k ≤ 5 e k − 2 ≥ 0 ⇒ k ∈ [2, 5].',
 ['Maior valor: f(1) = k − 2 ≤ 10 ⇒ k ≤ 12.',
  'Menor valor: f(5) = k − 10 ≥ 0 ⇒ k ≥ 10.',
  'k ∈ <b>[10, 12]</b>.',
  'Teste k = 11: imagens de 1 a 9, dentro de [0, 10] ✔. k = 13: f(1) = 11 ✘.'],
 '', 'A) [10, 12]',
 'exigir que a imagem seja igual a [0, 10] (sobrejetora). O enunciado só pede que seja função: a imagem precisa caber.',
 'para uma lei definir função de A em B, toda imagem tem que estar em B. Com função monótona, basta checar as pontas.'))

ARTS.append(art(7, 'b', 'Domínio de 1/√f(x)', '', 3,
 f'O gráfico abaixo representa a função f : [−4, 5] → ℝ, formada por segmentos de reta.{{FIG}}A quantidade de números inteiros que pertencem ao domínio da função g(x) = {fr("1", raiz("f(x)"))} é:',
 [('a','3'),('b','4'),('c','5'),('d','6'),('e','7')],
 'Quantos inteiros estão no domínio de g.',
 'a raiz está no denominador: precisamos de f(x) &gt; 0 (estritamente). No gráfico, é onde a linha fica acima do eixo x.',
 'f com raízes −1 e 1, positiva entre elas: 1/√f(x) existe em ]−1, 1[, que tem um único inteiro, o 0.',
 ['Raízes de f no gráfico: x = −2, x = 2 e x = 4.',
  'f &gt; 0 em ]−2, 2[ e em ]4, 5] (f(5) = 1).',
  'Inteiros: −1, 0, 1 e 5 ⇒ <b>4</b>.',
  'Os zeros (−2, 2, 4) ficam de fora: zerariam o denominador.'],
 '', 'B) 4',
 'incluir os zeros (marcaria 7) ou esquecer o pedaço ]4, 5] no fim do gráfico.',
 '1/√f exige f &gt; 0; √f exige f ≥ 0; 1/f exige f ≠ 0.',
 fig=img('q7.png', 'Gráfico de f em segmentos de reta no intervalo de menos 4 a 5', 420)))

ARTS.append(art(8, 'd', 'Gráfico em três pedaços', '', 4,
 'O gráfico abaixo representa uma função real f, definida por três sentenças.{FIG}Considere as afirmativas:<br>I. Im(f) = ]−3, 4[.<br>II. −1 ∉ Im(f).<br>III. A equação f(x) = k tem exatamente duas soluções para todo k ∈ [1, 2], e somente para esses valores de k.<br>IV. D(f) = [−3, 4].<br>Estão corretas:',
 [('a','apenas I.'),('b','apenas II e IV.'),('c','apenas I e II.'),('d','apenas I e III.'),('e','apenas I, III e IV.')],
 'Quais afirmativas são verdadeiras.',
 'projete cada pedaço nos dois eixos, respeitando as bolinhas: aberta exclui, fechada inclui.',
 'segmento de (0, 0) fechado a (2, 2) aberto e outro de (2, 1) fechado a (3, 3) fechado: D = [0, 3], Im = [0, 3]; o x = 2 é coberto pelo segundo.',
 ['Pedaço 1: (−3, 1) fechado a (0, 4) aberto ⇒ x ∈ [−3, 0[, y ∈ [1, 4[.',
  'Pedaço 2: (0, −1) aberto a (2, 2) fechado ⇒ x ∈ ]0, 2], y ∈ ]−1, 2].',
  'Pedaço 3: (2, −3) aberto a (4, −1) fechado ⇒ x ∈ ]2, 4], y ∈ ]−3, −1].',
  'I. Im = ]−3, −1] ∪ ]−1, 2] ∪ [1, 4[ = ]−3, 4[ ✔.',
  'II. f(4) = −1, então −1 ∈ Im ✘.',
  'III. y ∈ [1, 2] é atingido pelos pedaços 1 e 2; fora disso, só por um pedaço (ou nenhum) ✔.',
  'IV. Em x = 0 as duas bolinhas são abertas: 0 ∉ D(f). D = [−3, 0[ ∪ ]0, 4] ✘.'],
 '', 'D) apenas I e III',
 'aceitar a IV sem notar que em x = 0 nenhum pedaço inclui o ponto. Ou aceitar a II olhando só a bolinha aberta em (0, −1) e esquecendo o (4, −1) fechado.',
 'conte as bolinhas: em cada x de emenda, pelo menos uma fechada para o x pertencer ao domínio.',
 fig=img('q8.png', 'Gráfico de f em três segmentos com bolinhas abertas e fechadas', 380)))

ARTS.append(art(9, 'e', 'g(x) = 3 − f(2x + 1)', '', 4,
 'Uma função f tem domínio D(f) = [−3, 5] e conjunto imagem Im(f) = [−2, 6]. Considere a função g definida por g(x) = 3 − f(2x + 1), cujo domínio é o maior subconjunto de ℝ para o qual a expressão acima faz sentido. O domínio e o conjunto imagem de g são, respectivamente:',
 [('a','[−5, 11] e [−3, 5]'),('b','[−1, 3] e [−3, 5]'),('c','[−2, 2] e [1, 9]'),('d','[−2, 2] e [−2, 6]'),('e','[−2, 2] e [−3, 5]')],
 'O domínio e a imagem de g.',
 'domínio: o que entra em f (2x + 1) tem que estar em [−3, 5]. Imagem: f(2x + 1) percorre toda a imagem de f, [−2, 6]; depois aplique “3 − ”.',
 'D(f) = [0, 4], Im(f) = [1, 2], h(x) = f(x − 1) + 5: x − 1 ∈ [0, 4] ⇒ x ∈ [1, 5]; Im = [6, 7].',
 ['Domínio: −3 ≤ 2x + 1 ≤ 5 ⇒ −4 ≤ 2x ≤ 4 ⇒ <b>x ∈ [−2, 2]</b>.',
  'Quando x percorre [−2, 2], 2x + 1 percorre todo [−3, 5], então f(2x + 1) percorre [−2, 6].',
  'Multiplicar por −1 inverte: −f ∈ [−6, 2]. Somar 3: <b>g ∈ [−3, 5]</b>.'],
 '', 'E) [−2, 2] e [−3, 5]',
 'aplicar a transformação “ao contrário” no domínio (calcular 2·(−3) + 1 e 2·5 + 1, marcando A) ou esquecer de inverter os extremos no “3 − f”.',
 'mudança dentro de f afeta o domínio (resolva a desigualdade); mudança fora de f afeta a imagem (aplique a conta nos extremos, invertendo se multiplicar por negativo).'))

RESUMO = [
 ('1','C','x ≥ −1 e √(x + 1) ≤ 3 ⇒ [−1, 8], 10 inteiros.'),
 ('2','D','x ≠ 0 (g) e 4/x − 1 ≠ 0 ⇒ x ≠ 4.'),
 ('3','B','D = [m, 7[; para ter só 4, 5, 6: 3 &lt; m ≤ 4.'),
 ('4','E','Homográfica: a imagem exclui a/c = 2.'),
 ('5','C','Imagem é igual nas duas; contradomínio é o declarado.'),
 ('6','A','f(1) = k − 2 ≤ 10 e f(5) = k − 10 ≥ 0.'),
 ('7','B','f &gt; 0 em ]−2, 2[ e ]4, 5]: −1, 0, 1, 5.'),
 ('8','D','Im = ]−3, 4[; em x = 0 as duas bolinhas são abertas.'),
 ('9','E','2x + 1 ∈ [−3, 5] ⇒ x ∈ [−2, 2]; 3 − [−2, 6] = [−3, 5].'),
]
