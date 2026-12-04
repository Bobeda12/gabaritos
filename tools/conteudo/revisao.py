from gab import *

PASTA = 'revisao-aprofundada'
KEY = 'rev-aprof-respostas'
TITULO = 'Revisão Aprofundada'
CURTO = 'Revisão'
PAGE_TITLE = 'Revisão Aprofundada · Gabarito comentado'
DESC = 'Gabarito comentado da Revisão Aprofundada: função afim, conjuntos, exponencial, logaritmo, PA, quadrática, modular e inversa em questões da EsPCEx e da AFA.'
BANCAS = 'EsPCEx · AFA'
RODAPE = 'Questões de concursos da EsPCEx e da AFA.'

LADDER = [
 (1, 'Afim: área com os eixos', 'EsPCEx 2007 · triângulo retângulo', 2),
 (2, 'Pesquisa dos livros', 'EsPCEx 2022 · diagrama de três conjuntos', 3),
 (3, '4ˣ − 10·2ˣ + 16 &lt; 0', 'EsPCEx 2021 · t = 2ˣ', 2),
 (4, 'log x + log x³ + … + log x¹⁹⁹', 'EsPCEx 2009 · soma dos ímpares', 3),
 (5, 'Alunos em linhas', 'EsPCEx 2023 · soma de PA', 3),
 (6, 'Onde f não está definida', 'EsPCEx 2025 · condição de existência', 3),
 (7, 'Remédio com logaritmos', 'AFA 2010 · mudança de base', 3),
 (8, 'Camisas da formatura', 'AFA 2011 · faturamento quadrático', 3),
 (9, 'Área sob ||x − 4| − 2|', 'EsPCEx 2019 · triângulos', 3),
 (10, 'h(x) = f⁻¹(g(x))', 'AFA 2020 · inversa e composta', 4),
]

KIT = [
 tool('Afim e eixos', 'f(x) = ax + b corta o eixo y em b e o eixo x em −b/a',
      'Com os eixos, forma um triângulo retângulo de catetos |b| e |b/a|. Questão 1.',
      'f(x) = −2x + 6: cortes em (0, 6) e (3, 0), área 6·3/2 = 9.'),
 tool('Três conjuntos', 'preencha de dentro para fora',
      'Comece pela interseção tripla, depois as duplas (descontando a tripla), depois os “só”. Questão 2.',
      'A ∩ B = 10 e A ∩ B ∩ C = 4 ⇒ só A e B (sem C) = 6.'),
 tool('Exponencial com t', 't = aˣ (t &gt; 0)',
      '4ˣ = (2ˣ)², então vira inequação do 2º grau. Questão 3.',
      't² − 5t + 4 &lt; 0 ⇒ 1 &lt; t &lt; 4 ⇒ 0 &lt; x &lt; 2 (t = 2ˣ).'),
 tool('Logaritmo', 'log xⁿ = n·log x · log_{bᵏ} y = (1/k)·log_b y',
      'O expoente “desce” e a potência da base divide. Questões 4, 6 e 7.',
      'log₈ y = (1/3)·log₂ y, porque 8 = 2³.'),
 tool('Soma de PA', 'S = (a₁ + aₙ)·n/2  ·  1 + 3 + … + (2n − 1) = n²',
      'Soma dos n primeiros ímpares é n². Questões 4 e 5.',
      '1 + 3 + 5 + 7 = 16 = 4².'),
 tool('Máximo da quadrática', 'vértice em x = (x₁ + x₂)/2',
      'Com as raízes à mão, o vértice fica no meio delas. Se a variável é inteira, teste os inteiros vizinhos. Questão 8.',
      'R(n) = (10 − n)(5 + n): raízes 10 e −5, vértice em n = 2,5.'),
]

