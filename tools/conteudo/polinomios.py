from gab import *
from figuras import HELP

PASTA = 'polinomios-aprofundamento'
KEY = 'pol-aprof-respostas'
TITULO = 'Polinômios'
CURTO = 'Polinômios'
PAGE_TITLE = 'Polinômios – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Polinômios (aprofundamento): soma dos coeficientes, relações de Girard, raiz dupla, raízes em PA, raízes simétricas e teorema do resto, com exemplos e passo a passo.'
BANCAS = 'ESA · EsPCEx · AFA · EFOMM · EN · IME'
RODAPE = 'Questões de concursos (ESA, EsPCEx, EsFCEx, AFA, EFOMM, Escola Naval, IME), algumas adaptadas.'

def g(id_, h, label): return svgbox(id_, 400, h, label, scroll=False)

LADDER = [
 (1, 'Soma dos coeficientes', 'ESA 2024 · trocar x por 1', 2),
 (2, 'Valor numérico sem sofrer', 'EsPCEx 2017 · enxergar (x + 1)⁴', 3),
 (3, 'Soma dos quadrados das raízes', 'EFOMM 2020 · Girard', 2),
 (4, 'Raízes em PA', 'EsPCEx 2019 · Girard acha a do meio', 3),
 (5, 'Raiz dupla', 'EsFCEx 2020 · fatorar', 2),
 (6, 'Raízes simétricas', 'AFA 2020 (adaptada) · Girard', 3),
 (7, 'Resto sem dividir', 'EsPCEx 2015 · usar as raízes do divisor', 4),
 (8, 'P(x) − P(x − 1) = x²', 'IME 2026 · soma que cancela', 4),
 (9, 'Raízes multiplicadas por 5', 'Escola Naval 2021 (adaptada) · Girard', 4),
]

KIT = [
 tool('Soma dos coeficientes', 'soma = P(1)',
      'Coeficientes são os números que acompanham as letras (e o número solto). Trocar x por 1 faz toda potência valer 1, e sobra só a soma deles. Questões 1 e 9.',
      'P(x) = 2x² + 3x − 4: P(1) = 2 + 3 − 4 = 1, que é a soma dos coeficientes.'),
 tool('Raiz', 'P(r) = 0  ⇔  (x − r) é fator de P(x)',
      'Raiz é o número que zera o polinômio. No gráfico, é onde a curva toca o eixo x. Cada raiz r dá um fator (x − r).',
      'x² − 5x + 6 tem raízes 2 e 3, então é (x − 2)(x − 3).'),
 tool('Raiz dupla', 'fator (x − r)²',
      'A raiz aparece duas vezes. No gráfico, a curva encosta no eixo x naquele ponto e volta, sem atravessar. Questão 5.',
      'x² − 6x + 9 = (x − 3)²: o 3 é raiz dupla.'),
 tool('Girard no 2º grau', 'ax² + bx + c:  soma = −b/a  ·  produto = c/a',
      'São a soma e o produto das raízes, sem precisar achá-las.',
      'x² − 5x + 6: soma 5 e produto 6 (raízes 2 e 3).'),
 tool('Girard no 3º grau', 'ax³ + bx² + cx + d:  soma = −b/a  ·  dois a dois = c/a  ·  produto = −d/a',
      '“Dois a dois” é x₁x₂ + x₁x₃ + x₂x₃. Os sinais <b>alternam</b>: menos, mais, menos. Questões 3, 4, 6 e 9.',
      '(x − 1)(x − 2)(x − 3) = x³ − 6x² + 11x − 6: soma 6, dois a dois 2 + 3 + 6 = 11, produto 6.'),
 tool('Divisão de polinômios', 'P(x) = B(x)·Q(x) + R(x)',
      'Igual à divisão de números: dividendo = divisor × quociente + resto. O grau do resto é sempre <b>menor</b> que o do divisor. Questão 7.',
      'dividir por algo do 2º grau deixa resto do tipo ax + b.'),
 tool('Teorema do resto', 'o resto de P(x) por (x − r) é P(r)',
      'Colocando x = r, o divisor zera, some com o quociente e só sobra o resto. Questão 7.',
      'resto de x² + 1 por x − 3: 3² + 1 = 10.'),
]

