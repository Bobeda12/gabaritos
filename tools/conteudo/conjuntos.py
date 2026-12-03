from gab import *

def bar(x): return f'<span style="text-decoration:overline">{x}</span>'

PASTA = 'conjuntos-aprofundamento'
KEY = 'conj-aprof-respostas'
TITULO = 'Conjuntos'
CURTO = 'Conjuntos'
PAGE_TITLE = 'Conjuntos – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Conjuntos (aprofundamento): conjunto das partes, intervalos de conjuntos, álgebra de conjuntos, inclusão-exclusão, máximos e mínimos de interseção e diagramas com três conjuntos.'
BANCAS = 'ITA · Escola Naval · EFOMM · EPCAR · EsPCEx'
RODAPE = 'Questões de concursos (ITA, Escola Naval, EFOMM, EPCAR, EsPCEx) e de treino.'

LADDER = [
 (1, '|P(P(A))| = 16', '2ⁿ aplicado duas vezes', 2),
 (2, 'B ⊂ X ⊂ A', 'Escola Naval 2017 · subconjuntos de A − B', 3),
 (3, f'(A ∪ B) ∩ (A ∪ {bar("B")}) ∩ ({bar("A")} ∪ B)', 'distributiva ao contrário', 3),
 (4, '[A − (A ∩ B)] ∩ B = C', 'EPCAR · “necessariamente”', 3),
 (5, 'Descobrir C', 'EsPCEx 1998 · por eliminação', 3),
 (6, 'Múltiplos de 4, de 10 e ímpares', 'interseção escondida no mmc', 3),
 (7, 'Menor e maior n(A ∩ B)', 'o universo limita', 3),
 (8, 'Maior n(C)', 'EFOMM · 7 regiões, 4 equações', 4),
 (9, 'n(A) + n(B) + n(C)', 'ITA 2000 · inclusão-exclusão', 4),
]

KIT = [
 tool('Conjunto das partes', 'n(A) = k ⇒ n(P(A)) = 2<sup>k</sup>',
      'P(A) é o conjunto de todos os subconjuntos de A (inclui ∅ e o próprio A). Questões 1 e 2.',
      'A = {1, 2}: P(A) = {∅, {1}, {2}, {1, 2}}, 4 = 2² elementos.'),
 tool('Álgebra de conjuntos', '∩ funciona como “vezes”, ∪ como “mais”',
      f'Distributivas: A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C) e A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C). Questão 3.',
      f'B ∩ {bar("B")} = ∅ e B ∪ {bar("B")} = U.'),
 tool('Diferença', 'A − B = A ∩ ' + bar('B'),
      'Os elementos de A que não estão em B. Questão 4.',
      '{1, 2, 3} − {2, 5} = {1, 3}.'),
 tool('Inclusão-exclusão (2)', 'n(A ∪ B) = n(A) + n(B) − n(A ∩ B)',
      'Quem está nos dois foi contado duas vezes. Questões 6 e 7.',
      '30 gostam de chá, 20 de café, 8 dos dois: 30 + 20 − 8 = 42 gostam de pelo menos um.'),
 tool('Inclusão-exclusão (3)', 'n(A ∪ B ∪ C) = Σn − Σn(dois a dois) + n(A ∩ B ∩ C)',
      'Some os três, tire as interseções duplas, devolva a tripla. Questão 9.',
      'n = 5, 6, 7; duplas 2, 3, 1; tripla 1: 18 − 6 + 1 = 13.'),
 tool('Diagrama por regiões', 'três conjuntos = 7 regiões',
      'Dê um nome a cada região (só A, só B, A e B sem C…) e escreva cada dado como soma de regiões. Questões 5 e 8.',
      'n(A − C) = (só A) + (A e B, sem C).'),
]

