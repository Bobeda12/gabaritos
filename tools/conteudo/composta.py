from gab import *

PASTA = 'composta-aprofundamento'
KEY = 'comp-aprof-respostas'
TITULO = 'Função Composta'
CURTO = 'Composta'
PAGE_TITLE = 'Função Composta – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Função Composta (aprofundamento): achar f a partir de f(2x − 1), ordem da composição, tabelas, gráficos, f(f(x)) = k e compostas repetidas com ciclos.'
BANCAS = 'AFA · EFOMM · treino'
RODAPE = 'Questões 7 (AFA 2011, adaptada) e 8 (EFOMM 2022); as demais são questões de treino.'

LADDER = [
 (1, 'f(2x − 1) = 4x² + 2x', 'troca de variável', 2),
 (2, 'f ∘ g × g ∘ f', 'a ordem importa', 2),
 (3, 'f(g(1)) = 10 e g(f(1)) = 8', 'sistema com a e b', 2),
 (4, 'Tabela de f e g', 'f(g(x)) = g(f(x)) ponto a ponto', 2),
 (5, 'Raízes de f(g(x))', 'g(x) tem que ser raiz de f', 3),
 (6, 'f(f(x)) = 6 pelo gráfico', 'resolver em camadas', 4),
 (7, 'f ∘ f ∘ f(x) = x', 'AFA 2011 · ciclos', 3),
 (8, 'f²⁰²²(4)', 'EFOMM 2022 · período do ciclo', 3),
]

KIT = [
 tool('O que é f ∘ g', '(f ∘ g)(x) = f(g(x))',
      'Primeiro aplica g, depois f: lê-se de dentro para fora. Questões 2, 3 e 4.',
      'f(x) = x + 1, g(x) = 2x: f(g(3)) = f(6) = 7; g(f(3)) = g(4) = 8.'),
 tool('Ordem importa', 'em geral f ∘ g ≠ g ∘ f',
      'Teste com um número antes de acreditar numa igualdade. Questão 2.',
      'f(x) = x², g(x) = x + 1: f(g(1)) = 4, g(f(1)) = 2.'),
 tool('Achar f de f(ax + b)', 'chame t = ax + b e isole x',
      'Substitua x por (t − b)/a no lado direito; depois troque t por x. Questão 1.',
      'f(x + 1) = 2x ⇒ t = x + 1, x = t − 1 ⇒ f(t) = 2t − 2.'),
 tool('Resolver f(g(x)) = k', 'camadas: primeiro f(u) = k, depois g(x) = u',
      'Ache todos os u com f(u) = k; para cada um, resolva g(x) = u. Questões 5 e 6.',
      'f(u) = u², f(g(x)) = 9 com g(x) = x − 1: u = ±3 ⇒ x = 4 ou x = −2.'),
 tool('Gráfico e f(x) = k', 'conte os cortes com a reta y = k',
      'Cada corte da reta horizontal com o gráfico é uma solução. Questão 6.',
      'Um “V” com vértice em (0, 0) cortado por y = 2 ⇒ 2 soluções.'),
 tool('Compostas repetidas', 'ciclo de tamanho p ⇒ fⁿ depende de n mod p',
      'Siga a sequência até ela voltar ao começo; depois use o resto da divisão. Questões 7 e 8.',
      'f: 1→2→3→1 (ciclo 3). f¹⁰(1): 10 = 3·3 + 1 ⇒ f¹⁰(1) = f(1) = 2.'),
]

ARTS = []
ARTS.append(art(1, 'a', 'f(2x − 1) = 4x² + 2x', '', 2,
 'Sabe-se que f(2x − 1) = 4x² + 2x para todo x real. A lei da função f é:',
 [('a','f(x) = x² + 3x + 2'),('b','f(x) = 4x² + 2x'),('c','f(x) = x² + x'),('d','f(x) = 2x² + 3x + 2'),('e','f(x) = x² + 4x + 3')],
 'A fórmula de f(x).',
 'o que entra em f é 2x − 1. Chame isso de t, escreva x em função de t e substitua.',
 'f(x + 2) = x² ⇒ t = x + 2 ⇒ x = t − 2 ⇒ f(t) = (t − 2)². Conferindo: f(5) = 9 = 3² ✔ (x = 3).',
 ['t = 2x − 1 ⇒ x = (t + 1)/2.',
  '4x² = (t + 1)² = t² + 2t + 1 e 2x = t + 1.',
  'f(t) = t² + 2t + 1 + t + 1 = t² + 3t + 2 ⇒ <b>f(x) = x² + 3x + 2</b>.',
  'Teste: x = 1 dá f(1) = 4 + 2 = 6; pela resposta, f(1) = 1 + 3 + 2 = 6 ✔.'],
 '', 'A) f(x) = x² + 3x + 2',
 'marcar B, achando que f é o lado direito. Esse é o valor de f no ponto 2x − 1, não em x.',
 'sempre teste a resposta com um número: escolha x, calcule 2x − 1 e veja se a fórmula encontrada dá o mesmo valor.'))

