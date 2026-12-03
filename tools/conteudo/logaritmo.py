from gab import *

PASTA = 'logaritmo-aprofundamento'
KEY = 'log-aprof-respostas'
TITULO = 'Logaritmo'
CURTO = 'Log'
PAGE_TITLE = 'Logaritmo – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Logaritmo (aprofundamento): domínio, equações, inequações, número de algarismos e gráfico, com passo a passo e exemplos.'
BANCAS = 'EsPCEx · treino'
RODAPE = 'Questões de concursos (EsPCEx); as sem banca são questões de treino.'

L = lambda b: f'log{sub(b)}'

LADDER = [
 (1, 'Domínio com base variável', 'base &gt; 0, base ≠ 1, logaritmando &gt; 0', 2),
 (2, '3<sup>log x</sup> + x<sup>log 3</sup> = 18', 'as duas parcelas são iguais', 3),
 (3, 'Produto das raízes', 'EsPCEx 2018 · mudança de base + 2º grau', 3),
 (4, 'Inequação com x<sup>log<sub>x</sub>…</sup>', 'EsPCEx 2010 · a<sup>log<sub>a</sub> b</sup> = b, sem esquecer as condições', 3),
 (5, 'Log dentro de log', 'EsPCEx · base &lt; 1 inverte a desigualdade', 2),
 (6, 'Soluções inteiras', 'base 1/2 + condição de existência', 3),
 (7, 'Quantos algarismos?', 'separar potências de 10', 2),
 (8, 'Colônias de bactérias', 'igualar e aplicar log', 2),
 (9, 'Leitura do gráfico', 'assíntota dá o b, um ponto dá o a', 3),
]

KIT = [
 tool('Definição', f'{L("a")} b = c ⇔ a{sup("c")} = b',
      'Condições: base a &gt; 0 e a ≠ 1; logaritmando b &gt; 0. Questões 1, 4 e 6.',
      f'{L(2)} 8 = 3 porque 2{sup(3)} = 8.'),
 tool('Propriedades', f'{L("a")}(xy) = {L("a")}x + {L("a")}y',
      f'Quociente vira subtração e potência desce multiplicando: {L("a")}x{sup("k")} = k·{L("a")}x. Questões 7 e 8.',
      'log 200 = log 2 + log 100 = 0,301 + 2 = 2,301.'),
 tool('Mudança de base', f'{L("a")} b = {fr(f"{L("c")} b", f"{L("c")} a")}',
      f'Caso útil: {L("b")} a = 1/{L("a")} b. Questão 3.',
      f'{L(8)} 2 = {fr("log 2", "log 8")} = {fr("log 2", "3 log 2")} = 1/3.'),
 tool('Potência com log no expoente', f'a{sup(f"{L("a")} b")} = b',
      f'E a “troca”: x{sup("log y")} = y{sup("log x")}. Questões 2 e 4.',
      f'5{sup(f"{L(5)} 7")} = 7; e 2{sup("log 3")} = 3{sup("log 2")} (os dois ≈ 1,39).'),
 tool('Inequação logarítmica', 'base &gt; 1 mantém; 0 &lt; base &lt; 1 inverte',
      'Depois de tirar o log, compare os logaritmandos, e sempre junte a condição de existência. Questões 5 e 6.',
      f'{L("1/2")} x &gt; {L("1/2")} 4 ⇒ x &lt; 4 (inverteu), com x &gt; 0 ⇒ 0 &lt; x &lt; 4.'),
 tool('Número de algarismos', 'N com k algarismos ⇔ k − 1 ≤ log N &lt; k',
      'Ou seja: algarismos = (parte inteira de log N) + 1. Questão 7.',
      'log 2<sup>10</sup> = 3,01 ⇒ 3 + 1 = 4 algarismos (2<sup>10</sup> = 1024).'),
]