ARTS = []

ARTS.append(art(1, 'b', 'Soma dos coeficientes', 'ESA 2024', 2,
 'Observe o polinômio abaixo:<br><b>p(x) = (x³ + 2x² + 3x − 3)<sup>n²</sup> · (x² + x + 1)<sup>n</sup></b><br>Qual o valor do número natural n para que a soma dos coeficientes do polinômio acima seja 729?',
 [('a','1'),('b','2'),('c','4'),('d','5'),('e','7')],
 'O n que faz a soma dos coeficientes dar 729.',
 'ninguém vai abrir essas potências. A soma dos coeficientes é <b>p(1)</b>: trocando x por 1, cada x vira 1 e sobram só os coeficientes.',
 '(x + 2)² = x² + 4x + 4 tem soma 1 + 4 + 4 = 9. Direto, sem abrir: (1 + 2)² = 9.',
 ['<b>Trocar x por 1 no primeiro parêntese:</b> 1 + 2 + 3 − 3 = 3.',
  '<b>No segundo parêntese:</b> 1 + 1 + 1 = 3.',
  '<b>Juntar:</b> p(1) = 3<sup>n²</sup> · 3<sup>n</sup> = 3<sup>n² + n</sup> (mesma base multiplicando: soma os expoentes).',
  '<b>Escrever 729 como potência de 3:</b> 3, 9, 27, 81, 243, 729 ⇒ 729 = 3⁶.',
  '<b>Igualar os expoentes:</b> n² + n = 6 ⇒ n² + n − 6 = 0. Dois números que somam −1 e multiplicam −6: 2 e −3.',
  'n é natural, então n = −3 não serve ⇒ <b>n = 2</b>.',
  'Conferindo: 3⁴ · 3² = 81 · 9 = 729 ✔.'],
 table([['n','n² + n','soma dos coeficientes'],['1','2','3² = 9'],['<b>2</b>','<b>6</b>','<b>3⁶ = 729</b>'],['4','20','3²⁰']]),
 'B) 2',
 'multiplicar os expoentes (n² · n = n³) em vez de somar. Multiplicar expoentes é para potência de potência.',
 '“soma dos coeficientes” é código para “calcule P(1)”.'))

ARTS.append(art(2, 'd', 'Valor numérico sem sofrer', 'EsPCEx 2017', 3,
 'Determine o valor numérico do polinômio p(x) = x⁴ + 4x³ + 6x² + 4x + 2017 para x = 89.',
 [('a','53 213 009.'),('b','57 138 236.'),('c','61 342 008.'),('d','65 612 016.'),('e','67 302 100.')],
 'O valor de p(89).',
 'repare nos coeficientes <b>1, 4, 6, 4</b>. São os de (x + 1)⁴, faltando o 1 do fim. Como 89 + 1 = 90, a conta fica redonda.',
 'x² + 2x + 10 para x = 99: é (x + 1)² + 9 = 100² + 9 = 10 009.',
 ['<b>Abrir (x + 1)⁴:</b> elevando (x² + 2x + 1) ao quadrado, dá x⁴ + 4x³ + 6x² + 4x + 1.',
  '<b>Comparar com p(x):</b> é igual, só que no fim há 2017 no lugar de 1. Como 2017 = 1 + 2016: <b>p(x) = (x + 1)⁴ + 2016</b>.',
  '<b>Trocar x por 89:</b> p(89) = 90⁴ + 2016.',
  '<b>Calcular 90⁴:</b> 9⁴ = 81 · 81 = 6561 e 10⁴ = 10 000 ⇒ 90⁴ = 65 610 000.',
  'p(89) = 65 610 000 + 2016 = <b>65 612 016</b>.'],
 '<p>De onde vêm os números 1, 4, 6, 4, 1: do triângulo de Pascal. Cada número é a soma dos dois que estão acima dele.</p>'
 + table([['potência','coeficientes'],['(x + 1)¹','1 · 1'],['(x + 1)²','1 · 2 · 1'],['(x + 1)³','1 · 3 · 3 · 1'],['<b>(x + 1)⁴</b>','<b>1 · 4 · 6 · 4 · 1</b>']]),
 'D) 65 612 016.',
 'somar 2017 em vez de 2016. O (x + 1)⁴ já gasta 1 unidade do 2017.',
 'número “feio” do lado de um redondo (89, 99, 101) é aviso: procure um produto notável com x + 1 ou x − 1.'))

