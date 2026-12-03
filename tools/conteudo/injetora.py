from gab import *

PASTA = 'injetora-aprofundamento'
KEY = 'inj-aprof-respostas'
TITULO = 'Injetora, Sobrejetora e Bijetora'
CURTO = 'Injetora'
PAGE_TITLE = 'Injetora, Sobrejetora e Bijetora – Aprofundamento · Gabarito comentado'
DESC = 'Gabarito comentado da lista de Injetora, Sobrejetora e Bijetora (aprofundamento): tabelas, gráficos, restrições, contagem de funções, funções por partes e bijeção entre ℤ e ℕ.'
BANCAS = 'EsPCEx · treino'
RODAPE = 'A questão 7 é adaptada da EsPCEx 2016; as demais são questões de treino.'

LADDER = [
 (1, 'Tabelas de f e g', 'classificar f, g e g ∘ f', 2),
 (2, 'f(f(3x − 5)) = 9', 'injetora “cancela” f', 2),
 (3, 'A com 5, B com 4', 'casa dos pombos', 3),
 (4, 'Restrição pelo gráfico', 'teste da reta horizontal', 3),
 (5, 'f(x) = ax + b bijetora', 'crescente ou decrescente', 2),
 (6, 'Bijeção sem ponto fixo', 'completar a tabela', 3),
 (7, 'Funções não injetoras', 'EsPCEx 2016 · total − injetoras', 3),
 (8, 'Função por partes com k', 'sobreposição × buraco', 4),
 (9, 'Bijeção de ℤ em ℕ', 'pares e ímpares', 4),
]

KIT = [
 tool('Injetora', 'x₁ ≠ x₂ ⇒ f(x₁) ≠ f(x₂)',
      'Elementos diferentes têm imagens diferentes. No gráfico: toda reta horizontal corta no máximo uma vez. Questões 1, 2, 4 e 8.',
      'f(x) = x² em ℝ não é injetora: f(−2) = f(2) = 4.'),
 tool('Sobrejetora', 'Im(f) = contradomínio',
      'Todo elemento do contradomínio é atingido. Depende do contradomínio escolhido! Questões 1, 4, 5 e 8.',
      'f(x) = x² de ℝ em [0, +∞[ é sobrejetora; de ℝ em ℝ não é (−1 nunca aparece).'),
 tool('Bijetora', 'injetora e sobrejetora',
      'Cada elemento do contradomínio é imagem de exatamente um. Só bijetoras têm inversa. Questões 4, 5, 6 e 9.',
      'f(x) = 2x + 1 de ℝ em ℝ: cada y vem de x = (y − 1)/2.'),
 tool('Contagem (finitos)', 'injetora exige #A ≤ #B; sobrejetora exige #A ≥ #B',
      'Casa dos pombos: 5 pombos em 4 casas, alguma casa fica com dois. Questão 3.',
      'De {1, 2, 3} em {a, b} não existe injetora; sempre dois números “dividem” a mesma letra.'),
 tool('Quantas funções', 'total = #B<sup>#A</sup>  ·  injetoras = #B·(#B − 1)·…',
      'Cada elemento de A escolhe uma imagem. Injetora: cada escolha tira uma opção. Questão 7.',
      'De {1, 2} em {a, b, c}: 3² = 9 funções, 3·2 = 6 injetoras.'),
 tool('Cancelar f', 'f injetora: f(a) = f(b) ⇒ a = b',
      'Permite “tirar o f” dos dois lados de uma igualdade. Questão 2.',
      'f injetora com f(2) = 7: f(x + 1) = 7 ⇒ x + 1 = 2 ⇒ x = 1.'),
]

