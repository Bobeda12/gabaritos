from gab import *

PASTA = 'inicio-funcoes-aprofundamento'
KEY = 'ini-aprof-respostas'
TITULO = 'Início de Funções'
CURTO = 'Funções'
PAGE_TITLE = 'Início de Funções – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Início de Funções (aprofundamento): leitura de gráficos, domínio, função afim em problemas, equações funcionais e sequências periódicas.'
BANCAS = 'AFA · EsPCEx · EFOMM · EPCAR'
RODAPE = 'Questões de concursos: AFA, EsPCEx, EFOMM e EPCAR (algumas adaptadas).'

LADDER = [
 (1, 'Leitura de gráfico', 'AFA 2024 · sinal, crescimento e raízes', 2),
 (2, 'Domínio com raiz e fração', 'EsPCEx 2011', 2),
 (3, 'Reciclagem de alumínio', 'EsPCEx 2007 · reta por dois pontos', 2),
 (4, 'Dois eletricistas', 'AFA 2015 · comparar duas retas', 3),
 (5, 'Custo × faturamento', 'AFA 2010 · lucro com x inteiro', 3),
 (6, 'f(5x + 2) = 5f(x) + 2', 'EsPCEx 1997 · igualar coeficientes', 2),
 (7, 'f(1007) por recorrência', 'EFOMM 2010 · período 4', 4),
 (8, 'f(x) = 1/(2x + 2)', 'EPCAR 2018 · achar a primeiro', 3),
 (9, 'Máximo e mínimo de f(x)/g(y)', 'EsPCEx 2011 · numerador e denominador', 3),
 (10, 'f(xy) = −f(−y)/x', 'EFOMM 2017 · escolher valores', 4),
]

KIT = [
 tool('Ler um gráfico', 'raiz = corta o eixo x · sinal = acima/abaixo',
      'Crescente: sobe da esquerda para a direita. Máximo e mínimo: picos e vales. Questão 1.',
      'Gráfico que corta o eixo x em −1 e 3 e fica abaixo entre eles: f(x) &lt; 0 para −1 &lt; x &lt; 3.'),
 tool('Domínio', 'denominador ≠ 0 · raiz par ≥ 0',
      'Junte todas as condições. Questão 2.',
      '√x/(x − 1): x ≥ 0 e x ≠ 1.'),
 tool('Reta por dois pontos', 'a = Δy/Δx · b = valor em x = 0',
      'Coeficiente angular é a taxa (R$ por metro, MWh por %). O linear é o valor fixo. Questões 3, 4 e 5.',
      '(2, 7) e (4, 11): a = 4/2 = 2; 7 = 2·2 + b ⇒ b = 3. y = 2x + 3.'),
 tool('Comparar duas retas', 'iguale para achar o empate',
      'Antes do empate uma é menor, depois a outra. Questões 4 e 5.',
      '50 + 2x e 4,5x: empatam em x = 20; abaixo disso a segunda é mais barata.'),
 tool('Equação funcional', 'substitua valores espertos',
      'x = 0, x = 1, y = 1, y = −1… cada escolha revela uma informação. Questões 6, 8 e 10.',
      'f(x + y) = f(x) + f(y) com x = y = 0 ⇒ f(0) = 2f(0) ⇒ f(0) = 0.'),
 tool('Recorrência periódica', 'calcule até repetir',
      'Se f(4) = f(0), a sequência repete de 4 em 4; use o resto da divisão. Questão 7.',
      'Sequência 2, 5, 2, 5, … (período 2): o 101º termo (posição ímpar) é 2.'),
]