ARTS.append(art(3, 'b', 'Soma dos quadrados das raízes', 'EFOMM 2020', 2,
 'Sejam x₁, x₂ e x₃ as raízes do polinômio p(x) = x³ − x² − 14x + 24. O valor de x₁² + x₂² + x₃² é',
 [('a','14'),('b','29'),('c','38'),('d','336'),('e','576')],
 'A soma dos quadrados das três raízes.',
 'Girard dá a <b>soma</b> e a <b>soma dos produtos dois a dois</b>. Quando elevamos a soma ao quadrado, aparecem os quadrados e o dobro desses produtos. Então dá para isolar os quadrados.',
 'raízes 2 e 3 (soma 5, produto 6): 2² + 3² = 5² − 2·6 = 25 − 12 = 13. De fato, 4 + 9 = 13.',
 ['<b>Ler os coeficientes:</b> a = 1, b = −1, c = −14, d = 24.',
  '<b>Soma:</b> x₁ + x₂ + x₃ = −b/a = 1.',
  '<b>Dois a dois:</b> x₁x₂ + x₁x₃ + x₂x₃ = c/a = −14.',
  '<b>Quadrado da soma:</b> (x₁ + x₂ + x₃)² = (x₁² + x₂² + x₃²) + 2·(x₁x₂ + x₁x₃ + x₂x₃).',
  '<b>Trocar os valores:</b> 1² = S + 2·(−14) ⇒ 1 = S − 28 ⇒ <b>S = 29</b>.',
  'Conferindo pelas raízes, que são 2, 3 e −4 (cada uma zera p): 4 + 9 + 16 = 29 ✔.'],
 g('h3', 330, 'Gráfico de p cortando o eixo x em menos 4, 2 e 3'),
 'B) 29',
 'fazer 1² = 1 e parar, ou errar o sinal: 1 − 28 = −27. Soma de quadrados de números reais nunca é negativa, então −27 já denuncia o erro.',
 'guarde: soma dos quadrados = (soma)² − 2·(dois a dois).'))

ARTS.append(art(4, 'b', 'Raízes em PA', 'EsPCEx 2019', 3,
 f'Sabe-se que as raízes da equação x³ − 3x² − 6x + k = 0 estão em progressão aritmética. Então podemos afirmar que o valor de {fr("k","2")} é igual a',
 [('a','5/2.'),('b','4.'),('c','7/2.'),('d','3.'),('e','9/2.')],
 'O valor de k dividido por 2.',
 'chame as raízes de <b>m − r, m, m + r</b> (três números em PA, com m no meio). Na soma, o r some e descobrimos m. Sabendo uma raiz, é só colocá-la na equação.',
 'três números em PA que somam 15: (m − r) + m + (m + r) = 3m = 15 ⇒ o do meio é 5, seja qual for a razão.',
 ['<b>Soma por Girard:</b> −b/a = −(−3)/1 = 3.',
  '<b>Soma pela PA:</b> (m − r) + m + (m + r) = 3m. Então 3m = 3 ⇒ <b>m = 1</b>.',
  '<b>1 é raiz, então zera a equação:</b> 1³ − 3·1² − 6·1 + k = 0 ⇒ 1 − 3 − 6 + k = 0 ⇒ <b>k = 8</b>.',
  'k/2 = 8/2 = <b>4</b>.',
  'Conferindo: x³ − 3x² − 6x + 8 = 0 tem raízes −2, 1 e 4, que formam uma PA de razão 3 ✔.'],
 g('h4', 330, 'Gráfico cortando o eixo x em menos 2, 1 e 4, igualmente espaçados'),
 'B) 4.',
 'achar k = 8 e procurar 8 nas alternativas. A pergunta é k/2.',
 'três raízes em PA: a do meio é a soma dividida por 3. Já dá uma raiz de graça.'))

