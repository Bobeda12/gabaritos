from gab import *

PASTA = 'inequacoes-aprofundamento'
KEY = 'ineq-aprof-respostas'
TITULO = 'Inequações'
CURTO = 'Inequações'
PAGE_TITLE = 'Inequações – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Inequações (aprofundamento): 1º grau com parâmetro, inequações-quociente, produto e quociente com quadro de sinais e leitura de gráficos.'
BANCAS = 'CN · IME · EFOMM · EsPCEx · AFA'
RODAPE = 'Questões de concursos (Colégio Naval, IME, EFOMM, EsPCEx, AFA); as sem banca são questões de treino.'

POS, NEG = '<b style="color:var(--ok);font-size:20px">+</b>', '<b style="color:var(--bad);font-size:20px">−</b>'

LADDER = [
 (1, 'Descobrir o a', '1º grau: quando a desigualdade inverte', 1),
 (2, 'Frações com x² − 1', 'Colégio Naval 2016 · nunca multiplique por x', 3),
 (3, 'Sistema com quociente', 'IME 2016 · passar tudo para um lado', 3),
 (4, 'Quadrado sobre trinômio', 'Colégio Naval 2015 · o zero do numerador conta', 3),
 (5, 'Produto de retas', 'EFOMM 2009 · expoente par não muda sinal', 3),
 (6, 'f / g pelo gráfico', 'EsPCEx 2017 · sinais opostos', 3),
 (7, 'Cúbica sobre reta', 'Colégio Naval 2025 · fatorar pela raiz do denominador', 3),
 (8, 'Conjunto universo', 'AFA 2018 · resolver e depois filtrar', 4),
]

KIT = [
 tool('1º grau', 'ax &gt; b', 'Dividir por número negativo <b>inverte</b> a desigualdade. Questão 1.',
      '−2x &gt; 6 ⇒ x &lt; −3 (inverteu porque dividiu por −2).'),
 tool('Passe tudo para um lado', f'{fr("P(x)","Q(x)")} ≥ k ⇒ {fr("P(x) − kQ(x)","Q(x)")} ≥ 0',
      'Nunca multiplique os dois lados por algo com x: você não sabe o sinal. Questões 2, 3 e 7.',
      f'{fr("1","x")} &gt; 1 ⇒ {fr("1 − x","x")} &gt; 0 ⇒ 0 &lt; x &lt; 1 (e não x &lt; 1).'),
 tool('Quadro de sinais', 'estude o sinal de cada fator',
      'Marque as raízes na reta, veja o sinal de cada fator em cada pedaço e multiplique os sinais. Questões 3, 4, 5 e 6.',
      '(x − 1)(x − 3) &lt; 0: entre 1 e 3 um fator é + e o outro −, produto − ⇒ 1 &lt; x &lt; 3.'),
 tool('Denominador', 'nunca pode ser zero',
      'Raiz do denominador entra no quadro, mas sempre com intervalo <b>aberto</b>. Questões 2 a 7.',
      f'{fr("x","x − 2")} ≥ 0: x ≤ 0 ou x &gt; 2 (o 2 fica de fora).'),
 tool('Potências', 'expoente par: ≥ 0; ímpar: mesmo sinal da base',
      'Fator com expoente par não muda o sinal do produto (só zera na raiz). Questões 4 e 5.',
      '(x − 2)² (x + 1) ≥ 0 ⇔ x ≥ −1 (o x = 2 já está incluso).'),
]

def quadro(cabec, linhas):
    return table([['', *cabec]] + linhas)

ARTS = []
ARTS.append(art(1, 'a', 'Descobrir o a', '', 1,
 'Sabe-se que o conjunto solução, em ℝ, da inequação ax + 3 &gt; 2x − 1 é S = ]−∞, 4[. O valor de a é:',
 [('a','1'),('b','−1'),('c','−2'),('d','2'),('e','3')],
 'O a que faz a solução ser x &lt; 4.',
 'isolando x: (a − 2)x &gt; −4. Para a resposta virar “x <b>menor</b> que algo”, a desigualdade precisa inverter, então a − 2 tem que ser negativo.',
 '−x &gt; −4 ⇒ x &lt; 4 (dividiu por −1 e inverteu). É exatamente a solução pedida: então a − 2 = −1.',
 ['ax + 3 &gt; 2x − 1 ⇒ (a − 2)x &gt; −4.',
  'Como S = ]−∞, 4[ (x menor que 4), a divisão por a − 2 inverteu: a − 2 &lt; 0.',
  f'x &lt; {fr("−4","a − 2")} = 4 ⇒ a − 2 = −1 ⇒ a = <b>1</b>.',
  'Conferindo: x + 3 &gt; 2x − 1 ⇒ 4 &gt; x ✔.'],
 '', 'A) 1',
 'esquecer de inverter: fazendo −4/(a − 2) = 4 sem pensar no sinal, a conta até dá a = 1, mas quem tenta a − 2 = 1 (achando que x &gt; …) chega em a = 3, que daria x &gt; −4.',
 'solução do tipo “x menor que” vindo de “&gt;” ⇒ o coeficiente de x é negativo.'))