ARTS = []
ARTS.append(art(1, 'e', 'Afim: área com os eixos', 'EsPCEx 2007', 2,
 'Dada uma função do 1º grau f: ℝ → ℝ tal que f(x) = ax + b; a ≠ 0; a, b ∈ ℝ. A função f é decrescente e seu gráfico corta o eixo das ordenadas no ponto (0, 4). Sabendo-se que a região delimitada pelos eixos coordenados e a representação gráfica de f tem área igual a 20 unidades de área, a soma de a + b é igual a',
 [('a','−2/5'),('b','0'),('c','12/5'),('d','16/5'),('e','18/5')],
 'O valor de a + b.',
 'b = 4 (corte no eixo y). Decrescente com b &gt; 0, a reta corta o eixo x à direita, num ponto (r, 0). A região é um triângulo de catetos 4 e r.',
 'f(x) = ax + 3 com área 6: 3·r/2 = 6 ⇒ r = 4 ⇒ 0 = 4a + 3 ⇒ a = −3/4.',
 ['b = 4.',
  'Área: 4·r/2 = 20 ⇒ r = 10. A raiz é x = 10.',
  'f(10) = 0 ⇒ 10a + 4 = 0 ⇒ a = −2/5 (negativo, decrescente ✔).',
  'a + b = −2/5 + 4 = <b>18/5</b>.'],
 svgbox('g1', 400, 260, 'Reta decrescente cortando os eixos em 0 4 e 10 0, formando um triângulo de área 20', scroll=False),
 'E) 18/5',
 'marcar A, que é só o valor de a. A pergunta é a + b.',
 'área de afim com os eixos = |b|·|raiz|/2. A raiz é −b/a.'))

ARTS.append(art(2, 'c', 'Pesquisa dos livros', 'EsPCEx 2022', 3,
 'Foi realizada em uma escola uma pesquisa que gerou as seguintes informações:<br>– 30 alunos leem os livros A, B e C;<br>– 60 alunos leem os livros A e C;<br>– 40 alunos leem os livros B e C;<br>– 40 alunos leem os livros A e B;<br>– 150 alunos leem o livro A;<br>– 60 alunos leem somente o livro B;<br>– 90 alunos leem o livro C; e<br>– 120 alunos não leem livro nenhum.<br>De posse dessas informações, o número total de alunos que responderam a pesquisa é igual a',
 [('a','310.'),('b','350.'),('c','360.'),('d','390.'),('e','420.')],
 'O total de alunos pesquisados.',
 '“leem A e C” inclui quem lê os três. Preencha o diagrama de dentro para fora e some as sete regiões mais quem não lê nada.',
 '20 leem chá e café, 5 leem os três ⇒ 15 leem chá e café mas não o terceiro.',
 ['Centro (A, B, C): 30.',
  'Só A e C: 60 − 30 = 30. Só B e C: 40 − 30 = 10. Só A e B: 40 − 30 = 10.',
  'Só A: 150 − 30 − 30 − 10 = 80. Só B: 60 (dado). Só C: 90 − 30 − 30 − 10 = 20.',
  'Leem algum: 30 + 30 + 10 + 10 + 80 + 60 + 20 = 240.',
  'Total: 240 + 120 = <b>360</b>.'],
 table([['região','alunos'],['A, B e C','30'],['só A e C','30'],['só B e C','10'],['só A e B','10'],['só A','80'],['só B','60'],['só C','20'],['nenhum','120'],['total','360']]),
 'C) 360',
 'usar 60 (A e C) direto na região “só A e C”, contando os 30 do centro duas vezes.',
 'em diagramas de três conjuntos, sempre comece pelo centro.'))