ARTS.append(art(5, 'a', 'Raiz dupla', 'EsFCEx 2020', 2,
 'O polinômio P(x) = x⁴ − 7x³ + 13x² + 3x − 18 pode ser fatorado como dois polinômios de segundo grau, R(x) e S(x). Sabe-se que R(x) possui 3 como raiz dupla e que S(x) possui duas raízes distintas. Desse modo, as raízes de S(x) são:',
 [('a','−1 e 2.'),('b','−1 e 3.'),('c','1 e 2.'),('d','1 e −2.'),('e','1 e −3.')],
 'As duas raízes que não são o 3 repetido.',
 '3 é raiz dupla, então R(x) = (x − 3)² = x² − 6x + 9. Falta descobrir S(x) com R·S = P. As <b>pontas</b> do polinômio entregam quase tudo.',
 'x² + 5x + 6 = (x + 2)·S(x). O começo x² pede S começando com x, e o fim 6 = 2·3 pede S terminando em 3. S = x + 3.',
 ['<b>R(x):</b> (x − 3)² = x² − 6x + 9.',
  '<b>Começo de S:</b> x² · (?) = x⁴ ⇒ S começa com x².',
  '<b>Fim de S:</b> 9 · (?) = −18 ⇒ S termina com −2. Então S(x) = x² + bx − 2.',
  '<b>Achar b pelo termo x³:</b> na multiplicação (x² − 6x + 9)(x² + bx − 2), o x³ vem de x²·bx e de −6x·x² ⇒ b − 6. Em P é −7 ⇒ b − 6 = −7 ⇒ b = −1.',
  '<b>S(x) = x² − x − 2.</b> Dois números que somam 1 e multiplicam −2: <b>2 e −1</b>.',
  'Conferindo em P: P(2) = 16 − 56 + 52 + 6 − 18 = 0 ✔ e P(−1) = 1 + 7 + 13 − 3 − 18 = 0 ✔.'],
 g('h5', 330, 'Gráfico atravessando o eixo x em menos 1 e 2 e só encostando em 3'),
 'A) −1 e 2.',
 'trocar os sinais: x² − x − 2 = (x − 2)(x + 1), e o fator (x + 1) dá raiz <b>−1</b>, não 1.',
 'por Girard sai em uma linha: a soma das 4 raízes é 7 e o produto é −18. Tirando 3 e 3, sobram soma 1 e produto −2 ⇒ 2 e −1.'))

ARTS.append(art(6, 'b', 'Raízes simétricas', 'AFA 2020 · adaptada', 3,
 'O polinômio P(x) = 6x³ + mx² − 18x + 9 possui três raízes reais distintas, sendo duas delas simétricas. O valor de P(1) é igual a',
 [('a','−9'),('b','−6'),('c','−3'),('d','0')],
 'O valor de P(1). Para isso, falta descobrir m.',
 'raízes simétricas são <b>a e −a</b> (como 5 e −5). Na soma, elas se cancelam e sobra só a terceira raiz. É isso que Girard aproveita.',
 'raízes 4, −4 e 7: soma = 7 (só sobrou a terceira) e o produto do par é 4·(−4) = −16 = −4².',
 ['<b>Nomear as raízes:</b> a, −a e t.',
  '<b>Dois a dois:</b> a·(−a) + a·t + (−a)·t = −a² (os outros dois se cancelam). Por Girard é c/a = −18/6 = −3. Então −a² = −3 ⇒ a² = 3.',
  '<b>Produto:</b> a·(−a)·t = −a²·t = −3t. Por Girard é −d/a = −9/6 = −3/2. Então −3t = −3/2 ⇒ <b>t = 1/2</b>.',
  '<b>Soma:</b> a − a + t = 1/2. Por Girard é −b/a = −m/6. Então −m/6 = 1/2 ⇒ <b>m = −3</b>.',
  '<b>P(1):</b> 6 − 3 − 18 + 9 = <b>−6</b>.',
  'Conferindo a raiz 1/2: 6/8 − 3/4 − 9 + 9 = 0 ✔. As raízes são √3, −√3 e 1/2: reais e distintas ✔.'],
 g('h6', 330, 'Gráfico cortando o eixo x em menos raiz de 3, meio e raiz de 3'),
 'B) −6',
 'esquecer de dividir pelo 6 da frente ao usar Girard: as fórmulas são −b/a, c/a e −d/a, sempre divididas pelo primeiro coeficiente.',
 'par simétrico ± a zera a parte ímpar e a parte par separadamente. Parte ímpar: 6x³ − 18x = 0 ⇒ x² = 3. Parte par: mx² + 9 = 0 ⇒ 3m = −9 ⇒ m = −3.'))