ARTS.append(art(2, 'c', 'f ∘ g × g ∘ f', '', 2,
 'Considere as funções reais f(x) = 2x + 1 e g(x) = x² e analise as afirmações abaixo.<br>I) (f ∘ g)(x) = (g ∘ f)(x) para todo x real.<br>II) f(f(x)) = [f(x)]² para todo x real.<br>III) (f ∘ g)(0) = f(0).<br>IV) (f ∘ g)(−1) = (f ∘ g)(1).<br>São verdadeiras apenas as afirmações:',
 [('a','I e II'),('b','II e III'),('c','III e IV'),('d','I e IV'),('e','I, III e IV')],
 'Quais afirmações são verdadeiras.',
 'calcule as compostas: f(g(x)) = 2x² + 1 e g(f(x)) = (2x + 1)². Depois teste cada afirmação com números.',
 'x = 1: f(g(1)) = f(1) = 3, g(f(1)) = g(3) = 9. Já mostra que f ∘ g ≠ g ∘ f.',
 ['I. 2x² + 1 × (2x + 1)²: em x = 1 dá 3 e 9 ✘.',
  'II. f(f(x)) = 2(2x + 1) + 1 = 4x + 3; [f(x)]² = (2x + 1)². Em x = 0: 3 × 1 ✘.',
  'III. (f ∘ g)(0) = f(0) = 1, porque g(0) = 0 ✔.',
  'IV. g(−1) = g(1) = 1 ⇒ f(g(−1)) = f(g(1)) = 3 ✔.'],
 table([['x','g(x)','f(g(x))','f(x)','g(f(x))'],['−1','1','3','−1','1'],['0','0','1','1','1'],['1','1','3','3','9']]),
 'C) III e IV',
 'confundir f(f(x)) (aplicar f duas vezes) com [f(x)]² (elevar o resultado ao quadrado).',
 'f ∘ f é “f de f”, não “f vezes f”. E g par (g(−x) = g(x)) faz f ∘ g par também.'))

ARTS.append(art(3, 'd', 'f(g(1)) = 10 e g(f(1)) = 8', '', 2,
 'Sejam f e g funções reais definidas por f(x) = 3x + a e g(x) = x + b, com a e b reais. Sabendo que f(g(1)) = 10 e g(f(1)) = 8, o valor do produto a · b é:',
 [('a','1'),('b','2'),('c','3'),('d','4'),('e','5')],
 'O produto a · b.',
 'calcule as duas compostas em x = 1 de dentro para fora e monte um sistema em a e b.',
 'f(x) = x + a, g(x) = 2x: f(g(1)) = 2 + a = 5 ⇒ a = 3.',
 ['g(1) = 1 + b ⇒ f(g(1)) = 3(1 + b) + a = 10 ⇒ a + 3b = 7.',
  'f(1) = 3 + a ⇒ g(f(1)) = 3 + a + b = 8 ⇒ a + b = 5.',
  'Subtraindo: 2b = 2 ⇒ b = 1 e a = 4.',
  'a · b = <b>4</b>. Conferindo: g(1) = 2, f(2) = 10 ✔; f(1) = 7, g(7) = 8 ✔.'],
 '', 'D) 4',
 'calcular f(g(1)) como f(1)·g(1) ou errar a ordem (aplicar f primeiro na primeira equação).',
 'composição em um ponto: calcule o de dentro como número, depois jogue no de fora.'))