ARTS.append(art(3, 'd', '4ˣ − 10·2ˣ + 16 &lt; 0', 'EsPCEx 2021', 2,
 f'O número de soluções inteiras que satisfaz a inequação 4{sup("x")} − 10·2{sup("x")} + 16 &lt; 0 é igual a',
 [('a','4.'),('b','3.'),('c','2.'),('d','1.'),('e','0.')],
 'Quantos inteiros resolvem a inequação.',
 f'4{sup("x")} = (2{sup("x")})². Com t = 2{sup("x")}, fica t² − 10t + 16 &lt; 0.',
 f't² − 6t + 8 &lt; 0 ⇒ 2 &lt; t &lt; 4 ⇒ 1 &lt; x &lt; 2: nenhum inteiro.',
 ['t² − 10t + 16 &lt; 0 ⇒ raízes 2 e 8 ⇒ 2 &lt; t &lt; 8.',
  f'2¹ &lt; 2{sup("x")} &lt; 2³ ⇒ 1 &lt; x &lt; 3.',
  'Único inteiro: x = 2 ⇒ <b>1</b> solução. Conferindo: 16 − 40 + 16 = −8 &lt; 0 ✔.'],
 '', 'D) 1',
 'contar os inteiros de t (3, 4, 5, 6, 7) em vez dos de x.',
 'resolva em t, volte para x e só então conte.'))

ARTS.append(art(4, 'e', 'log x + log x³ + … + log x¹⁹⁹', 'EsPCEx 2009', 3,
 f'Sabendo-se que log x + log x{sup(3)} + log x{sup(5)} + ⋯ + log x{sup(199)} = 10000, podemos afirmar que x pertence ao intervalo',
 [('a','[1, 3]'),('b','[3, 5]'),('c','[5, 7]'),('d','[7, 9]'),('e','[9, 11]')],
 'Em que intervalo está x.',
 'cada termo vira (expoente)·log x. Sobra log x vezes a soma dos ímpares de 1 a 199.',
 'log x + log x³ = 4·log x. Se isso vale 8, log x = 2 e x = 100.',
 ['Soma = (1 + 3 + 5 + ⋯ + 199)·log x.',
  'São 100 ímpares (de 1 a 199) ⇒ soma = 100² = 10000.',
  '10000·log x = 10000 ⇒ log x = 1 ⇒ x = <b>10</b>.'],
 '', 'E) [9, 11]',
 'contar 199 termos em vez de 100, ou somar os expoentes errado.',
 'quantidade de ímpares de 1 a (2n − 1) = n, e a soma = n².'))

ARTS.append(art(5, 'd', 'Alunos em linhas', 'EsPCEx 2023', 3,
 'Um grupo de 421 alunos da EsPCEx foi organizado para a apresentação de uma solenidade militar. Em determinada etapa, esses 421 alunos se posicionaram em N linhas, de modo que havia exatamente: 1 aluno na Linha 1; 2 alunos na Linha 2; 4 alunos na Linha 3; 6 alunos na Linha 4; e assim sucessivamente.<br>Ou seja, para cada número natural K, com 1 &lt; K ≤ N, o número de alunos posicionados na Linha K é igual a 2·(K − 1).<br>A figura abaixo ilustra a distribuição dos alunos nas quatro primeiras linhas.{FIG}Pode-se deduzir, com isso, que o número total de linhas, N, é igual a',
 [('a','18.'),('b','19.'),('c','20.'),('d','21.'),('e','40.')],
 'O número de linhas N.',
 'tirando o aluno da linha 1, as linhas 2 a N formam a PA 2, 4, 6, …, 2(N − 1), com N − 1 termos.',
 '4 linhas: 1 + (2 + 4 + 6) = 1 + 12 = 13 alunos. Fórmula: 1 + N(N − 1) = 1 + 12 ✔.',
 ['2 + 4 + ⋯ + 2(N − 1) = 2·(1 + 2 + ⋯ + (N − 1)) = N(N − 1).',
  'Total: 1 + N(N − 1) = 421 ⇒ N(N − 1) = 420.',
  '420 = 21·20 ⇒ <b>N = 21</b>.'],
 '', 'D) 21',
 'esquecer o aluno da linha 1 (N(N − 1) = 421 não fecha) ou marcar 20, o segundo fator.',
 'quando a primeira linha foge do padrão, separe-a e some o resto como PA.',
 fig=img('q5.png', 'Alunos nas quatro primeiras linhas: 1, 2, 4 e 6', 360)))