ARTS = []
ARTS.append(art(1, 'd', 'Tabelas de f e g', '', 2,
 'Sejam A = {1, 2}, B = {1, 2, 3} e C = {1, 2}. As funções f: A → B e g: B → C são dadas pelas tabelas:' +
 table([['x','1','2'],['f(x)','3','1']]) + table([['x','1','2','3'],['g(x)','2','2','1']]) +
 'Analise as afirmativas:<br>I. A função g ∘ f: A → C é bijetora.<br>II. A função f é sobrejetora.<br>III. A função g é injetora.<br>IV. A função g é sobrejetora.<br>Estão corretas:',
 [('a','apenas I.'),('b','apenas I e II.'),('c','apenas II e III.'),('d','apenas I e IV.'),('e','apenas I, II e IV.')],
 'Quais afirmativas são verdadeiras.',
 'para cada função, olhe a linha das imagens: tem repetição? (então não é injetora). Falta algum elemento do contradomínio? (então não é sobrejetora).',
 'h: {1, 2, 3} → {a, b} com h(1) = a, h(2) = a, h(3) = b. Repete a ⇒ não injetora. Atinge a e b ⇒ sobrejetora.',
 ['g ∘ f: (g ∘ f)(1) = g(3) = 1 e (g ∘ f)(2) = g(1) = 2. Imagens 1 e 2, sem repetição, cobrindo C ⇒ bijetora. I ✔.',
  'f: imagens {3, 1}; o 2 de B não é atingido. II ✘.',
  'g: g(1) = g(2) = 2. III ✘.',
  'g: imagens {2, 1} = C. IV ✔.'],
 '', 'D) apenas I e IV',
 'achar que g ∘ f não pode ser bijetora porque g não é injetora. A composta só usa g em 3 e 1 (as imagens de f), e ali g não repete.',
 'monte a tabela da composta antes de classificar. Classificar g ∘ f pelas propriedades de f e g sozinhas engana.'))

ARTS.append(art(2, 'c', 'f(f(3x − 5)) = 9', '', 2,
 'Seja f: ℝ → ℝ uma função injetora tal que f(1) = 4 e f(4) = 9. O valor de x que satisfaz f(f(3x − 5)) = 9 é:',
 [('a','1'),('b','3'),('c','2'),('d','14/3'),('e','não é possível determinar, pois a lei de f não foi dada.')],
 'O x que torna verdadeira a igualdade.',
 'como f é injetora, f(a) = f(b) obriga a = b. Use isso para “descascar” um f de cada vez, de fora para dentro.',
 'g injetora com g(5) = 0: g(2x) = 0 ⇒ g(2x) = g(5) ⇒ 2x = 5 ⇒ x = 5/2.',
 ['f(f(3x − 5)) = 9 = f(4) ⇒ f(3x − 5) = 4 (injetora).',
  'f(3x − 5) = 4 = f(1) ⇒ 3x − 5 = 1 ⇒ x = <b>2</b>.'],
 '', 'C) 2',
 'marcar E: a lei de f não é necessária, só os dois valores dados e a injetividade.',
 'injetora = pode cancelar f. Se a função não fosse injetora, f(a) = f(b) não diria nada sobre a e b.'))

ARTS.append(art(3, 'e', 'A com 5, B com 4', '', 3,
 'Sejam A = {1, 2, 3, 4, 5} e B = {6, 7, 8, 9}. Analise as afirmativas:<br>I. Existe uma função f: A → B injetora.<br>II. Para qualquer função f: A → B, existem dois elementos distintos de A com a mesma imagem.<br>III. Existe uma função g: B → A sobrejetora.<br>IV. Existe uma função g: B → A injetora.<br>Estão corretas:',
 [('a','apenas IV.'),('b','apenas I e III.'),('c','apenas I e IV.'),('d','apenas II e III.'),('e','apenas II e IV.')],
 'Quais afirmativas são verdadeiras.',
 'só importa o tamanho dos conjuntos. Ir do maior (5) para o menor (4): alguém repete. Ir do menor para o maior: não dá para cobrir tudo.',
 '3 alunos e 2 cadeiras: dois sentam juntos (não injetora). 2 alunos e 3 cadeiras: uma cadeira fica vazia (não sobrejetora).',
 ['I. 5 elementos em 4 imagens: alguma imagem se repete. Não existe injetora ✘.',
  'II. É exatamente a casa dos pombos ✔.',
  'III. B tem 4 elementos e só gera até 4 imagens; não cobre os 5 de A ✘.',
  'IV. Basta g(6) = 1, g(7) = 2, g(8) = 3, g(9) = 4 ✔.'],
 '', 'E) apenas II e IV',
 'confundir as direções: de A (5) para B (4) é que falha a injetora; de B para A é que falha a sobrejetora.',
 'conjuntos finitos: injetora precisa #domínio ≤ #contradomínio; sobrejetora precisa #domínio ≥ #contradomínio; bijetora, tamanhos iguais.'))