ARTS.append(art(2, 'c', 'Frações com x² − 1', 'Colégio Naval 2016', 3,
 f'Seja “A” o conjunto solução da inequação {fr("1","x − 1")} − {fr("1","x + 1")} ≥ {fr("1","x² − 1")} no universo dos números reais, ℝ. O conjunto ℝ − A é',
 [('a','{−1, +1}.'),('b',']−1, +1].'),('c','[−1, +1].'),('d',']−∞, +1].'),('e',']−1, ∞[.')],
 'Os reais que <b>não</b> estão na solução (o complementar).',
 f'faça a subtração do lado esquerdo: {fr("1","x − 1")} − {fr("1","x + 1")} = {fr("2","x² − 1")}. Aí fica {fr("2","x² − 1")} ≥ {fr("1","x² − 1")}, ou seja, {fr("1","x² − 1")} ≥ 0.',
 f'{fr("1","y")} ≥ 0 só quando y &gt; 0 (nunca é zero, e y = 0 é proibido). Então basta x² − 1 &gt; 0.',
 [f'{fr("(x + 1) − (x − 1)","x² − 1")} = {fr("2","x² − 1")}.',
  f'{fr("2","x² − 1")} − {fr("1","x² − 1")} ≥ 0 ⇒ {fr("1","x² − 1")} ≥ 0.',
  'Fração com numerador 1 é ≥ 0 ⇔ denominador &gt; 0: x² − 1 &gt; 0 ⇒ x &lt; −1 ou x &gt; 1.',
  'A = ]−∞, −1[ ∪ ]1, +∞[. Complementar: ℝ − A = <b>[−1, 1]</b>.',
  'Os pontos ±1 ficam no complementar porque não estão em A (zeram o denominador).'],
 '', 'C) [−1, +1]',
 'marcar A (só {−1, 1}) ou B, esquecendo que todo o intervalo entre −1 e 1 deixa x² − 1 negativo. Ou multiplicar tudo por x² − 1 sem saber o sinal.',
 'ℝ − A é tudo que <b>não</b> resolve, incluindo os valores proibidos. Resolva A primeiro, depois complemente.'))

ARTS.append(art(3, 'd', 'Sistema com quociente', 'IME 2016', 3,
 f'O sistema de inequações abaixo admite k soluções inteiras.<br>{fr("x² − 2x − 14","x")} &gt; 3<br>x ≤ 12<br>Pode-se afirmar que:',
 [('a','0 ≤ k &lt; 2'),('b','2 ≤ k &lt; 4'),('c','4 ≤ k &lt; 6'),('d','6 ≤ k &lt; 8'),('e','k ≥ 8')],
 'Quantos inteiros satisfazem as duas condições.',
 'passe o 3 para a esquerda e junte numa fração só. Depois faça o quadro de sinais com as raízes do numerador e do denominador.',
 f'{fr("x − 2","x")} &gt; 0: raízes 0 e 2. Antes de 0: (−)/(−) = +; entre 0 e 2: (−)/(+) = −; depois de 2: + ⇒ x &lt; 0 ou x &gt; 2.',
 [f'{fr("x² − 2x − 14 − 3x","x")} &gt; 0 ⇒ {fr("x² − 5x − 14","x")} &gt; 0 ⇒ {fr("(x − 7)(x + 2)","x")} &gt; 0.',
  'Raízes: −2, 0 e 7. Pelo quadro de sinais: positivo em −2 &lt; x &lt; 0 ou x &gt; 7.',
  'Com x ≤ 12: inteiros −1 e 8, 9, 10, 11, 12.',
  'k = 6 ⇒ <b>6 ≤ k &lt; 8</b>.'],
 quadro(['x &lt; −2','−2 &lt; x &lt; 0','0 &lt; x &lt; 7','x &gt; 7'],
        [['x + 2',NEG,POS,POS,POS],['x',NEG,NEG,POS,POS],['x − 7',NEG,NEG,NEG,POS],['fração',NEG,POS,NEG,POS]]),
 'D) 6 ≤ k &lt; 8',
 'multiplicar os dois lados por x achando que x é positivo: perde o intervalo −2 &lt; x &lt; 0 (e o −1). Aí contaria só 5 inteiros e marcaria C.',
 'inequação com x no denominador: passe tudo para um lado e faça o quadro de sinais. Multiplicar por x só se você souber o sinal dele.'))