ARTS = []
ARTS.append(art(1, 'e', 'Domínio com base variável', '', 2,
 f'O domínio mais amplo, em ℝ, da função f(x) = {L("(x−1)")}(−x{sup(2)} + 5x − 4) é:',
 [('a',']1, 4['),('b',']1, +∞[ − {2}'),('c',']2, 4['),('d',']−∞, 1[ ∪ ]4, +∞['),('e',']1, 2[ ∪ ]2, 4[')],
 'Os valores de x para os quais o logaritmo existe.',
 'logaritmo tem <b>três</b> condições: base positiva, base diferente de 1 e logaritmando positivo. Aqui a base é x − 1, então ela também restringe o x.',
 f'f(x) = {L("x")} 5: base x &gt; 0 e x ≠ 1, logaritmando 5 &gt; 0 sempre. Domínio: ]0, 1[ ∪ ]1, +∞[. O “≠ 1” abre um buraco no domínio.',
 ['Base positiva: x − 1 &gt; 0 ⇒ x &gt; 1.',
  'Base diferente de 1: x − 1 ≠ 1 ⇒ x ≠ 2.',
  f'Logaritmando positivo: −x{sup(2)} + 5x − 4 &gt; 0 ⇒ x{sup(2)} − 5x + 4 &lt; 0 ⇒ (x − 1)(x − 4) &lt; 0 ⇒ 1 &lt; x &lt; 4.',
  'Juntando tudo: 1 &lt; x &lt; 4 e x ≠ 2 ⇒ ]1, 2[ ∪ ]2, 4[.'],
 '', 'E) ]1, 2[ ∪ ]2, 4[',
 'marcar A (]1, 4[): esqueceu que a base não pode ser 1, então o x = 2 tem que sair. Marcar B é esquecer a condição do logaritmando.',
 'monte uma “lista de checagem” com as três condições e resolva cada uma separada. A resposta é a interseção.'))

ARTS.append(art(2, 'c', '3<sup>log x</sup> + x<sup>log 3</sup> = 18', '', 3,
 f'Considere log x o logaritmo de x na base 10. O número real positivo x que satisfaz a equação 3{sup("log x")} + x{sup("log 3")} = 18 é:',
 [('a','9'),('b','10'),('c','100'),('d','1000'),('e','2')],
 'O x positivo que resolve a equação.',
 f'x{sup("log 3")} e 3{sup("log x")} são <b>o mesmo número</b>. Aplique log nos dois: log(x{sup("log 3")}) = log 3 · log x = log(3{sup("log x")}). Então a equação vira 2·3{sup("log x")} = 18.',
 f'2{sup("log 5")} e 5{sup("log 2")}: log de cada um é log 2 · log 5, então são iguais (os dois valem ≈ 1,62).',
 [f'Troca: x{sup("log 3")} = 3{sup("log x")} (log dos dois lados dá log 3 · log x).',
  f'Equação: 3{sup("log x")} + 3{sup("log x")} = 18 ⇒ 2·3{sup("log x")} = 18 ⇒ 3{sup("log x")} = 9 = 3{sup(2)}.',
  'Expoentes iguais: log x = 2 ⇒ x = 10<sup>2</sup> = <b>100</b>.',
  f'Conferindo: 3{sup("log 100")} + 100{sup("log 3")} = 3{sup(2)} + (10{sup(2)}){sup("log 3")} = 9 + (10{sup("log 3")}){sup(2)} = 9 + 3{sup(2)} = 18 ✔.'],
 '', 'C) 100',
 'marcar A (9): achou 3<sup>log x</sup> = 9 e parou, sem lembrar que a incógnita é x. Outro erro é tentar “tirar log” da soma: log(a + b) não é log a + log b.',
 f'sempre que aparecer a{sup("log b")} junto com b{sup("log a")}, troque um pelo outro: são iguais.'))