ARTS.append(art(6, 'c', 'Onde f não está definida', 'EsPCEx 2025', 3,
 f'Seja f uma função real definida por f(x) = log{sub(2)}(x² − x − 2) − log{sub(2)}(x² − x − 6). O valor da soma de todos os números inteiros para os quais f não está definida é igual a:',
 [('a','1'),('b','2'),('c','3'),('d','4'),('e','5')],
 'A soma dos inteiros fora do domínio.',
 'cada log exige logaritmando positivo. f existe onde os dois existem ao mesmo tempo; fora disso, não.',
 'log(x − 1) − log(x − 3): precisa x &gt; 1 e x &gt; 3 ⇒ x &gt; 3. Inteiros fora: …, 2, 3 (infinitos).',
 ['x² − x − 2 = (x − 2)(x + 1) &gt; 0 ⇒ x &lt; −1 ou x &gt; 2.',
  'x² − x − 6 = (x − 3)(x + 2) &gt; 0 ⇒ x &lt; −2 ou x &gt; 3.',
  'Os dois: x &lt; −2 ou x &gt; 3.',
  'Inteiros fora: −2, −1, 0, 1, 2, 3 ⇒ soma = <b>3</b>.'],
 '', 'C) 3',
 'juntar os logs num só, log₂[(x² − x − 2)/(x² − x − 6)], e exigir só o quociente positivo. Isso aceita pontos em que os dois são negativos, mas f original não existe lá.',
 'condição de existência se analisa na função como foi dada, antes de usar propriedades.'))

ARTS.append(art(7, 'd', 'Remédio com logaritmos', 'AFA 2010', 3,
 f'Um médico, apreciador de logaritmos, prescreveu um medicamento a um de seus pacientes, também apreciador de logaritmo, conforme a seguir.<br>Tomar x gotas do medicamento α de 8 em 8 horas. A quantidade de gotas y diária deverá ser calculada pela fórmula log{sub(8)} y = log{sub(2)} 6.<br>Considerando log 2 = {fr("3","10")} e log 3 = 0,48, é correto afirmar que log{sub(2)} x é um número do intervalo',
 [('a','[3, 4['),('b','[4, 5['),('c','[5, 6['),('d','[6, 7[')],
 'Em que intervalo está log₂ x.',
 'de 8 em 8 horas são 3 doses por dia, então y = 3x. Ache y passando log₈ para base 2.',
 'log₄ y = log₂ 3 ⇒ (1/2)·log₂ y = log₂ 3 ⇒ y = 9.',
 ['log₈ y = (1/3)·log₂ y = log₂ 6 ⇒ log₂ y = 3·log₂ 6 ⇒ y = 6³ = 216 gotas por dia.',
  'x = 216/3 = 72 gotas por dose.',
  'log₂ 72 = log₂ (8·9) = 3 + 2·log₂ 3 = 3 + 2·(0,48/0,3) = 3 + 3,2 = 6,2.',
  'Está em <b>[6, 7[</b>.'],
 '', 'D) [6, 7[',
 'usar y no lugar de x (log₂ 216 ≈ 7,7, fora das alternativas) ou esquecer que são 3 doses por dia.',
 'log₂ 3 = log 3 / log 2: com os valores dados, 0,48/0,3 = 1,6.'))