ARTS.append(art(4, 'b', 'Quadrado sobre trinômio', 'Colégio Naval 2015', 3,
 f'Seja S a soma dos valores inteiros que satisfazem a inequação {fr("(5x − 40)²","x² − 10x + 21")} ≤ 0. Sendo assim, pode-se afirmar que',
 [('a','S é um número divisível por 7.'),('b','S é um número primo.'),('c','S² é divisível por 5.'),('d','√S é um número racional.'),('e','3S + 1 é um número ímpar.')],
 'A soma dos inteiros que resolvem e a propriedade de S.',
 'o numerador é um quadrado: nunca é negativo, e só zera em x = 8. Então a fração é ≤ 0 quando o denominador é negativo <b>ou</b> quando o numerador é zero.',
 f'{fr("(x − 1)²","x − 3")} ≤ 0: vale para x &lt; 3 (denominador negativo) e também para x = 1 (numerador zero), que já está nesse intervalo.',
 ['Numerador (5x − 40)² ≥ 0, zero só em x = 8.',
  'Denominador x² − 10x + 21 = (x − 3)(x − 7) &lt; 0 ⇔ 3 &lt; x &lt; 7 (e ≠ 0 sempre).',
  'Soluções: 3 &lt; x &lt; 7 ou x = 8. Inteiros: 4, 5, 6 e 8.',
  'S = 4 + 5 + 6 + 8 = 23, que é <b>primo</b>.',
  'Conferindo as outras: 23 não é múltiplo de 7; 23² = 529 não é múltiplo de 5; √23 é irracional; 3·23 + 1 = 70 é par.'],
 '', 'B) S é primo',
 'esquecer o x = 8 (numerador zero também satisfaz “≤ 0”): S daria 15 e nenhuma alternativa bateria direito. Ou incluir 3 e 7, que zeram o denominador.',
 'em “≤ 0” ou “≥ 0”, as raízes do <b>numerador</b> entram na resposta; as do denominador nunca.'))

ARTS.append(art(5, 'c', 'Produto de retas', 'EFOMM 2009', 3,
 f'Os gráficos das três funções polinomiais do 1º grau a, b e c, definidas, respectivamente, por a(x), b(x) e c(x), estão representados abaixo.{{FIG}}Nessas condições, o conjunto solução da inequação {fr("(a(x))⁵ · (b(x))⁶","(c(x))³")} ≥ 0 é',
 [('a','(−4; −1) ∪ [3; +∞)'),('b','[−4; −1] ∪ [3; +∞)'),('c','(−∞; −4) ∪ [−1; +∞)'),('d','[4; +∞)'),('e','ℝ − {4}')],
 'Onde a fração é positiva ou zero.',
 'expoente par (b⁶) nunca deixa o produto negativo, só zera. Expoente ímpar mantém o sinal da base. Então o sinal da fração é o sinal de a(x)·c(x), e os zeros vêm de a ou b.',
 '(x − 2)³ tem o mesmo sinal de (x − 2); (x − 2)⁶ é sempre ≥ 0. Por isso só os fatores de expoente ímpar decidem o sinal.',
 ['Pelo gráfico: a(x) = x + 1 (raiz −1), b(x) = 3 − x (raiz 3), c(x) = x + 4 (raiz −4).',
  'Sinal da fração = sinal de a(x)·c(x) = sinal de (x + 1)(x + 4), com c(x) ≠ 0 (x ≠ −4).',
  '(x + 1)(x + 4) &gt; 0 ⇔ x &lt; −4 ou x &gt; −1.',
  'Zeros permitidos (“≥”): a(x) = 0 em x = −1 e b(x) = 0 em x = 3 (que já está em x &gt; −1).',
  'S = <b>(−∞; −4) ∪ [−1; +∞)</b>.'],
 quadro(['x &lt; −4','−4 &lt; x &lt; −1','−1 &lt; x &lt; 3','x &gt; 3'],
        [['a⁵ (x + 1)',NEG,NEG,POS,POS],['b⁶',POS,POS,POS,POS],['c³ (x + 4)',NEG,POS,POS,POS],['fração',POS,NEG,POS,POS]]),
 'C) (−∞; −4) ∪ [−1; +∞)',
 'tratar b⁶ como se mudasse o sinal depois de x = 3 (aí aparece o “[3; +∞)” das alternativas A e B). Ou incluir −4, que zera o denominador.',
 'num produto/quociente de potências, troque cada expoente ímpar por 1 e jogue fora os pares (anotando só os zeros deles).',
 fig=img('q5.png', 'Gráficos das retas a, b e c', 380)))