ARTS = []
ARTS.append(art(1, 'b', '|P(P(A))| = 16', '', 2,
 'Seja A um conjunto tal que o conjunto das partes de P(A) possui 16 elementos, ou seja, |P(P(A))| = 16. Então A possui quantos elementos?',
 [('a','8'),('b','2'),('c','4'),('d','1'),('e','0')],
 'Quantos elementos tem A.',
 'aplique a regra 2ⁿ duas vezes, em camadas: P(A) tem 2ⁿ elementos; P(P(A)) tem 2 elevado a esse número.',
 'A = {x}: P(A) = {∅, {x}} (2 elementos) e P(P(A)) tem 2² = 4 elementos.',
 ['n(A) = n ⇒ n(P(A)) = 2ⁿ.',
  f'n(P(P(A))) = 2{sup("(2ⁿ)")} = 16 = 2⁴ ⇒ 2ⁿ = 4 ⇒ n = <b>2</b>.',
  'No concreto: A = {x, y} tem 4 subconjuntos, e um conjunto de 4 elementos tem 16 subconjuntos ✔.'],
 '', 'B) 2',
 'parar em 2ⁿ = 16 e marcar 4 (aplicou a fórmula uma vez só).',
 'P(P(A)) é uma “torre”: 2 elevado a 2ⁿ. Resolva de fora para dentro.'))

ARTS.append(art(2, 'a', 'B ⊂ X ⊂ A', 'Escola Naval 2017', 3,
 'A é um conjunto com n elementos e B é um subconjunto de A com p elementos, com n &gt; p e n, p ∈ ℕ. Determine o número de conjuntos X tais que B ⊂ X ⊂ A.',
 [('a',f'2{sup("n − p")}'),('b',f'2{sup("n − p + 1")}'),('c',f'2{sup("n + p")}'),('d',f'2{sup("n + p − 1")}'),('e',f'2{sup("n − p − 1")}')],
 'Quantos conjuntos X ficam “entre” B e A.',
 'todo X desses é B mais um pedaço de A − B. Escolher X é o mesmo que escolher um subconjunto de A − B, que tem n − p elementos.',
 'A = {1, 2, 3}, B = {1}: X pode ser {1}, {1, 2}, {1, 3}, {1, 2, 3}. São 4 = 2² = 2³⁻¹ ✔.',
 ['X precisa conter B inteiro; os outros elementos de X vêm de A − B.',
  'Cada subconjunto Y de A − B gera um X = B ∪ Y, e vice-versa.',
  'n(A − B) = n − p ⇒ <b>2<sup>n − p</sup></b> conjuntos X.'],
 '', 'A) 2<sup>n − p</sup>',
 'contar os subconjuntos de A inteiro (2ⁿ) ou somar p no expoente.',
 'conjuntos “presos” entre B e A: 2 elevado ao número de elementos livres (os de A − B). Aqui ⊂ é inclusão ampla (X pode ser B ou A).'))

ARTS.append(art(3, 'c', 'Álgebra de conjuntos', '', 3,
 f'Sejam A e B subconjuntos de um conjunto universo U, e seja {bar("X")} o complementar de X em relação a U. A operação (A ∪ B) ∩ (A ∪ {bar("B")}) ∩ ({bar("A")} ∪ B) é sempre equivalente a:',
 [('a','A ∪ B'),('b','A − B'),('c','A ∩ B'),('d','B − A'),('e','∅')],
 'Uma forma simplificada da expressão.',
 'os dois primeiros fatores têm A em comum: dá para “colocar A em evidência”, como na álgebra comum.',
 f'(x + y)(x + 1 − y)… na álgebra de conjuntos é mais simples: (A ∪ C) ∩ (A ∪ {bar("C")}) = A ∪ (C ∩ {bar("C")}) = A ∪ ∅ = A.',
 [f'(A ∪ B) ∩ (A ∪ {bar("B")}) = A ∪ (B ∩ {bar("B")}) = A ∪ ∅ = A.',
  f'Sobra A ∩ ({bar("A")} ∪ B) = (A ∩ {bar("A")}) ∪ (A ∩ B) = ∅ ∪ (A ∩ B).',
  'Resultado: <b>A ∩ B</b>.',
  'Teste com U = {1, 2, 3, 4}, A = {1, 2}, B = {2, 3}: (A ∪ B) = {1, 2, 3}; A ∪ B̄ = {1, 2, 4}; Ā ∪ B = {2, 3, 4}. Interseção = {2} = A ∩ B ✔.'],
 '', 'C) A ∩ B',
 'partir para o diagrama de Venn e errar o sombreado. A álgebra resolve em duas linhas.',
 'a distributiva funciona nos dois sentidos: (A ∪ B) ∩ (A ∪ C) = A ∪ (B ∩ C).'))