ARTS.append(art(3, 'd', 'Produto das raízes', 'EsPCEx 2018', 3,
 f'A equação {L(3)} x = 1 + 12 {L("x²")} 3 tem duas raízes reais. O produto dessas raízes é',
 [('a','0'),('b',fr('1','3')),('c',fr('3','2')),('d','3'),('e','9')],
 'O produto das duas soluções da equação.',
 f'deixe tudo na base 3. Por mudança de base, {L("x²")} 3 = {fr("1", f"{L(3)} x²")} = {fr("1", f"2 {L(3)} x")}. Chamando t = {L(3)} x, a equação vira do 2º grau em t.',
 f'{L("x")} 2 = 1/{L(2)} x. Com x = 8: {L(8)} 2 = 1/3 e {L(2)} 8 = 3 ✔ (um é o inverso do outro).',
 [f'{L("x²")} 3 = {fr("1", f"{L(3)} x²")} = {fr("1", "2t")}, com t = {L(3)} x.',
  f'Equação: t = 1 + 12·{fr("1", "2t")} = 1 + {fr("6", "t")} ⇒ t{sup(2)} − t − 6 = 0.',
  't = 3 ou t = −2.',
  f'Voltando: {L(3)} x = 3 ⇒ x = 27; {L(3)} x = −2 ⇒ x = 1/9.',
  'Produto: 27 · 1/9 = <b>3</b>.'],
 '', 'D) 3',
 f'responder −6 (produto dos t) ou 1 (soma dos t) e procurar nas alternativas: esses são os valores de t = {L(3)} x, não de x. Como t₁ + t₂ = 1, o produto dos x é 3{sup("t₁")}·3{sup("t₂")} = 3{sup("t₁ + t₂")} = 3¹.',
 f'atalho: produto das raízes x = 3{sup("(soma dos t)")}. Pela soma de Girard, t₁ + t₂ = 1, então o produto é 3.'))

ARTS.append(art(4, 'a', 'Inequação com x<sup>log<sub>x</sub>(x+1)²</sup>', 'EsPCEx 2010', 3,
 f'O conjunto-solução da inequação x{sup(f"{L("x")}(x+1)²")} ≤ 4, no conjunto dos números reais, é',
 [('a','{x ∈ ℝ | 0 &lt; x &lt; 1}'),('b','{x ∈ ℝ | 0 ≤ x ≤ 1}'),('c','{x ∈ ℝ | 0 &lt; x ≤ 1}'),('d','{x ∈ ℝ | −3 ≤ x ≤ 1}'),('e','{x ∈ ℝ | −3 ≤ x &lt; 1}')],
 'Os x reais que satisfazem a desigualdade.',
 f'pela definição, a{sup(f"{L("a")} b")} = b, então o lado esquerdo é só (x + 1)². <b>Mas</b> isso só vale onde o logaritmo existe: base x &gt; 0, x ≠ 1 e (x + 1)² &gt; 0.',
 f'2{sup(f"{L(2)} 9")} = 9. Mas 1{sup(f"{L(1)} 9")} não existe (base 1 não pode), e (−2){sup("…")} com base negativa também não.',
 ['Condições: x &gt; 0 e x ≠ 1 (base); (x + 1)² &gt; 0 ⇒ x ≠ −1 (já garantido por x &gt; 0).',
  f'Simplificando: x{sup(f"{L("x")}(x+1)²")} = (x + 1)².',
  '(x + 1)² ≤ 4 ⇒ −2 ≤ x + 1 ≤ 2 ⇒ −3 ≤ x ≤ 1.',
  'Interseção com x &gt; 0 e x ≠ 1: <b>0 &lt; x &lt; 1</b>.'],
 '', 'A) {x ∈ ℝ | 0 &lt; x &lt; 1}',
 'marcar D (−3 ≤ x ≤ 1): resolveu (x + 1)² ≤ 4 e esqueceu as condições da base. Marcar C é esquecer que a base não pode ser 1.',
 'simplificou usando propriedade de log? Volte e aplique as condições de existência da expressão <b>original</b>.'))

ARTS.append(art(5, 'a', 'Log dentro de log', 'EsPCEx', 2,
 f'O conjunto solução da inequação {L("1/2")}({L(3)} x) &gt; 0 é:',
 [('a','{x ∈ ℝ / 1 &lt; x &lt; 3}'),('b','{x ∈ ℝ / x &lt; 1 ou x &gt; 3}'),('c','{x ∈ ℝ / x &lt; 2 ou x &gt; 3}'),('d','{x ∈ ℝ / x &lt; 1}'),('e','{x ∈ ℝ / x &gt; 3}')],
 'Os x que deixam a expressão positiva.',
 f'resolva de fora para dentro. 0 = {L("1/2")} 1, e como a base 1/2 é menor que 1, a desigualdade <b>inverte</b>. Lembre também que {L(3)} x precisa ser positivo (é logaritmando do log de fora).',
 f'{L("1/2")} y &gt; 0: teste y = 1/4 ⇒ {L("1/2")} (1/4) = 2 &gt; 0 ✔; y = 4 ⇒ −2 ✘. Então vale para 0 &lt; y &lt; 1.',
 [f'{L("1/2")}({L(3)} x) &gt; {L("1/2")} 1 ⇒ (base &lt; 1, inverte) {L(3)} x &lt; 1.',
  f'Condição do log de fora: {L(3)} x &gt; 0.',
  f'Então 0 &lt; {L(3)} x &lt; 1 ⇒ 3{sup(0)} &lt; x &lt; 3{sup(1)} (base 3 &gt; 1, mantém) ⇒ <b>1 &lt; x &lt; 3</b>.'],
 '', 'A) 1 &lt; x &lt; 3',
 f'não inverter a desigualdade na base 1/2 e chegar em {L(3)} x &gt; 1 ⇒ x &gt; 3 (alternativa E). Ou esquecer que {L(3)} x &gt; 0 e marcar D.',
 'base entre 0 e 1 é uma função decrescente: quanto maior o logaritmando, menor o log. Por isso inverte.'))