ARTS.append(art(8, 'b', 'Camisas da formatura', 'AFA 2011', 3,
 'Para angariar fundos de formatura, os cadetes do 1º ano da AFA vendem camisas de malha com o emblema da turma. Se o preço de venda de cada camisa é de 20 reais, eles vendem por mês 30 camisas.<br>Fizeram uma pesquisa e verificaram que, para cada 2 reais de desconto no preço de cada camisa, são vendidas 6 camisas a mais por mês.<br>Dessa forma, é correto afirmar que',
 [('a','é possível fazer mais de 10 descontos de 2 reais.'),('b','tanto faz vender as camisas por 12 reais cada uma ou 18 reais cada uma que o faturamento é o mesmo.'),('c','o máximo faturamento ocorre se são vendidas menos de 40 camisas por mês.'),('d','se o preço de venda de cada camisa é de 14 reais, então o faturamento é maior que 680 reais.')],
 'A afirmação correta sobre o faturamento.',
 'com n descontos: preço 20 − 2n e quantidade 30 + 6n. Faturamento R(n) = (20 − 2n)(30 + 6n), uma parábola com raízes n = 10 e n = −5.',
 'preço 10 − n, quantidade 5 + n: R = (10 − n)(5 + n). Vértice no meio das raízes 10 e −5: n = 2,5.',
 ['A) 10 descontos zeram o preço; mais que isso, preço negativo ✘.',
  'B) R$ 12 ⇒ n = 4: 12·54 = 648. R$ 18 ⇒ n = 1: 18·36 = 648. Iguais ✔.',
  'C) Vértice em n = 2,5; com n inteiro, n = 2 ou 3 dão R$ 672 com 42 ou 48 camisas (mais de 40) ✘.',
  'D) R$ 14 ⇒ n = 3: 14·48 = 672 &lt; 680 ✘.'],
 table([['descontos n','0','1','2','3','4','5'],['preço','20','18','16','14','12','10'],['camisas','30','36','42','48','54','60'],['faturamento','600','648','672','672','648','600']]),
 'B) 12 e 18 dão o mesmo faturamento',
 'em D, achar que o máximo passa de 680. Com n inteiro, o maior faturamento é 672.',
 'parábola é simétrica: n = 1 e n = 4 estão à mesma distância do vértice 2,5, então dão o mesmo valor.'))

ARTS.append(art(9, 'c', 'Área sob ||x − 4| − 2|', 'EsPCEx 2019', 3,
 'A área da região compreendida entre o gráfico da função f(x) = ||x − 4| − 2|, o eixo das abscissas e as retas x = 0 e x = 6 é igual a (em unidades de área)',
 [('a','2.'),('b','4.'),('c','6.'),('d','10.'),('e','12.')],
 'A área sob o gráfico de x = 0 a x = 6.',
 'desenhe: |x − 4| é um V com vértice em (4, 0); tirar 2 desce o V; o módulo de fora rebate a parte negativa para cima. Em [0, 6] aparecem só triângulos.',
 '|x − 2| em [0, 4]: dois triângulos de base 2 e altura 2, área 2 + 2 = 4.',
 ['Pontos: f(0) = 2, f(2) = 0, f(4) = 2, f(6) = 0.',
  'De 0 a 2: triângulo de base 2 e altura 2 ⇒ área 2.',
  'De 2 a 6: triângulo de base 4 e altura 2 (pico em x = 4) ⇒ área 4.',
  'Total: <b>6</b>.'],
 svgbox('g9', 400, 240, 'Gráfico em W de módulo de módulo de x menos 4 menos 2 entre 0 e 6 com área sombreada', scroll=False),
 'C) 6',
 'calcular a área de |x − 4| − 2 sem o módulo de fora, descontando a parte negativa.',
 'módulos encaixados: calcule f nos pontos de quebra e ligue com retas; a área sai em triângulos e trapézios.'))