ARTS = []
ARTS.append(art(1, 'c', 'Leitura de gráfico', 'AFA 2024', 2,
 'Sobre a função real f : [a, b] → ℝ, representada pelo gráfico abaixo, é correto afirmar que{FIG}',
 [('a','f(x) &gt; 0 ∀x ∈ ]a, 0['),('b','f é decrescente ∀x ∈ [0, m['),('c','se x ∈ [d, e] então f(x) ≤ 0'),('d','f tem apenas duas raízes reais.')],
 'A afirmação verdadeira sobre o gráfico.',
 'raízes são os pontos em que o gráfico corta o eixo x: c, d e e. Entre duas raízes consecutivas o sinal não muda.',
 'g com raízes 1 e 4 e vale em x = 2: g(x) ≤ 0 em [1, 4], incluindo as raízes (lá vale 0).',
 ['A) Entre a e c o gráfico está abaixo do eixo: f &lt; 0 ali ✘.',
  'B) Logo depois de 0 o gráfico ainda sobe até o pico; só depois desce ✘.',
  'C) Entre d e e o gráfico está abaixo do eixo (vale até m), e em d e e vale 0: f ≤ 0 ✔.',
  'D) São três raízes: c, d e e ✘.'],
 '', 'C) f(x) ≤ 0 em [d, e]',
 'marcar B achando que o pico está em x = 0. Olhe o gráfico: o ponto (0, b/5) está na subida.',
 'para sinal, olhe só se o gráfico está acima ou abaixo do eixo x; para crescimento, olhe se sobe ou desce.',
 fig=img('q1.png', 'Gráfico de f com raízes c, d, e, mínimo em m', 440)))

ARTS.append(art(2, 'e', 'Domínio com raiz e fração', 'EsPCEx 2011', 2,
 f'O domínio da função real f(x) = {fr(raiz("2 − x"), "x² − 8x + 12")} é',
 [('a',']2, ∞['),('b',']2, 6['),('c',']−∞, 6]'),('d',']−2, 2]'),('e',']−∞, 2[')],
 'Os x em que f está definida.',
 'duas condições: a raiz exige 2 − x ≥ 0; o denominador não pode zerar (x² − 8x + 12 = 0 em x = 2 e x = 6).',
 '√(3 − x)/(x − 3): x ≤ 3 e x ≠ 3 ⇒ x &lt; 3.',
 ['Raiz: 2 − x ≥ 0 ⇒ x ≤ 2.',
  'Denominador: x² − 8x + 12 = (x − 2)(x − 6) ≠ 0 ⇒ x ≠ 2 e x ≠ 6.',
  'Juntando: x ≤ 2 e x ≠ 2 ⇒ <b>x &lt; 2</b>. O 6 já estava fora.'],
 '', 'E) ]−∞, 2[',
 'esquecer que x = 2 zera o denominador e deixar o intervalo fechado em 2.',
 'domínio: liste todas as condições e faça a interseção na reta.'))

ARTS.append(art(3, 'c', 'Reciclagem de alumínio', 'EsPCEx 2007 · adaptada', 2,
 'A questão da reciclagem do alumínio ganha cada vez mais importância nos dias atuais, principalmente pelo fato de que a quantidade de energia necessária para se produzir 1 kg de alumínio por meio de reciclagem corresponde a apenas 5% da energia necessária para obter-se esse mesmo kg de alumínio a partir do minério. O gráfico a seguir mostra a quantidade de energia necessária para obter-se certa massa de alumínio em função do percentual de alumínio reciclado existente nessa massa.{FIG}Identificando a energia consumida por E e a porcentagem de alumínio reciclado por P, pode-se afirmar que a função que representa esse processo é',
 [('a',f'E = −{fr("21","10")}P + 200'),('b',f'E = −{fr("19","10")}P + 210'),('c',f'E = −{fr("19","10")}P + 200'),('d',f'E = −{fr("21","10")}P + 210'),('e',f'E = {fr("19","10")}P + 10')],
 'A lei E = aP + b da reta do gráfico.',
 'o gráfico é uma reta que passa por (50, 105) e (100, 10). Calcule a inclinação e depois o valor em P = 0.',
 '(0, 8) e (4, 0): a = (0 − 8)/4 = −2, b = 8 ⇒ y = −2x + 8.',
 ['a = (10 − 105)/(100 − 50) = −95/50 = −19/10.',
  'E(50) = 105 ⇒ −19/10·50 + b = 105 ⇒ −95 + b = 105 ⇒ b = 200.',
  '<b>E = −19P/10 + 200</b>. Conferindo: E(100) = −190 + 200 = 10 ✔.',
  'Sentido físico: com 0% reciclado gasta 200; com 100%, 10, que é 5% de 200 ✔.'],
 '', 'C) E = −19P/10 + 200',
 'marcar B (b = 210): somou 105 + 105 em vez de usar a inclinação para voltar até P = 0.',
 'reta com dois pontos: inclinação primeiro, depois substitua um ponto para achar b. Confira com o outro ponto.',
 fig=img('q3.png', 'Gráfico da energia consumida em função da porcentagem reciclada', 440)))