ARTS.append(art(6, 'b', 'Soluções inteiras', '', 3,
 f'A soma das soluções inteiras da inequação {L("1/2")}(x{sup(2)} − 3x) ≥ −2 é:',
 [('a','0'),('b','3'),('c','6'),('d','9'),('e','A inequação possui infinitas soluções inteiras.')],
 'Somar todas as soluções inteiras.',
 f'escreva −2 como log na base 1/2: −2 = {L("1/2")} 4. Como a base é menor que 1, inverte: x² − 3x ≤ 4. E não esqueça a existência: x² − 3x &gt; 0.',
 f'{L("1/2")} y ≥ −2 com y = 2 ⇒ −1 ≥ −2 ✔; y = 8 ⇒ −3 ✘. Vale para 0 &lt; y ≤ 4.',
 [f'−2 = {L("1/2")} 4 (porque (1/2){sup("−2")} = 4).',
  f'{L("1/2")}(x² − 3x) ≥ {L("1/2")} 4 ⇒ (inverte) x² − 3x ≤ 4 ⇒ x² − 3x − 4 ≤ 0 ⇒ −1 ≤ x ≤ 4.',
  'Existência: x² − 3x &gt; 0 ⇒ x(x − 3) &gt; 0 ⇒ x &lt; 0 ou x &gt; 3.',
  'Interseção: [−1, 0[ ∪ ]3, 4]. Inteiros: <b>−1 e 4</b>.',
  'Soma: −1 + 4 = <b>3</b>.'],
 '<h5>Visual: y = x² − 3x precisa ficar entre 0 (exclusive) e 4 (inclusive)</h5>' + svgbox('g6', 420, 260, 'Parábola x ao quadrado menos 3x entre as retas y igual a 0 e y igual a 4', scroll=False),
 'B) 3',
 'esquecer a condição de existência e somar −1 + 0 + 1 + 2 + 3 + 4 = 9 (alternativa D). Os inteiros 0, 1, 2 e 3 deixam x² − 3x ≤ 0, e aí o log não existe.',
 'inequação com log: (1) passe tudo para a mesma base, (2) inverta se a base for menor que 1, (3) intersecte com a existência.'))

ARTS.append(art(7, 'c', 'Quantos algarismos?', '', 2,
 f'Considerando log 2 = 0,301, a quantidade de algarismos do número N = 2{sup(100)} · 5{sup(40)} é:',
 [('a','31'),('b','58'),('c','59'),('d','60'),('e','100')],
 'Quantos dígitos tem N.',
 f'junte cada 5 com um 2 para formar 10: 2{sup(40)}·5{sup(40)} = 10{sup(40)}. Sobra 2{sup(60)}. Multiplicar por 10{sup(40)} só acrescenta 40 zeros.',
 f'2{sup(5)}·5{sup(3)} = 2{sup(2)}·10{sup(3)} = 4000: 1 algarismo (do 4) + 3 zeros = 4 algarismos.',
 [f'N = 2{sup(60)}·(2·5){sup(40)} = 2{sup(60)}·10{sup(40)}.',
  f'log 2{sup(60)} = 60·0,301 = 18,06 ⇒ 2{sup(60)} tem 18 + 1 = 19 algarismos.',
  '10<sup>40</sup> acrescenta 40 zeros ⇒ 19 + 40 = <b>59</b> algarismos.',
  'Direto: log N = 18,06 + 40 = 58,06 ⇒ 58 + 1 = 59.'],
 '', 'C) 59',
 'marcar 58: usou a parte inteira do log sem somar 1. Um número com log entre 58 e 59 está entre 10<sup>58</sup> (que tem 59 algarismos) e 10<sup>59</sup>.',
 'algarismos = ⌊log N⌋ + 1. Teste com 100: log 100 = 2, e 100 tem 3 algarismos.'))