ARTS.append(art(4, 'd', '[A − (A ∩ B)] ∩ B = C', 'EPCAR', 3,
 'Dados os conjuntos finitos A, B e C tais que [A − (A ∩ B)] ∩ B = C, pode-se afirmar, necessariamente, que:',
 [('a','C ⊂ (A × B)'),('b','n(A − B) &lt; n(B)'),('c','n(A ∩ C) &gt; n(A ∩ B) − n(B)'),('d','n(B ∩ C) = n(C)')],
 'A afirmação verdadeira em todos os casos.',
 'simplifique antes de testar alternativas: A − (A ∩ B) é A − B, e nada de A − B está em B. Então C é sempre vazio.',
 'A = {1, 2}, B = {2, 3}: A − (A ∩ B) = {1}; {1} ∩ B = ∅.',
 ['A − (A ∩ B) = A − B (tira de A o que também está em B).',
  'C = (A − B) ∩ B = ∅.',
  'd) n(B ∩ C) = n(∅) = 0 = n(C). Sempre ✔.',
  'b) Com A grande e B pequeno, falha ✘.',
  'c) Vira 0 &gt; n(A ∩ B) − n(B). Se B ⊂ A, o lado direito é 0 e fica 0 &gt; 0 ✘.',
  'a) ∅ está contido em qualquer conjunto se “⊂” for inclusão ampla; com a leitura de inclusão estrita, falha quando A × B = ∅. A banca considera só a d.'],
 '', 'D) n(B ∩ C) = n(C)',
 'ler “necessariamente” como “possivelmente”: várias alternativas valem em alguns casos, só a d vale em todos.',
 'em questão de “necessariamente”, simplifique a expressão primeiro e procure um contraexemplo para cada alternativa.'))

ARTS.append(art(5, 'c', 'Descobrir C', 'EsPCEx 1998', 3,
 'Considerando as seguintes condições:<br>A ∪ B ∪ C = {n ∈ ℕ | 1 ≤ n ≤ 10}, A ∪ B = {n ∈ ℕ | 1 ≤ n ≤ 8},<br>A ∩ B = {2, 3, 8}, A ∩ C = {2, 7}, B ∩ C = {2, 5, 6},<br>determine o conjunto C.',
 [('a','{9, 10}'),('b','{5, 6, 9, 10}'),('c','{2, 5, 6, 7, 9, 10}'),('d','{2, 5, 6, 7}'),('e','A ∪ B')],
 'Todos os elementos de C.',
 'C tem três tipos de elemento: os que só estão em C (9 e 10, que faltam em A ∪ B), os que estão em C e em A, e os que estão em C e em B.',
 'A ∪ C = {1, 2, 3}, A = {1}, A ∩ C = ∅: C = {2, 3}, porque 2 e 3 só podem vir de C.',
 ['9 e 10 estão em A ∪ B ∪ C mas não em A ∪ B ⇒ estão em C.',
  'A ∩ C = {2, 7} e B ∩ C = {2, 5, 6} também são partes de C.',
  'Nenhum outro número de 1 a 8 pode estar em C: ele estaria em A ou em B e apareceria numa dessas interseções.',
  'C = <b>{2, 5, 6, 7, 9, 10}</b>.'],
 '', 'C) {2, 5, 6, 7, 9, 10}',
 'marcar A ({9, 10}), esquecendo que as interseções com A e com B também são pedaços de C.',
 'C = (só C) ∪ (C ∩ A) ∪ (C ∩ B). Monte por partes.'))