ARTS.append(art(4, 'c', 'Tabela de f e g', '', 2,
 'A tabela abaixo apresenta todos os valores de duas funções f e g, definidas no conjunto {1, 2, 3, 4, 5}.' +
 table([['x','1','2','3','4','5'],['f(x)','2','1','4','5','3'],['g(x)','3','5','4','1','2']]) +
 'O número de valores de x para os quais f(g(x)) = g(f(x)) é:',
 [('a','0'),('b','1'),('c','2'),('d','3'),('e','5')],
 'Quantos x satisfazem f(g(x)) = g(f(x)).',
 'não há atalho: calcule as duas compostas para cada x, lendo a tabela duas vezes.',
 'x = 1: g(1) = 3 ⇒ f(3) = 4. f(1) = 2 ⇒ g(2) = 5. Deu 4 × 5, diferente.',
 ['Monte as duas linhas (tabela abaixo).',
  'Coincidem em x = 2 (3 = 3) e x = 4 (2 = 2).',
  'Resposta: <b>2</b> valores.'],
 table([['x','1','2','3','4','5'],['g(x)','3','5','4','1','2'],['f(g(x))','4','3','5','2','1'],['f(x)','2','1','4','5','3'],['g(f(x))','5','3','1','2','4']]),
 'C) 2',
 'ler a linha errada da tabela no segundo passo (usar f onde era g). Escreva a linha intermediária.',
 'em tabelas, escreva a linha do “de dentro” antes de calcular a composta.'))

ARTS.append(art(5, 'b', 'Raízes de f(g(x))', '', 3,
 'O gráfico abaixo representa uma função real f.{FIG}Sendo g(x) = 2x − 1, as raízes reais da função composta f(g(x)) são:',
 [('a','−2 e 3'),('b','−1/2 e 2'),('c','−5 e 5'),('d','−3/2 e 1'),('e','−1 e 4')],
 'Os x com f(g(x)) = 0.',
 'f(g(x)) = 0 exige que g(x) seja uma raiz de f. No gráfico, f corta o eixo x em −2 e 3.',
 'f com raízes 1 e 4, g(x) = x + 1: x + 1 = 1 ⇒ x = 0; x + 1 = 4 ⇒ x = 3.',
 ['Raízes de f: u = −2 e u = 3.',
  '2x − 1 = −2 ⇒ x = −1/2.',
  '2x − 1 = 3 ⇒ x = 2.',
  'Raízes de f ∘ g: <b>−1/2 e 2</b>.'],
 '', 'B) −1/2 e 2',
 'marcar A (as raízes de f) ou calcular g(−2) e g(3) (dá −5 e 5, alternativa C): é g(x) que tem que valer −2 e 3, não x.',
 'raiz de f(g(x)): resolva g(x) = (cada raiz de f).',
 fig=img('q5.png', 'Gráfico de f com raízes em menos 2 e 3', 420)))

ARTS.append(art(6, 'd', 'f(f(x)) = 6 pelo gráfico', '', 4,
 'O gráfico abaixo representa a função f: [0, 6] → ℝ, formada por três segmentos de reta.{FIG}O número de soluções da equação f(f(x)) = 6 é:',
 [('a','0'),('b','1'),('c','2'),('d','3'),('e','4')],
 'Quantos x satisfazem f(f(x)) = 6.',
 'chame u = f(x). Primeiro: para quais u temos f(u) = 6? Depois conte quantos x dão f(x) = u.',
 'g com máximo 4 só em x = 1: g(g(x)) = 4 ⇔ g(x) = 1. Basta contar cortes de y = 1 com o gráfico.',
 ['Pontos do gráfico: (0, 2), (2, 6), (4, 0), (6, 4).',
  'f(u) = 6 só em u = 2 (o pico). Então f(f(x)) = 6 ⇔ f(x) = 2.',
  'f(x) = 2: x = 0 (início), um x entre 2 e 4 (descida de 6 até 0: x = 10/3) e um x entre 4 e 6 (subida de 0 a 4: x = 5).',
  'Total: <b>3</b> soluções.'],
 svgbox('g6', 400, 300, 'Gráfico de f cortado pela reta y igual a 2 em três pontos', scroll=False),
 'D) 3',
 'contar só os cortes do segundo segmento ou esquecer o x = 0, na ponta do gráfico.',
 'f(f(x)) = k: ache os u com f(u) = k e depois conte os cortes de y = u com o gráfico.',
 fig=img('q6.png', 'Gráfico de f com três segmentos: 0 2, 2 6, 4 0 e 6 4', 320)))