ARTS.append(art(8, 'd', 'Colônias de bactérias', '', 2,
 f'Duas colônias de bactérias, A e B, são observadas a partir do instante t = 0. O número de bactérias de cada colônia, t horas após o início da observação, é dado por P{sub("A")}(t) = 1000 · 3{sup("t")} e P{sub("B")}(t) = 8000 · 2{sup("t")}. Utilizando log 2 = 0,30 e log 3 = 0,48, as duas colônias terão o mesmo número de bactérias após:',
 [('a',f'{fr("9","16")} de hora'),('b','1,875 hora'),('c','3 horas'),('d','5 horas'),('e','8 horas')],
 'O instante t em que P<sub>A</sub>(t) = P<sub>B</sub>(t).',
 'iguale, junte as potências de mesmo expoente num lado (3<sup>t</sup>/2<sup>t</sup> = (3/2)<sup>t</sup>) e aplique log para “descer” o t.',
 f'(3/2){sup("t")} = 9/4 ⇒ t = 2, sem precisar de log, porque 9/4 = (3/2){sup(2)}. Quando não dá para ver a potência, o log resolve.',
 ['1000·3<sup>t</sup> = 8000·2<sup>t</sup> ⇒ (3/2)<sup>t</sup> = 8.',
  't·log(3/2) = log 8 ⇒ t·(log 3 − log 2) = 3 log 2.',
  f't = {fr("3 · 0,30", "0,48 − 0,30")} = {fr("0,90", "0,18")} = <b>5</b>.',
  'Observação: com os logs exatos dá t ≈ 5,13 h. A prova usa valores aproximados, e com eles a conta fecha em 5.'],
 '', 'D) 5 horas',
 'calcular log(3/2) como log 3 / log 2 = 1,6 (errado: log de quociente é <b>subtração</b>). Isso leva a t = 0,9/1,6 = 9/16 (alternativa A).',
 'log(a/b) = log a − log b. Já log a / log b é mudança de base, outra coisa.'))

ARTS.append(art(9, 'e', 'Leitura do gráfico', '', 3,
 f'A figura abaixo representa o gráfico da função f(x) = {L("a")}(x + b), com a &gt; 0, a ≠ 1 e b real. A reta tracejada x = −2 é assíntota ao gráfico de f.{{FIG}}Analise as afirmativas:<br>I. a · b = 8.<br>II. A inversa de f é f{sup("−1")}(x) = 4{sup("x")} − 2.<br>III. f(x) &lt; 0 se, e somente se, −2 &lt; x &lt; −1.<br>IV. O gráfico de f{sup("−1")} intercepta o eixo das ordenadas no ponto (0, −1).<br>Estão corretas:',
 [('a','apenas I e II.'),('b','apenas II e III.'),('c','apenas I, II e IV.'),('d','apenas I, III e IV.'),('e','I, II, III e IV.')],
 'Descobrir a e b pelo gráfico e testar as quatro afirmativas.',
 f'a assíntota vertical de {L("a")}(x + b) acontece onde x + b = 0, então <b>b = 2</b>. Depois use o ponto (2, 1) para achar a.',
 f'{L(3)}(x + 5) tem assíntota em x = −5 e passa por (−4, 0), porque {L(3)} 1 = 0.',
 ['Assíntota em x = −2 ⇒ x + b = 0 em x = −2 ⇒ b = 2.',
  f'Ponto (2, 1): {L("a")}(2 + 2) = 1 ⇒ a = 4. (O ponto (−1, 0) confere: {L(4)} 1 = 0.)',
  'I. a·b = 4·2 = 8 ✔.',
  f'II. y = {L(4)}(x + 2) ⇒ x + 2 = 4{sup("y")} ⇒ f{sup("−1")}(x) = 4{sup("x")} − 2 ✔.',
  'III. f(x) &lt; 0 ⇔ 0 &lt; x + 2 &lt; 1 ⇔ −2 &lt; x &lt; −1 ✔ (é o trecho do gráfico abaixo do eixo x).',
  'IV. f<sup>−1</sup>(0) = 4<sup>0</sup> − 2 = −1 ⇒ passa por (0, −1) ✔. (Faz sentido: f passa por (−1, 0), e a inversa troca x com y.)',
  'Todas corretas.'],
 '', 'E) I, II, III e IV',
 'achar que a III está errada por esquecer que antes de −2 a função nem existe; ou errar a IV trocando o ponto (−1, 0) de f por (0, −1) sem perceber que é exatamente a troca da inversa.',
 'gráfico da inversa = reflexo na reta y = x. Todo ponto (p, q) de f vira (q, p) em f<sup>−1</sup>.',
 fig=svgbox('fig9', 420, 280, 'Gráfico de log na base 4 de x mais 2 com assíntota em x igual a menos 2', scroll=False)))