ARTS.append(art(6, 'b', 'f / g pelo gráfico', 'EsPCEx 2017', 3,
 f'Na figura estão representados os gráficos das funções reais f (quadrática) e g (modular) definidas em ℝ. Todas as raízes das funções f e g também estão representadas na figura. Sendo h(x) = {fr("f(x)","g(x)")}, assinale a alternativa que apresenta os intervalos onde h assume valores negativos.{{FIG}}',
 [('a',']−3, −1] ∪ ]6, 8]'),('b',']−∞, −3[ ∪ ]−1, 6[ ∪ ]8, +∞['),('c',']−∞, 2[ ∪ [4, +∞['),('d',']−∞, −3[ ∪ [−1, 2[ ∪ [7, +∞['),('e',']−3, −1] ∪ [2, 4[ ∪ ]6, 8]')],
 'Onde f/g é negativa.',
 'quociente negativo ⇔ f e g com sinais <b>opostos</b>. Leia no gráfico onde cada uma está acima ou abaixo do eixo x. Pontos onde f = 0 dão h = 0 (não negativo), e onde g = 0, h nem existe.',
 'f = x − 1 e g = x − 3: entre 1 e 3, f &gt; 0 e g &lt; 0 ⇒ f/g &lt; 0. Fora disso têm o mesmo sinal.',
 ['f (parábola para cima, raízes −1 e 8): negativa entre −1 e 8, positiva fora.',
  'g (módulo virado para baixo, raízes −3 e 6): positiva entre −3 e 6, negativa fora.',
  'Sinais opostos: x &lt; −3 (f +, g −), −1 &lt; x &lt; 6 (f −, g +) e x &gt; 8 (f +, g −).',
  'Extremos todos abertos: em −1 e 8, h = 0; em −3 e 6, g = 0 e h não existe.',
  'Resposta: <b>]−∞, −3[ ∪ ]−1, 6[ ∪ ]8, +∞[</b>.'],
 quadro(['x &lt; −3','−3 &lt; x &lt; −1','−1 &lt; x &lt; 6','6 &lt; x &lt; 8','x &gt; 8'],
        [['f',POS,POS,NEG,NEG,POS],['g',NEG,POS,POS,NEG,NEG],['f / g',NEG,POS,NEG,POS,NEG]]),
 'B) ]−∞, −3[ ∪ ]−1, 6[ ∪ ]8, +∞[',
 'marcar A ou E pegando os intervalos onde h é <b>positiva</b>. Ou fechar os colchetes em −1 e 8: ali h = 0, que não é negativo.',
 'f/g &lt; 0 é o mesmo que f·g &lt; 0 (com g ≠ 0). Monte o quadro com as quatro raízes lidas no gráfico.',
 fig=img('q6.png', 'Gráficos de f quadrática e g modular', 460)))

