# Gabaritos comentados · Matemática

Site com os gabaritos interativos das listas de Matemática, uma aba por matéria.

**Acesse:** https://bobeda12.github.io/gabaritos/

## O que cada lista tem
- Responda tocando na alternativa: a página corrige na hora e soma no placar.
- As respostas ficam salvas no aparelho (dá para fechar e continuar depois); a aba Início mostra o progresso de cada matéria.
- **💡 Ver só a dica:** mostra a ideia central e um exemplo menor, sem entregar a conta.
- Gabarito com passo a passo, onde a galera erra e bizu.
- Funciona em celular, tablet e computador, com tema claro e escuro.
- Na impressão (Ctrl+P), todos os gabaritos saem abertos.

## Estrutura
```
index.html               aba Início (cards das matérias)
assets/menu.js           barra de abas + lista de matérias
assets/logo.png          logo da mentoria
assets/favicon.png       ícone da aba
pg-aprofundamento/       Progressão Geométrica – Aprofundamento
```

## Adicionar uma matéria
1. Crie a pasta (ex.: `pa/`) com o `index.html` da lista.
2. No `<body>` da página, logo no começo: `<script src="../assets/menu.js"></script>`.
3. Acrescente a matéria em `tools/materias.json` e rode `python tools/menu.py` (ou use `tools/add.py`). A aba, o card e o item no painel **☰ Matérias** aparecem sozinhos. O campo `grupo` define em qual seção do painel ela entra; `libera` (opcional) bloqueia a página até a data.