ARTS.append(art(4, 'd', 'Restrição pelo gráfico', '', 3,
 'O gráfico abaixo representa uma função f definida no intervalo [0, 8], formado por segmentos de reta.{FIG}Em qual das alternativas a restrição de f indicada é uma função bijetora?',
 [('a','f: [0, 4] → [1, 5]'),('b','f: [0, 2] → [1, 6]'),('c','f: [2, 6] → [3, 6]'),('d','f: [6, 8] → [0, 6]'),('e','f: [6, 8] → [0, 5]')],
 'A restrição que é injetora e sobrejetora.',
 'leia os pontos: (0, 1), (2, 5), (4, 3), (6, 6), (8, 0). Injetora no trecho: o gráfico só sobe ou só desce. Sobrejetora: os valores do trecho cobrem exatamente o contradomínio.',
 'em [0, 2], f sobe de 1 a 5: é bijetora de [0, 2] em [1, 5]. Mas de [0, 2] em [1, 6] não é, porque 6 nunca é atingido.',
 ['a) Em [0, 4] f sobe até 5 e desce até 3: valores entre 3 e 5 repetem ✘.',
  'b) Em [0, 2] f só sobe (injetora), mas a imagem é [1, 5], não [1, 6] ✘.',
  'c) Em [2, 6] desce de 5 a 3 e sobe a 6: repete valores entre 3 e 5 ✘.',
  'd) Em [6, 8] f só desce, de 6 até 0: imagem exatamente [0, 6] ✔.',
  'e) Mesmo trecho, mas 6 está fora de [0, 5]: f(6) = 6 sairia do contradomínio, então nem é função assim ✘.'],
 '', 'D) f: [6, 8] → [0, 6]',
 'marcar B porque o trecho é crescente: esquecer de conferir se a imagem bate com o contradomínio.',
 'bijetora em gráfico: monótona no trecho (injetora) e imagem = contradomínio (sobrejetora). Confira as duas coisas.',
 fig=img('q4.png', 'Gráfico de f com pontos 0 1, 2 5, 4 3, 6 6 e 8 0', 380)))

ARTS.append(art(5, 'c', 'f(x) = ax + b bijetora', '', 2,
 'A função f: [0, 2] → [1, 5], dada por f(x) = ax + b, com a e b reais, é bijetora. Os possíveis valores de a são:',
 [('a','apenas 2.'),('b','apenas −2.'),('c','2 ou −2.'),('d','1/2 ou −1/2.'),('e','apenas 4.')],
 'Os valores possíveis da inclinação a.',
 'uma reta bijetora de [0, 2] em [1, 5] liga as pontas: ou (0, 1) com (2, 5) (crescente), ou (0, 5) com (2, 1) (decrescente).',
 'g: [0, 1] → [0, 3] afim bijetora: g(x) = 3x (de 0 a 3) ou g(x) = 3 − 3x (de 3 a 0). a = 3 ou −3.',
 ['Crescente: f(0) = 1 e f(2) = 5 ⇒ a = (5 − 1)/2 = 2, b = 1.',
  'Decrescente: f(0) = 5 e f(2) = 1 ⇒ a = (1 − 5)/2 = −2, b = 5.',
  'Logo a = <b>2 ou −2</b>.'],
 '', 'C) 2 ou −2',
 'só considerar a reta crescente e marcar A.',
 'afim bijetora entre intervalos: as pontas do domínio vão nas pontas do contradomínio, em qualquer das duas ordens.'))