RESUMO = [
 ('1','E','Domínio de log: base &gt; 0, base ≠ 1, logaritmando &gt; 0. O ≠ 1 tira o x = 2.'),
 ('2','C','x<sup>log 3</sup> = 3<sup>log x</sup>: as duas parcelas são iguais.'),
 ('3','D','Mudança de base vira 2º grau em t = log<sub>3</sub> x; produto dos x = 3<sup>t₁+t₂</sup>.'),
 ('4','A','a<sup>log<sub>a</sub> b</sup> = b só onde o log existe: intersecte com x &gt; 0, x ≠ 1.'),
 ('5','A','Base &lt; 1 inverte; log de dentro precisa ser positivo.'),
 ('6','B','Mesma base, inverte (base 1/2) e intersecte com a existência.'),
 ('7','C','Junte 2·5 = 10; algarismos = ⌊log N⌋ + 1.'),
 ('8','D','Iguale, agrupe (3/2)<sup>t</sup> e aplique log; log(a/b) = log a − log b.'),
 ('9','E','Assíntota dá b, um ponto dá a; inversa troca x com y.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('fig9');if(!s)return;const lg4=x=>Math.log(x+2)/Math.log(4);
  const o={xmin:-3,xmax:5,ymin:-2.5,ymax:2,ticks:[[-2,'−2'],[-1,'−1'],[2,'2']],yticks:[[1,'1']]};
  const g=plot(s,o,[{f:lg4,de:-1.995,cor:'#7a3db8'}],[[-1,0,''],[2,1,'(2, 1)']]);
  el('line',{x1:g.X(-2),y1:g.Y(o.ymin),x2:g.X(-2),y2:g.Y(o.ymax),stroke:'#6b6b6b','stroke-dasharray':'5 4','stroke-width':1.5},s);
  el('line',{x1:g.X(2),y1:g.Y(0),x2:g.X(2),y2:g.Y(1),stroke:'#6b6b6b','stroke-dasharray':'2 3'},s);
  el('line',{x1:g.X(0),y1:g.Y(1),x2:g.X(2),y2:g.Y(1),stroke:'#6b6b6b','stroke-dasharray':'2 3'},s);
})();
(function(){const s=document.getElementById('g6');if(!s)return;
  const o={xmin:-2,xmax:5,ymin:-3,ymax:6,ticks:[[-1,'−1'],[3,'3'],[4,'4']],yticks:[[4,'4']]};
  const g=plot(s,o,[{f:x=>x*x-3*x,cor:'#a67c1f',rot:[4.3,5.4,'x² − 3x']},{f:x=>4,cor:'#1d4f91',dash:'6 4',w:1.5}],
    [[-1,4,'x = −1','#1f7a4d'],[4,4,'x = 4','#1f7a4d']]);
  [[-1,0],[3,4]].forEach(([a,b])=>el('rect',{x:g.X(a),y:g.Y(0)-5,width:g.X(b)-g.X(a),height:10,fill:'rgba(31,122,77,.35)'},s));
  el('text',{x:g.X(1.5),y:g.Y(-2.2),'text-anchor':'middle','font-size':12,'font-weight':700,fill:'#b3261e'},s,'aqui x² − 3x ≤ 0: log não existe');
})();
'''