ARTS.append(art(10, 'd', 'h(x) = f⁻¹(g(x))', 'AFA 2020', 4,
 f'Considere as funções f: ℝ* → ℝ − {{2}} e g: ℝ* → ℝ − {{2}} definidas por f(x) = 2 + {fr("1","2x")} e g(x) = x + 2 e, também, a função real h definida por h(x) = f⁻¹(g(x)). É correto afirmar que',
 [('a','a função h é par.'),('b','h(1) = 2'),('c','a função h NÃO é injetora.'),('d','h(x) = −2 ⇔ x = −1/4')],
 'A afirmação correta sobre h.',
 'ache f⁻¹ trocando x e y, depois troque a entrada por g(x) = x + 2.',
 'f(x) = 1 + 1/x ⇒ f⁻¹(x) = 1/(x − 1). Com g(x) = x + 1: f⁻¹(g(x)) = 1/x.',
 [f'y = 2 + {fr("1","2x")} ⇒ y − 2 = {fr("1","2x")} ⇒ x = {fr("1","2(y − 2)")} ⇒ f⁻¹(u) = {fr("1","2(u − 2)")}.',
  f'h(x) = f⁻¹(x + 2) = {fr("1","2x")}.',
  'A) h(−x) = −h(x): é ímpar ✘. B) h(1) = 1/2 ✘. C) 1/(2x) é injetora ✘.',
  'D) 1/(2x) = −2 ⇔ x = −1/4 ✔.'],
 '', 'D) h(x) = −2 ⇔ x = −1/4',
 'confundir f⁻¹ com 1/f e montar h(x) = 1/f(x + 2).',
 'f⁻¹(g(x)): primeiro a fórmula de f⁻¹, depois substitua a entrada por g(x).'))

RESUMO = [
 ('1','E','b = 4, raiz 10 ⇒ a = −2/5; a + b = 18/5.'),
 ('2','C','Diagrama de dentro para fora: 240 leem algo, mais 120.'),
 ('3','D','2 &lt; 2ˣ &lt; 8 ⇒ 1 &lt; x &lt; 3 ⇒ só x = 2.'),
 ('4','E','(1 + 3 + … + 199)·log x = 100²·log x ⇒ x = 10.'),
 ('5','D','1 + N(N − 1) = 421 ⇒ N = 21.'),
 ('6','C','Existe em x &lt; −2 ou x &gt; 3; fora: −2 a 3, soma 3.'),
 ('7','D','y = 216, x = 72; log₂ 72 = 3 + 3,2 = 6,2.'),
 ('8','B','R(1) = R(4) = 648: simétricos em torno de 2,5.'),
 ('9','C','Triângulos de área 2 e 4.'),
 ('10','D','h(x) = 1/(2x); h = −2 em x = −1/4.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g1');if(!s)return;
  const o={xmin:-1,xmax:11.5,ymin:-0.6,ymax:5,ticks:[[10,'10'],[5,'5']],yticks:[[4,'4']]};
  const g=plot(s,o,[{f:x=>4-0.4*x,cor:'#1d4f91',de:-1,ate:11.5}],[[0,4,''],[10,0,'']]);
  el('polygon',{points:[[0,0],[10,0],[0,4]].map(p=>g.X(p[0])+','+g.Y(p[1])).join(' '),fill:'#a67c1f','fill-opacity':.3,stroke:'none'},s);
  el('text',{x:g.X(2),y:g.Y(1),'font-size':12,'font-weight':700,fill:'#7a5a12'},s,'área 20');
  el('text',{x:g.X(5.5),y:g.Y(2.6),'font-size':12,'font-weight':700,fill:'#1d4f91'},s,'y = −2x/5 + 4');
})();
(function(){const s=document.getElementById('g9');if(!s)return;
  const o={xmin:-0.5,xmax:7,ymin:-0.5,ymax:3,ticks:[[2,'2'],[4,'4'],[6,'6']],yticks:[[2,'2']]};
  const g=plot(s,o,[{f:x=>Math.abs(Math.abs(x-4)-2),cor:'#1d4f91',de:-0.5,ate:7}],[]);
  el('polygon',{points:[[0,0],[0,2],[2,0],[4,2],[6,0]].map(p=>g.X(p[0])+','+g.Y(p[1])).join(' '),fill:'#a67c1f','fill-opacity':.3,stroke:'none'},s);
  el('text',{x:g.X(0.3),y:g.Y(0.4),'font-size':12,'font-weight':700,fill:'#7a5a12'},s,'2');
  el('text',{x:g.X(3.8),y:g.Y(0.6),'font-size':12,'font-weight':700,fill:'#7a5a12'},s,'4');
})();
'''