ARTS.append(art(6, 'a', 'Bijeção sem ponto fixo', '', 3,
 'Seja A = {1, 2, 3, 4, 5} e seja f: A → A uma função bijetora tal que f(x) ≠ x para todo x ∈ A. Sabe-se que f(1) = 3, f(3) = 5 e f(f(2)) = 2. O valor de f(5) é:',
 [('a','1'),('b','2'),('c','3'),('d','4'),('e','5')],
 'O valor de f(5).',
 'bijetora em conjunto finito: cada número de 1 a 5 aparece exatamente uma vez como imagem. Monte a tabela e veja o que sobra.',
 'B = {1, 2, 3}, bijetora sem ponto fixo, f(1) = 2: sobram imagens {1, 3} para 2 e 3; f(3) ≠ 3 ⇒ f(3) = 1 e f(2) = 3.',
 ['Imagens já usadas: 3 e 5. Sobram 1, 2, 4 para f(2), f(4), f(5).',
  'f(2) ≠ 2. Se f(2) = 1, então f(f(2)) = f(1) = 3 ≠ 2 ✘. Logo f(2) = 4.',
  'f(f(2)) = f(4) = 2 ✔. Sobra f(5) = <b>1</b>.',
  'Tabela final: 1→3, 2→4, 3→5, 4→2, 5→1. Sem ponto fixo e sem repetição ✔.'],
 table([['x','1','2','3','4','5'],['f(x)','3','4','5','2','1']]),
 'A) 1',
 'testar f(2) = 1 e não conferir a condição f(f(2)) = 2.',
 'bijeção de um conjunto finito nele mesmo é uma “troca de lugares”: cada valor sai uma vez e entra uma vez.'))

ARTS.append(art(7, 'b', 'Funções não injetoras', 'EsPCEx 2016 · adaptada', 3,
 'Considere os conjuntos A = {1, 3, 5} e B = {2, 4, 6, 8}. O número de funções de A em B que não são injetoras é:',
 [('a','24'),('b','40'),('c','36'),('d','60'),('e','64')],
 'Quantas funções de A em B repetem alguma imagem.',
 'contar “não injetoras” direto é chato. Conte <b>todas</b> as funções e tire as injetoras.',
 'De {1, 2} em {a, b, c}: total 3·3 = 9; injetoras 3·2 = 6; não injetoras 3 (aa, bb, cc).',
 ['Total: cada elemento de A escolhe 1 de 4 imagens ⇒ 4·4·4 = 64.',
  'Injetoras: 4 escolhas para f(1), 3 para f(3), 2 para f(5) ⇒ 24.',
  'Não injetoras: 64 − 24 = <b>40</b>.'],
 '', 'B) 40',
 'marcar 24 (são as injetoras) ou 64 (são todas).',
 '“quantas NÃO são” → total menos as que são. Funções de A em B: #B<sup>#A</sup>.'))

ARTS.append(art(8, 'a', 'Função por partes com k', '', 4,
 'Considere a função f: ℝ → ℝ definida por f(x) = x + 3, se x &lt; 1, e f(x) = 2x + k, se x ≥ 1, em que k é uma constante real. Os valores de k para os quais f é injetora e os valores de k para os quais f é sobrejetora são, respectivamente:',
 [('a','k ≥ 2 e k ≤ 2'),('b','k ≤ 2 e k ≥ 2'),('c','k &gt; 2 e k &lt; 2'),('d','k ≥ 4 e k ≤ 4'),('e','k = 2 e k = 2')],
 'Para quais k f é injetora; para quais é sobrejetora.',
 'os dois pedaços são crescentes. O primeiro cobre ]−∞, 4[ (chega perto de 4 sem atingir). O segundo cobre [2 + k, +∞[. Se os pedaços se sobrepõem, algum valor repete; se sobra um buraco, algum valor falta.',
 'k = 5: segundo pedaço começa em 7. Os valores de 4 a 7 ficam sem ninguém ⇒ não sobrejetora (mas injetora). k = 0: começa em 2; valores de 2 a 4 aparecem duas vezes ⇒ não injetora (mas sobrejetora).',
 ['Pedaço 1: x &lt; 1 ⇒ x + 3 &lt; 4. Imagem ]−∞, 4[.',
  'Pedaço 2: x ≥ 1 ⇒ 2x + k ≥ 2 + k. Imagem [2 + k, +∞[.',
  'Injetora: não pode haver sobreposição ⇒ 2 + k ≥ 4 ⇒ <b>k ≥ 2</b>.',
  'Sobrejetora: não pode haver buraco ⇒ 2 + k ≤ 4 ⇒ <b>k ≤ 2</b>.',
  'Com k = 2 as duas valem: f é bijetora.'],
 svgbox('g8', 420, 300, 'Gráfico da função por partes com k igual a 2, sem salto nem sobreposição', scroll=False),
 'A) k ≥ 2 e k ≤ 2',
 'usar o valor 4 (onde termina o primeiro pedaço) como resposta e marcar D. A condição é sobre 2 + k, não sobre k.',
 'função por partes crescente: compare onde um pedaço termina com onde o outro começa. Sobrepôs, perde injetora; abriu buraco, perde sobrejetora.'))