ARTS.append(art(7, 'a', 'Resto sem dividir', 'EsPCEx 2015', 4,
 f'Considere os polinômios p(x) = x<sup>80</sup> + 3x<sup>79</sup> − x² − x − 1 e b(x) = x² + 2x − 3. Sendo r(x) o resto da divisão de p(x) por b(x), o valor de r({fr("1","2")}) é igual a',
 [('a','0'),('b','1/2'),('c','1'),('d','2'),('e','5/2')],
 'O valor do resto r(x) quando x = 1/2.',
 'dividir grau 80 na mão, nem pensar. Escreva p(x) = b(x)·q(x) + r(x) e use os valores de x que <b>zeram b(x)</b>: o quociente some e sobra p = r.',
 'resto de x¹⁰ por x² − 1. Raízes 1 e −1: r(1) = 1 e r(−1) = 1. Com r(x) = ax + b, sai a = 0 e b = 1. O resto é 1.',
 ['<b>Forma do resto:</b> o divisor é do 2º grau, então o resto tem no máximo grau 1: r(x) = ax + b.',
  '<b>Raízes de b(x):</b> x² + 2x − 3 = 0. Soma −2 e produto −3 ⇒ <b>1 e −3</b>.',
  '<b>x = 1:</b> p(1) = 1 + 3 − 1 − 1 − 1 = 1. Como b(1) = 0, r(1) = 1 ⇒ a + b = 1.',
  '<b>x = −3, a parte grande:</b> (−3)<sup>80</sup> + 3·(−3)<sup>79</sup>. Expoente par dá positivo e ímpar dá negativo: 3<sup>80</sup> − 3·3<sup>79</sup> = 3<sup>80</sup> − 3<sup>80</sup> = <b>0</b>. Sumiu!',
  '<b>x = −3, o resto da conta:</b> −(−3)² − (−3) − 1 = −9 + 3 − 1 = −7. Então r(−3) = −7 ⇒ −3a + b = −7.',
  '<b>Resolver o sistema:</b> subtraindo as duas equações: (a + b) − (−3a + b) = 1 − (−7) ⇒ 4a = 8 ⇒ a = 2 e b = −1. Logo <b>r(x) = 2x − 1</b>.',
  'r(1/2) = 2·(1/2) − 1 = <b>0</b>.'],
 table([['x','b(x)','p(x)','então r(x) vale'],['1','0','1','1'],['−3','0','−7','−7']]),
 'A) 0',
 'errar −x² com x = −3: primeiro eleva, depois põe o menos ⇒ −(9) = −9, e não +9.',
 'expoente gigante numa divisão é sinal de que tudo se cancela: use as raízes do divisor.'))