ARTS.append(art(7, 'c', 'f ∘ f ∘ f(x) = x', 'AFA 2011 · adaptada', 3,
 'Considere o conjunto A = {0, 1, 2, 3, 4} e a função f: A → A tal que f(4) = 2 e f(x) = x + 1, se x ≠ 4. A soma dos valores de x para os quais (f ∘ f ∘ f)(x) = x é:',
 [('a','4'),('b','5'),('c','9'),('d','10')],
 'A soma dos x que voltam a si mesmos depois de três aplicações.',
 'faça o “mapa de setas”: 0 → 1 → 2 → 3 → 4 → 2. Quem está num ciclo de tamanho 3 volta a si depois de 3 passos.',
 'h: 1 → 2 → 1 e 3 → 3. h(h(x)) = x para todos (ciclo 2 e ponto fixo).',
 ['Setas: 0→1, 1→2, 2→3, 3→4, 4→2.',
  'Ciclo: 2 → 3 → 4 → 2 (tamanho 3). Então f³(2) = 2, f³(3) = 3, f³(4) = 4.',
  'f³(0) = 3 e f³(1) = 4: não voltam.',
  'Soma: 2 + 3 + 4 = <b>9</b>.'],
 table([['x','0','1','2','3','4'],['f(x)','1','2','3','4','2'],['f(f(x))','2','3','4','2','3'],['f³(x)','3','4','2','3','4']]),
 'C) 9',
 'incluir o 0 ou o 1 (soma 10): eles entram no ciclo, mas não voltam ao ponto de partida.',
 'compostas repetidas em conjunto finito: desenhe as setas e procure os ciclos.'))

ARTS.append(art(8, 'b', 'f²⁰²²(4)', 'EFOMM 2022', 3,
 'Seja a função f definida por f(1) = 4; f(2) = 1; f(3) = 3; f(4) = 5 e f(5) = 2. Considere, por exemplo, que f³(x) = f(f(f(x))) é a composta de f três vezes e que fⁿ(x) é a n-ésima composta da função f. O valor de f²⁰²²(4) é:',
 [('a','1'),('b','2'),('c','4'),('d','5'),('e','6')],
 'O resultado de aplicar f 2022 vezes a partir de 4.',
 'siga 4 pelas setas até voltar a ele: 4 → 5 → 2 → 1 → 4. Ciclo de tamanho 4. Só importa o resto de 2022 por 4.',
 'ciclo a → b → c → a (tamanho 3): f⁷(a) = f¹(a) = b, porque 7 = 2·3 + 1.',
 ['f(4) = 5, f²(4) = 2, f³(4) = 1, f⁴(4) = 4 (voltou).',
  '2022 = 4·505 + 2 ⇒ f²⁰²²(4) = f²(4).',
  'f²(4) = <b>2</b>.'],
 table([['n','0','1','2','3','4','…','2022'],['fⁿ(4)','4','5','2','1','4','…','2']]),
 'B) 2',
 'errar o resto (2022 é par, mas o ciclo é de tamanho 4, não 2) ou começar a contagem do 1 em vez do 0.',
 'fⁿ dentro de um ciclo de tamanho p: calcule n mod p e ande só esse resto.'))

RESUMO = [
 ('1','A','t = 2x − 1, x = (t + 1)/2 ⇒ f(t) = t² + 3t + 2.'),
 ('2','C','f ∘ g = 2x² + 1, g ∘ f = (2x + 1)²: só III e IV.'),
 ('3','D','a + 3b = 7 e a + b = 5 ⇒ a = 4, b = 1.'),
 ('4','C','Linhas f(g(x)) e g(f(x)) coincidem em x = 2 e 4.'),
 ('5','B','2x − 1 = −2 ou 3 ⇒ x = −1/2 ou 2.'),
 ('6','D','f(u) = 6 só em u = 2; y = 2 corta três vezes.'),
 ('7','C','Ciclo 2 → 3 → 4 → 2: soma 9.'),
 ('8','B','Ciclo 4 → 5 → 2 → 1; 2022 mod 4 = 2 ⇒ 2.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g6');if(!s)return;
  const o={xmin:-0.5,xmax:6.5,ymin:-0.5,ymax:6.8,ticks:[[2,'2'],[4,'4'],[5,'5'],[6,'6']],yticks:[[2,'2'],[6,'6']]};
  const g=plot(s,o,[{f:x=>np(x),cor:'#1d4f91',de:0,ate:6}],[[0,2,'x = 0','#1f7a4d'],[10/3,2,'10/3','#1f7a4d'],[5,2,'x = 5','#1f7a4d'],[2,6,'(2, 6)']]);
  function np(x){return x<=2?2+2*x:x<=4?6-3*(x-2):2*(x-4);}
  el('line',{x1:g.X(o.xmin),y1:g.Y(2),x2:g.X(o.xmax),y2:g.Y(2),stroke:'#1f7a4d','stroke-dasharray':'6 4','stroke-width':1.3},s);
  el('text',{x:g.X(5.6),y:g.Y(2.3),'font-size':12,'font-weight':700,fill:'#1f7a4d'},s,'y = 2');
})();
'''