ARTS.append(art(9, 'c', 'Bijeção de ℤ em ℕ', '', 4,
 'Considere ℕ = {0, 1, 2, 3, …} e a função f: ℤ → ℕ definida por f(n) = 2n, se n ≥ 0, e f(n) = −2n − 1, se n &lt; 0.<br>Analise as afirmativas:<br>I. f é injetora.<br>II. f é sobrejetora.<br>III. A função g: ℕ → ℤ, dada por g(n) = n, é injetora, mas não é sobrejetora.<br>IV. Como ℕ está contido em ℤ e ℕ ≠ ℤ, não existe função bijetora de ℤ em ℕ.<br>Estão corretas:',
 [('a','apenas I.'),('b','apenas I e II.'),('c','apenas I, II e III.'),('d','apenas II e IV.'),('e','I, II, III e IV.')],
 'Quais afirmativas são verdadeiras.',
 'faça uma tabela: os n ≥ 0 vão para os pares (0, 2, 4, …) e os n &lt; 0 vão para os ímpares (1, 3, 5, …). Cada natural aparece uma única vez.',
 'n = 3 ⇒ 6; n = −3 ⇒ 5; n = −1 ⇒ 1; n = 0 ⇒ 0. Para chegar em 7: ímpar, vem de −2n − 1 = 7 ⇒ n = −4.',
 ['I. Dentro de cada parte f é injetora, e uma parte dá pares enquanto a outra dá ímpares: nunca coincidem ✔.',
  'II. Natural par m vem de n = m/2 ≥ 0; ímpar m vem de n = −(m + 1)/2 &lt; 0 ✔.',
  'III. g(n) = n é injetora, mas nenhum natural vai em −1 ✔.',
  'IV. A própria f é uma bijeção de ℤ em ℕ ✘. Com conjuntos infinitos, “estar contido” não impede bijeção.'],
 table([['n','… −3','−2','−1','0','1','2','3 …'],['f(n)','… 5','3','1','0','2','4','6 …']]),
 'C) apenas I, II e III',
 'aceitar a IV usando a intuição dos conjuntos finitos (“ℕ é menor que ℤ”). A questão mostra justamente o contrário.',
 'para provar sobrejetora, pegue um elemento qualquer do contradomínio e mostre de onde ele vem. Separar pares e ímpares é o truque clássico para ℤ e ℕ.'))

RESUMO = [
 ('1','D','g ∘ f: 1 → 1, 2 → 2 (bijetora); g atinge todo C.'),
 ('2','C','Injetora cancela f: f(3x − 5) = 4 = f(1).'),
 ('3','E','Casa dos pombos: de 5 em 4 repete; de 4 em 5 dá injetora.'),
 ('4','D','Em [6, 8] f desce de 6 a 0: bijetora em [0, 6].'),
 ('5','C','Reta ligando as pontas, subindo ou descendo: a = ±2.'),
 ('6','A','Sobram 1, 2, 4; f(2) = 4, f(4) = 2, f(5) = 1.'),
 ('7','B','4³ − 4·3·2 = 64 − 24 = 40.'),
 ('8','A','Começo do 2º pedaço (2 + k) contra o fim do 1º (4).'),
 ('9','C','Pares ← n ≥ 0, ímpares ← n &lt; 0: f é bijeção.'),
]

SCRIPT = r'''
(function(){const s=document.getElementById('g8');if(!s)return;
  const o={xmin:-3,xmax:4,ymin:-1,ymax:10,ticks:[[1,'1']],yticks:[[4,'4']]};
  const g=plot(s,o,[{f:x=>x+3,cor:'#1d4f91',de:-3,ate:1,rot:[-2.6,1.6,'x + 3']},{f:x=>2*x+2,cor:'#a67c1f',de:1,ate:4,rot:[2.6,8.8,'2x + 2']}],[[1,4,'(1, 4)','#1f7a4d']]);
  el('text',{x:g.X(-2.8),y:g.Y(8.8),'font-size':12,'font-weight':700,fill:'#1f7a4d'},s,'k = 2: emenda certinha');
})();
'''