ARTS.append(art(4, 'd', 'Dois eletricistas', 'AFA 2015', 3,
 'Para fazer uma instalação elétrica em sua residência, Otávio contactou dois eletricistas.<br>O Sr. Luiz cobra uma parte fixa pelo orçamento mais uma parte que depende da quantidade de metros de fio requerida pelo serviço. O valor total do seu serviço está descrito no seguinte gráfico:{FIG}Já o Sr. José cobra, apenas, R$ 4,50 por metro de fio utilizado e não cobra a parte fixa pelo orçamento.<br>Com relação às informações acima, é correto afirmar que',
 [('a','o valor da parte fixa cobrada pelo Sr. Luiz é maior do que R$ 60,00.'),('b','o Sr. Luiz cobra mais de R$ 2,50 por metro de fio instalado.'),('c','sempre será mais vantajoso contratar o serviço do Sr. José.'),('d','se forem gastos 20 m de fio não haverá diferença de valor total cobrado entre os eletricistas.')],
 'A afirmação correta sobre os dois preços.',
 'do gráfico do Sr. Luiz: 15 m custam R$ 80 e 25 m custam R$ 100. Ache a reta L(x) = ax + b e compare com J(x) = 4,5x.',
 'Táxi A: 5 + 2x; táxi B: 3x. Empatam quando 5 + 2x = 3x ⇒ x = 5 km.',
 ['Preço por metro: (100 − 80)/(25 − 15) = 2 ⇒ R$ 2,00 por metro. B ✘.',
  'Parte fixa: 80 = 2·15 + b ⇒ b = 50. A ✘.',
  'L(x) = 2x + 50 e J(x) = 4,5x. Empate: 2x + 50 = 4,5x ⇒ x = 20.',
  'Em 20 m: L = 90 e J = 90 ✔ (D). Acima de 20 m o Sr. Luiz fica mais barato, então C ✘.'],
 table([['metros','10','20','30'],['Sr. Luiz (2x + 50)','70','90','110'],['Sr. José (4,5x)','45','90','135']]),
 'D) em 20 m o valor é igual',
 'ler 80 como a parte fixa (o gráfico não começa em x = 0) ou dividir 80 por 15 para achar o preço por metro.',
 'em problemas de “qual plano é melhor”, iguale as duas retas: o empate separa as regiões em que cada uma vence.',
 fig=img('q4.png', 'Gráfico do preço do Sr. Luiz: 15 metros por 80 reais e 25 metros por 100 reais', 400)))

ARTS.append(art(5, 'b', 'Custo × faturamento', 'AFA 2010', 3,
 'Luiza possui uma pequena confecção artesanal de bolsas. No gráfico abaixo, a reta c representa o custo total mensal com a confecção de x bolsas e a reta f representa o faturamento mensal de Luiza com a confecção de x bolsas.{FIG}Com base nos dados acima, é correto afirmar que Luiza obtém lucro se, e somente se, vender',
 [('a','no mínimo 2 bolsas.'),('b','pelo menos 1 bolsa.'),('c','exatamente 3 bolsas.'),('d','no mínimo 4 bolsas.')],
 'A partir de quantas bolsas o faturamento supera o custo.',
 'leia as retas: f passa por (0, 0) e (100, 2000); c passa por (0, 10) e (100, 810). Lucro é f(x) &gt; c(x), com x inteiro.',
 'venda a R$ 5, custo 3 + 2x: lucro se 5x &gt; 3 + 2x ⇒ x &gt; 1 ⇒ a partir de 2 unidades.',
 ['f(x) = 20x (R$ 20 por bolsa).',
  'c(x) = 10 + 8x (inclinação (810 − 10)/100 = 8).',
  'Lucro: 20x &gt; 10 + 8x ⇒ 12x &gt; 10 ⇒ x &gt; 5/6 ≈ 0,83.',
  'Como x é inteiro: x ≥ 1, ou seja, <b>pelo menos 1 bolsa</b>. Com 1 bolsa: f = 20, c = 18, lucro de R$ 2 ✔.'],
 '', 'B) pelo menos 1 bolsa',
 'achar que o cruzamento “parece” estar longe no desenho (o gráfico não está em escala) e chutar 4. Faça a conta.',
 'gráfico fora de escala: confie nos números marcados, não na aparência.',
 fig=img('q5.png', 'Retas de custo c e faturamento f', 420)))