ARTS.append(art(8, 'c', 'P(x) − P(x − 1) = x²', 'IME 2026', 4,
 'O polinômio P(x), de grau 3 e coeficientes reais, satisfaz a identidade P(x) − P(x − 1) = x² para todo x ∈ ℝ, e, além disso, P(0) = 5. O valor de P(10) é:',
 [('a','380'),('b','385'),('c','390'),('d','395'),('e','400')],
 'O valor de P(10), sabendo que P(0) = 5.',
 'leia a identidade como uma <b>escada</b>: de P(x − 1) para P(x), o valor sobe x². Saindo de P(0) = 5, subimos 1², depois 2², depois 3²… até 10². Não precisa achar o polinômio.',
 'se f(x) − f(x − 1) = 2 e f(0) = 1, então f(1) = 3, f(2) = 5, f(3) = 7. Cada degrau soma 2.',
 ['<b>Primeiros degraus:</b> x = 1 dá P(1) − P(0) = 1² ⇒ P(1) = 5 + 1 = 6. x = 2 dá P(2) − P(1) = 2² ⇒ P(2) = 6 + 4 = 10.',
  '<b>Escrever todos e somar:</b> [P(1) − P(0)] + [P(2) − P(1)] + … + [P(10) − P(9)] = 1² + 2² + … + 10².',
  '<b>O que cancela:</b> P(1) aparece com mais e com menos, P(2) também, e assim até P(9). Sobra só <b>P(10) − P(0)</b>.',
  '<b>Somar os quadrados:</b> 1 + 4 + 9 + 16 + 25 = 55 e 36 + 49 + 64 + 81 + 100 = 330 ⇒ total 385.',
  'P(10) = P(0) + 385 = 5 + 385 = <b>390</b>.'],
 svgbox('h8', 420, 150, 'Quadrados de lado 1 a 10 enfileirados, somando 385', scroll=False),
 'C) 390',
 'marcar 385 e esquecer de somar o P(0) = 5 do começo.',
 'soma dos quadrados de 1 até n: n(n + 1)(2n + 1)/6. Com n = 10: 10·11·21/6 = 385.'))

ARTS.append(art(9, 'b', 'Raízes multiplicadas por 5', 'Escola Naval 2021 · adaptada', 4,
 'Suponha que o conjunto solução da equação 5x³ − 4x² + 7x − 2 = 0 é {x₁, x₂, x₃}. O polinômio P(x) tem grau 3, coeficiente do termo de maior grau igual a 1 e raízes 5x₁, 5x₂ e 5x₃. A soma dos coeficientes de P(x) é igual a',
 [('a','−46'),('b','−18'),('c','−6'),('d','6'),('e','82')],
 'A soma dos coeficientes do polinômio cujas raízes são 5 vezes as da equação dada.',
 'não dá para achar as raízes facilmente, e nem precisa. Use Girard na equação dada, veja o que acontece com soma, dois a dois e produto quando <b>cada raiz é multiplicada por 5</b>, e monte P.',
 'raízes 1 e 2 (soma 3, produto 2). Multiplicando por 10: 10 e 20, com soma 30 (×10) e produto 200 (×100). A soma ganha um 10, o produto ganha dois.',
 ['<b>Girard na equação dada</b> (a = 5, b = −4, c = 7, d = −2): soma = 4/5, dois a dois = 7/5, produto = 2/5.',
  '<b>Soma nova:</b> 5x₁ + 5x₂ + 5x₃ = 5·(4/5) = <b>4</b>.',
  '<b>Dois a dois novo:</b> cada parcela, como 5x₁·5x₂, ganha 25 ⇒ 25·(7/5) = <b>35</b>.',
  '<b>Produto novo:</b> 5x₁·5x₂·5x₃ ganha 125 ⇒ 125·(2/5) = <b>50</b>.',
  '<b>Montar P(x):</b> com primeiro coeficiente 1, P(x) = x³ − (soma)x² + (dois a dois)x − (produto) = x³ − 4x² + 35x − 50.',
  '<b>Soma dos coeficientes = P(1):</b> 1 − 4 + 35 − 50 = <b>−18</b>.'],
 table([['','raízes x₁, x₂, x₃','multiplica por','raízes 5x₁, 5x₂, 5x₃'],['soma','4/5','5','4'],['dois a dois','7/5','25','35'],['produto','2/5','125','50']]),
 'B) −18',
 'multiplicar tudo por 5. A soma ganha um 5, o dois a dois ganha 5² e o produto ganha 5³.',
 'os sinais de P alternam: x³ − soma + dois a dois − produto.'))