ARTS.append(art(7, 'c', 'Cúbica sobre reta', 'Colégio Naval 2025', 3,
 f'O conjunto solução S da inequação {fr("x³ + x² + 5x + 14","5x + 10")} ≥ 1 é tal que S é dado pelo intervalo:',
 [('a',']−2, ∞['),('b',']−∞, −2['),('c','ℝ − {−2}'),('d','{ }'),('e',']−∞, −2]')],
 'Os x que satisfazem a desigualdade.',
 'passe o 1 para a esquerda. O numerador vira x³ + x² + 4, que zera em x = −2, a mesma raiz do denominador. Fatore e simplifique.',
 'x³ + 8 = (x + 2)(x² − 2x + 4): quando você sabe uma raiz, divide o polinômio por (x − raiz).',
 [f'{fr("x³ + x² + 5x + 14 − 5x − 10","5(x + 2)")} ≥ 0 ⇒ {fr("x³ + x² + 4","5(x + 2)")} ≥ 0.',
  'x = −2 zera o numerador: −8 + 4 + 4 = 0. Então x³ + x² + 4 = (x + 2)(x² − x + 2).',
  f'Para x ≠ −2: {fr("(x + 2)(x² − x + 2)","5(x + 2)")} = {fr("x² − x + 2","5")}.',
  'x² − x + 2 tem Δ = 1 − 8 &lt; 0 e a &gt; 0 ⇒ sempre positivo.',
  'Vale para todo x, menos x = −2 (denominador zero): S = <b>ℝ − {−2}</b>.'],
 '', 'C) ℝ − {−2}',
 'cortar (x + 2) e esquecer que x = −2 continua proibido. Ou multiplicar por 5x + 10 sem saber o sinal e achar só um lado (A ou B).',
 'numerador e denominador com a mesma raiz? Fatore e simplifique, mas guarde a raiz do denominador como valor proibido.'))

ARTS.append(art(8, 'b', 'Conjunto universo', 'AFA 2018', 4,
 f'Sobre a inequação {fr("3x² + 2x","x")} ≥ x³, considerando o conjunto universo U ⊂ ℝ, é INCORRETO afirmar que possui conjunto solução',
 [('a','unitário se U = {x ∈ ℝ | x &gt; 0 e x = 2k, k ∈ ℤ*₊}'),('b','vazio se U = [2, +∞['),('c','com infinitas soluções se U = {x ∈ ℝ | x = 2k + 1, k ∈ ℤ₋}'),('d','com infinitas soluções se U = {x ∈ ℝ* | x ≤ 2}')],
 'Resolver em ℝ e depois ver o que sobra em cada universo.',
 'resolva uma vez só em ℝ e depois “filtre” por cada U. Simplificando a fração (x ≠ 0): 3x + 2 ≥ x³.',
 'se a solução em ℝ é x ≤ 2, em U = {1, 2, 3} sobram {1, 2}; em U = {5, 6} não sobra nada.',
 ['x ≠ 0: (3x² + 2x)/x = 3x + 2 ⇒ 3x + 2 ≥ x³ ⇒ x³ − 3x − 2 ≤ 0.',
  'x = −1 é raiz: x³ − 3x − 2 = (x + 1)²(x − 2).',
  '(x + 1)² ≥ 0 ⇒ o sinal é o de (x − 2): ≤ 0 ⇔ x ≤ 2. Solução em ℝ: x ≤ 2, x ≠ 0.',
  'a) U = {2, 4, 6, …} ⇒ só o 2 ⇒ unitário ✔ (correta).',
  'b) U = [2, +∞[ ⇒ sobra o 2 ⇒ <b>não</b> é vazio ⇒ INCORRETA.',
  'c) U = {1, −1, −3, −5, …} (k ≤ 0) ⇒ todos ≤ 2 ⇒ infinitas ✔.',
  'd) U = {x ≠ 0, x ≤ 2} ⇒ todo U é solução ⇒ infinitas ✔.'],
 '', 'B) é a incorreta',
 'esquecer que o 2 resolve (x³ − 3x − 2 = 0 em x = 2, e a inequação é “≥”). Ou esquecer o x ≠ 0 e se confundir na d.',
 'questão de “conjunto universo”: resolva em ℝ uma vez só e depois intersecte com cada U.'))

RESUMO = [
 ('1','A','Solução “x &lt; …” vindo de “&gt;”: o coeficiente de x é negativo.'),
 ('2','C','Junte as frações: 1/(x² − 1) ≥ 0 ⇔ x² − 1 &gt; 0. ℝ − A inclui ±1.'),
 ('3','D','Passe tudo para um lado e faça o quadro de sinais.'),
 ('4','B','Raiz do numerador entra em “≤ 0” (x = 8); as do denominador nunca.'),
 ('5','C','Expoente par só zera; o sinal vem de a·c.'),
 ('6','B','f/g &lt; 0 ⇔ sinais opostos; extremos abertos.'),
 ('7','C','Fatore pela raiz comum, simplifique e guarde x ≠ −2.'),
 ('8','B','Resolva em ℝ (x ≤ 2, x ≠ 0) e filtre por cada universo.'),
]