ARTS.append(art(6, 'd', 'Múltiplos de 4, de 10 e ímpares', '', 3,
 'Considere um subconjunto A ⊂ ℤ, com y elementos, no qual todo elemento é múltiplo de 4, múltiplo de 10 ou ímpar. Sabendo que, desses y elementos:<br>• 13 são múltiplos de 4;<br>• 7 são múltiplos de 10;<br>• 5 são múltiplos de 20; e<br>• 9 são números ímpares,<br>é correto dizer que y é um número:',
 [('a','par menor que 19.'),('b','ímpar entre 10 e 20.'),('c','primo maior que 21.'),('d','múltiplo de 12.')],
 'Quanto vale y e qual a sua característica.',
 'mmc(4, 10) = 20: ser múltiplo de 20 é o mesmo que ser múltiplo de 4 e de 10. Os 5 múltiplos de 20 são a interseção. E os ímpares não se misturam com os outros (múltiplos de 4 e de 10 são pares).',
 'múltiplos de 2 e de 3 numa lista: múltiplo dos dois = múltiplo de 6. 10 pares, 6 múltiplos de 3, 2 múltiplos de 6 ⇒ 10 + 6 − 2 = 14.',
 ['Múltiplos de 4 ou de 10: 13 + 7 − 5 = 15.',
  'Ímpares: 9, todos fora desse grupo.',
  'y = 15 + 9 = 24 = 2·12 ⇒ <b>múltiplo de 12</b>.'],
 '', 'D) múltiplo de 12',
 'somar tudo (13 + 7 + 5 + 9 = 34) ou não descontar a interseção (13 + 7 + 9 = 29).',
 'quando o enunciado não dá a interseção, procure-a escondida: mmc, “e ao mesmo tempo”, etc.'))

ARTS.append(art(7, 'b', 'Menor e maior n(A ∩ B)', '', 3,
 'Sejam A e B subconjuntos de um conjunto universo U, sendo n(U) = 120, n(A) = 75, n(B) = 68. O menor e o maior valor que n(A ∩ B) pode assumir são, respectivamente:',
 [('a','0 e 68'),('b','23 e 68'),('c','23 e 75'),('d','7 e 68'),('e','23 e 120')],
 'Os limites possíveis para a interseção.',
 'máximo: a interseção cabe dentro do menor conjunto. Mínimo: A ∪ B não pode passar de 120, então a sobra tem que estar na interseção.',
 'turma de 30: 20 jogam bola e 18 vôlei. 20 + 18 = 38 &gt; 30 ⇒ pelo menos 8 fazem os dois; no máximo 18.',
 ['Máximo: A ∩ B ⊂ B ⇒ n(A ∩ B) ≤ 68 (acontece se B ⊂ A).',
  'Mínimo: n(A ∪ B) = 75 + 68 − n(A ∩ B) ≤ 120 ⇒ n(A ∩ B) ≥ 23 (acontece se A ∪ B = U).',
  'Resposta: <b>23 e 68</b>.'],
 '', 'B) 23 e 68',
 'marcar “0 e 68”, achando que A e B podem ser disjuntos. Não cabem: 75 + 68 = 143 &gt; 120.',
 'mínimo da interseção = n(A) + n(B) − n(U) (se der positivo); máximo = o menor dos dois.'))