ARTS.append(art(6, 'e', 'f(5x + 2) = 5f(x) + 2', 'EsPCEx 1997', 2,
 'Se a função linear f, dada por f(x) = ax + b, satisfaz a condição f(5x + 2) = 5f(x) + 2, pode-se afirmar então que:',
 [('a','a = 2b'),('b','a = b + 2'),('c','a = 2(b + 2)'),('d','a = 2(b + 1)'),('e','a = 2b + 1')],
 'A relação entre a e b.',
 'calcule os dois lados com f(x) = ax + b e iguale os coeficientes (os de x e os termos independentes).',
 'f(x) = ax + b com f(2x) = 2f(x): 2ax + b = 2ax + 2b ⇒ b = 0.',
 ['Esquerda: a(5x + 2) + b = 5ax + 2a + b.',
  'Direita: 5(ax + b) + 2 = 5ax + 5b + 2.',
  'Os termos em x já batem. Termos independentes: 2a + b = 5b + 2 ⇒ 2a = 4b + 2 ⇒ <b>a = 2b + 1</b>.',
  'Teste: b = 1, a = 3: f(x) = 3x + 1. f(5·0 + 2) = 7 e 5f(0) + 2 = 7 ✔.'],
 '', 'E) a = 2b + 1',
 'errar a distributiva: 5f(x) + 2 é 5ax + 5b + 2, não 5ax + b + 2.',
 'identidade de polinômios: vale para todo x ⇔ coeficientes iguais termo a termo.'))

ARTS.append(art(7, 'd', 'f(1007) por recorrência', 'EFOMM 2010', 4,
 f'Seja a função f : ℤ → ℚ (sendo ℤ o conjunto dos números inteiros e ℚ o conjunto dos números racionais) com a seguinte propriedade definida por f(x − 1) + 1 = {fr("f(x − 1) − 1","f(x)")}. Sabendo-se que f(0) = 4, o valor de f(1007) é igual a',
 [('a','−1'),('b','4'),('c','−1/4'),('d','−5/3'),('e','3/5')],
 'O valor de f(1007).',
 f'isole f(x): f(x) = {fr("f(x − 1) − 1","f(x − 1) + 1")}. Cada valor sai do anterior. Calcule alguns e procure repetição.',
 'g(n) = 1/g(n − 1) com g(0) = 2: 2, 1/2, 2, 1/2, … período 2.',
 [f'f(x) = {fr("f(x − 1) − 1","f(x − 1) + 1")}.',
  'f(1) = 3/5; f(2) = (−2/5)/(8/5) = −1/4; f(3) = (−5/4)/(3/4) = −5/3; f(4) = (−8/3)/(−2/3) = 4.',
  'f(4) = f(0): a sequência repete de 4 em 4.',
  '1007 = 4·251 + 3 ⇒ f(1007) = f(3) = <b>−5/3</b>.'],
 table([['x','0','1','2','3','4','5'],['f(x)','4','3/5','−1/4','−5/3','4','3/5']]),
 'D) −5/3',
 'parar em f(1) ou errar o resto da divisão (1007 = 1004 + 3).',
 'número enorme no enunciado (1007, 2022…) quase sempre significa sequência periódica.'))

ARTS.append(art(8, 'd', 'f(x) = 1/(2x + 2)', 'EPCAR 2018', 3,
 f'Considere a função real f(x) = {fr("1","2x + 2")}, x ≠ −1. Se f(−2 + a) + {fr("1","5")} = f(−a), então f(a/2 − 1) + f(4 + a) é igual a',
 [('a','1'),('b','0,75'),('c','0,5'),('d','0,25')],
 'O valor da soma pedida.',
 'primeiro descubra a usando a igualdade dada; depois só substitua.',
 'g(x) = 1/x com g(a) + g(a) = 1 ⇒ 2/a = 1 ⇒ a = 2.',
 [f'f(−2 + a) = {fr("1","2a − 2")} e f(−a) = {fr("1","2 − 2a")} = −{fr("1","2a − 2")}.',
  f'{fr("1","2a − 2")} + {fr("1","5")} = −{fr("1","2a − 2")} ⇒ {fr("2","2a − 2")} = −{fr("1","5")} ⇒ {fr("1","a − 1")} = −{fr("1","5")} ⇒ a = −4.',
  'f(a/2 − 1) = f(−3) = 1/(−4) = −0,25.',
  'f(4 + a) = f(0) = 1/2 = 0,5.',
  'Soma: −0,25 + 0,5 = <b>0,25</b>.'],
 '', 'D) 0,25',
 'errar o sinal de f(−a) (é 1/(2 − 2a), o oposto de 1/(2a − 2)), o que leva a outro a.',
 'perceba que 2 − 2a = −(2a − 2): os dois lados ficam com o mesmo denominador.'))