RESUMO = [
 ('1','B','Soma dos coeficientes é P(1).'),
 ('2','D','1, 4, 6, 4 lembra (x + 1)⁴: p(x) = (x + 1)⁴ + 2016.'),
 ('3','B','Soma dos quadrados = (soma)² − 2·(dois a dois).'),
 ('4','B','Três raízes em PA: a do meio é a soma dividida por 3.'),
 ('5','A','Raiz dupla 3 dá o fator (x − 3)²; as pontas entregam o outro fator.'),
 ('6','B','Raízes a e −a se cancelam na soma e deixam a terceira sozinha.'),
 ('7','A','Nas raízes do divisor, p(x) = r(x); o resto é ax + b.'),
 ('8','C','Escada: some os degraus 1² + … + 10² ao valor inicial 5.'),
 ('9','B','Raízes ×5: soma ×5, dois a dois ×25, produto ×125.'),
]

SCRIPT = HELP + r'''
function nota(s){rot(s,s.viewBox.baseVal.width/2,s.viewBox.baseVal.height-6,'altura reduzida para caber no desenho',CI,'middle');}
fig('h3',{xmin:-5,xmax:5,ymin:-3,ymax:6},[{f:x=>(x**3-x*x-14*x+24)/8,cor:AZ}],(g,s)=>{
  pt(g,s,-4,0,'−4',VM,8,18);pt(g,s,2,0,'2',VM,-14,18);pt(g,s,3,0,'3',VM,6,18);txt(g,s,.6,4.6,'16 + 4 + 9 = 29',VM);nota(s);});
fig('h4',{xmin:-4,xmax:6,ymin:-5,ymax:5},[{f:x=>(x**3-3*x*x-6*x+8)/3,cor:AZ}],(g,s)=>{
  seg(g,s,[-2,-2],[1,-2],OU,'5 4',2);seg(g,s,[1,-2],[4,-2],OU,'5 4',2);[-2,1,4].forEach(x=>seg(g,s,[x,0],[x,-2],OU,'3 4',1.2));
  txt(g,s,-.5,-2.8,'+3',OU,'middle');txt(g,s,2,-1.5,'+3',OU,'middle');pt(g,s,-2,0,'−2',VM,-24,-8);pt(g,s,1,0,'1 (meio)',VM,8,-8);pt(g,s,4,0,'4',VM,-14,-8);nota(s);});
fig('h5',{xmin:-2,xmax:5,ymin:-5,ymax:3},[{f:x=>(x-3)*(x-3)*(x+1)*(x-2)/4,cor:AZ}],(g,s)=>{
  pt(g,s,-1,0,'−1',VM,-24,18);pt(g,s,2,0,'2',VM,-4,20);pt(g,s,3,0,'3',OU,-2,20);
  txt(g,s,.9,-3.4,'em −1 e 2 a curva atravessa',VM);txt(g,s,.45,1.3,'em 3 só encosta: raiz dupla',OU);nota(s);});
fig('h6',{xmin:-3,xmax:3,ymin:-3,ymax:5},[{f:x=>(6*x**3-3*x*x-18*x+9)/4,cor:AZ}],(g,s)=>{const r=Math.sqrt(3);
  seg(g,s,[-r,-1],[0,-1],OU,'5 4',2);seg(g,s,[0,-1],[r,-1],OU,'5 4',2);txt(g,s,-.85,-1.55,'mesma distância do zero',OU,'middle');
  pt(g,s,-r,0,'−√3',VM,-32,-8);pt(g,s,r,0,'√3',VM,9,18);pt(g,s,.5,0,'1/2',VE,7,-8);nota(s);});
(function(){const s=document.getElementById('h8');if(!s)return;let x=22;const b=112;
  for(let n=1;n<=10;n++){const l=n*6.3;el('rect',{x:x,y:b-l,width:l,height:l,fill:n%2?AZ:OU,'fill-opacity':.2,stroke:n%2?AZ:OU,'stroke-width':1.4},s);
    if(n>2)rot(s,x+l/2,b-l/2+4,String(n*n),n%2?AZ:'#7d5c12','middle');x+=l+3.2;}
  rot(s,22,30,'P(0) = 5',PR);rot(s,22,50,'cada degrau soma um quadrado',CI);rot(s,210,138,'1 + 4 + 9 + 16 + … + 100 = 385',PR,'middle');})();
'''