ARTS.append(art(8, 'd', 'Maior n(C)', 'EFOMM', 4,
 'Se X é um conjunto com número finito de elementos, n(X) representa o número de elementos do conjunto X. Considere os conjuntos A, B e C com as seguintes propriedades:<br>n(A ∪ B ∪ C) = 25, n(A − C) = 13, n(B − A) = 10, n(A ∩ C) = n(C − (A ∪ B)).<br>O maior valor possível de n(C) é igual a:',
 [('a','9'),('b','10'),('c','11'),('d','12'),('e','13')],
 'O maior número de elementos que C pode ter.',
 'A ∪ B ∪ C se divide em quatro blocos sem sobreposição: A − C, B − A, A ∩ C e “só C”. Os dois últimos são iguais.',
 'Um bloco de 4 e outro de 6 cobrindo 14 elementos com dois pedaços iguais x: 4 + 6 + 2x = 14 ⇒ x = 2.',
 ['Blocos: (A − C) + (B − A) + (A ∩ C) + (só C) = 25.',
  '13 + 10 + 2x = 25 ⇒ x = 1. Então n(A ∩ C) = 1 e n(só C) = 1.',
  'C = (A ∩ C) + (só C) + (B ∩ C sem A) = 1 + 1 + bc.',
  'bc é parte de B − A, que tem 10 elementos ⇒ bc ≤ 10.',
  'Máximo: n(C) = 2 + 10 = <b>12</b>.'],
 '', 'D) 12',
 'tentar preencher as sete regiões do diagrama: são 7 incógnitas e 4 equações; não fecha. Só precisa do bloco que importa.',
 'separe o total em blocos disjuntos que correspondam aos dados. O que sobra livre é o que você maximiza.'))

ARTS.append(art(9, 'd', 'n(A) + n(B) + n(C)', 'ITA 2000', 4,
 'Denotemos por n(X) o número de elementos de um conjunto finito X. Sejam A, B e C conjuntos tais que n(A ∪ B) = 8, n(A ∪ C) = 9, n(B ∪ C) = 10, n(A ∪ B ∪ C) = 11 e n(A ∩ B ∩ C) = 2. Então, n(A) + n(B) + n(C) é igual a:',
 [('a','11'),('b','14'),('c','15'),('d','18'),('e','25')],
 'A soma S = n(A) + n(B) + n(C).',
 'escreva cada interseção dupla com a fórmula de dois conjuntos (n(A ∩ B) = n(A) + n(B) − n(A ∪ B)) e jogue tudo na fórmula de três conjuntos.',
 'dois conjuntos: n(A) + n(B) = 9 e n(A ∪ B) = 7 ⇒ n(A ∩ B) = 2.',
 ['n(A ∩ B) = n(A) + n(B) − 8; n(A ∩ C) = n(A) + n(C) − 9; n(B ∩ C) = n(B) + n(C) − 10.',
  'Soma das duplas: 2S − 27.',
  'n(A ∪ B ∪ C) = S − (2S − 27) + 2 ⇒ 11 = −S + 29 ⇒ <b>S = 18</b>.'],
 '', 'D) 18',
 'esquecer de somar a interseção tripla de volta na fórmula de três conjuntos.',
 'ITA adora dar uniões em vez de interseções: converta com n(A ∩ B) = n(A) + n(B) − n(A ∪ B).'))

RESUMO = [
 ('1','B','2^(2ⁿ) = 16 ⇒ 2ⁿ = 4 ⇒ n = 2.'),
 ('2','A','X = B ∪ (subconjunto de A − B): 2<sup>n − p</sup>.'),
 ('3','C','Os dois primeiros fatores dão A; A ∩ (Ā ∪ B) = A ∩ B.'),
 ('4','D','A − (A ∩ B) = A − B, que não encosta em B: C = ∅.'),
 ('5','C','9, 10 (só C) mais A ∩ C e B ∩ C.'),
 ('6','D','13 + 7 − 5 = 15 pares; mais 9 ímpares = 24.'),
 ('7','B','Mínimo 75 + 68 − 120 = 23; máximo 68.'),
 ('8','D','13 + 10 + 2x = 25 ⇒ x = 1; n(C) ≤ 1 + 1 + 10.'),
 ('9','D','11 = S − (2S − 27) + 2 ⇒ S = 18.'),
]