ARTS.append(art(9, 'e', 'Máximo e mínimo de f(x)/g(y)', 'EsPCEx 2011', 3,
 f'Considere as funções reais f(x) = 3x, de domínio [4, 8], e g(y) = 4y, de domínio [6, 9]. Os valores máximo e mínimo que o quociente {fr("f(x)","g(y)")} pode assumir são, respectivamente,',
 [('a','2/3 e 1/2'),('b','1/3 e 1'),('c','4/3 e 3/4'),('d','3/4 e 1/3'),('e','1 e 1/3')],
 'O maior e o menor valor de 3x/(4y).',
 'x e y são independentes. Fração positiva é maior com numerador grande e denominador pequeno, e menor no contrário.',
 'a ∈ [1, 2], b ∈ [2, 4]: a/b máximo = 2/2 = 1; mínimo = 1/4.',
 ['f(x) ∈ [12, 24] e g(y) ∈ [24, 36].',
  'Máximo: 24/24 = <b>1</b> (x = 8, y = 6).',
  'Mínimo: 12/36 = <b>1/3</b> (x = 4, y = 9).'],
 '', 'E) 1 e 1/3',
 'marcar B, com os valores certos na ordem trocada (o enunciado pede máximo primeiro).',
 'máximo de A/B (positivos): maior A sobre menor B. Mínimo: menor A sobre maior B.'))

ARTS.append(art(10, 'b', 'f(xy) = −f(−y)/x', 'EFOMM 2017', 4,
 f'Seja f : ℝ* → ℝ uma função tal que f(1) = 2 e f(xy) = −{fr("f(−y)","x")}, ∀x, y ∈ ℝ*. Então, o valor de f(1/2) será',
 [('a','5'),('b','4'),('c','3'),('d','2'),('e','1')],
 'O valor de f(1/2).',
 'escolha valores que simplificam: x = 1 revela uma simetria; depois y = 1 dá a fórmula de f.',
 'h(xy) = h(y)/x com h(1) = 3: y = 1 ⇒ h(x) = 3/x. Então h(2) = 1,5.',
 ['x = 1: f(y) = −f(−y) ⇒ f é ímpar, ou seja, −f(−y) = f(y).',
  'A equação vira f(xy) = f(y)/x.',
  'y = 1: f(x) = f(1)/x = 2/x.',
  'f(1/2) = 2/(1/2) = <b>4</b>.',
  'Conferindo: f(xy) = 2/(xy) e −f(−y)/x = −(2/(−y))/x = 2/(xy) ✔.'],
 '', 'B) 4',
 'fazer y = 1 direto e usar f(−1) sem saber quanto vale. Use x = 1 antes para descobrir que f(−1) = −2.',
 'em equação funcional, teste x = 1, y = 1, x = −1… e anote cada fato que aparece.'))

RESUMO = [
 ('1','C','Entre as raízes d e e o gráfico fica abaixo do eixo.'),
 ('2','E','x ≤ 2 pela raiz e x ≠ 2 pelo denominador.'),
 ('3','C','Inclinação −95/50 = −19/10; E(0) = 200.'),
 ('4','D','Luiz: 2x + 50; José: 4,5x; empatam em 20 m.'),
 ('5','B','20x &gt; 10 + 8x ⇒ x &gt; 5/6 ⇒ pelo menos 1 bolsa.'),
 ('6','E','2a + b = 5b + 2 ⇒ a = 2b + 1.'),
 ('7','D','Período 4: f(1007) = f(3) = −5/3.'),
 ('8','D','a = −4; f(−3) + f(0) = −1/4 + 1/2.'),
 ('9','E','24/24 = 1 e 12/36 = 1/3.'),
 ('10','B','x = 1 ⇒ f ímpar; y = 1 ⇒ f(x) = 2/x.'),
]
