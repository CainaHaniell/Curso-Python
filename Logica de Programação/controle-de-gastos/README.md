# 💰 Controle de Gastos no Terminal

Programa em **Python** que roda no terminal e permite registrar, consultar e analisar gastos pessoais.

> **Status:** 🚧 Em desenvolvimento
> **Nível:** Iniciante
> **Prazo estimado:** 7 dias

---

## 📌 1. Contexto

Pessoas que não anotam seus gastos têm dificuldade de saber para onde o dinheiro está indo. Este projeto entrega uma ferramenta simples, de linha de comando, que resolve esse problema: o usuário registra cada gasto e consulta resumos quando quiser.

Este projeto também é a **base para estudos futuros em Engenharia de Dados**: ele trabalha com coleta, validação, organização e resumo de dados, que são os mesmos passos de um pipeline de dados em pequena escala.

## 🎯 2. Objetivos

**Do produto**
- Registrar gastos com descrição, valor e categoria.
- Consultar, remover e filtrar gastos.
- Gerar um resumo financeiro.

**De aprendizado**
- Praticar todas as estruturas de repetição (`while`, `for`, `break`, `continue`, `else` em laços).
- Praticar condicionais, listas, tuplas, `enumerate` e `try/except`.
- Aprender a **validar entradas do usuário**.
- Publicar um projeto completo no GitHub.

## 🚫 3. Fora do escopo (nesta versão)

- Salvar dados em arquivo ou banco (os dados somem ao fechar o programa).
- Interface gráfica.
- Funções, dicionários, classes ou módulos (conteúdo ainda não estudado).

> Estes itens ficam para a **versão 2** (ver seção 10).

---

## 🗂️ 4. Estrutura de dados

Os dados ficam em **três listas paralelas**: o mesmo índice nas três listas descreve o mesmo gasto.

| Lista | Conteúdo | Exemplo (índice 0) |
|---|---|---|
| `descricoes` | texto do gasto | `"Mercado"` |
| `valores` | valor em reais (`float`) | `50.0` |
| `categorias` | categoria escolhida | `"Alimentação"` |

Categorias válidas, guardadas em uma **tupla** (não pode ser alterada durante a execução):

`("Alimentação", "Transporte", "Lazer", "Outros")`

---

## 🧭 5. Requisitos funcionais

### RF01 — Menu principal
- O programa exibe um menu e repete até o usuário escolher sair.
- Opções:

```
===== CONTROLE DE GASTOS =====
1 - Adicionar gasto
2 - Listar gastos
3 - Remover gasto
4 - Ver resumo
5 - Filtrar por categoria
0 - Sair
```

- Opção inválida: exibe aviso e volta ao menu, sem erro.

### RF02 — Adicionar gasto
- Pede **descrição**, **valor** e **categoria**.
- **Descrição:** não pode ficar vazia.
- **Valor:** deve ser número maior que zero. Se o usuário digitar letras ou valor inválido, o programa avisa e pede de novo (não pode quebrar).
- **Categoria:** o usuário escolhe uma das categorias válidas. Escolha inválida: pede de novo.
- Ao final, confirma: `Gasto adicionado com sucesso!`

### RF03 — Listar gastos
- Mostra todos os gastos **numerados a partir de 1**.
- Formato:

```
1 - Mercado - R$ 50.00 - Alimentação
2 - Ônibus - R$ 4.50 - Transporte
```

- Se não houver gastos: `Nenhum gasto cadastrado.`

### RF04 — Remover gasto
- Mostra a lista e pede o **número** do gasto a remover.
- Remove o gasto das **três listas** (elas não podem ficar com tamanhos diferentes).
- Número inexistente ou texto no lugar de número: avisa e não quebra.
- Se não houver gastos, avisa e volta ao menu.

### RF05 — Resumo
Exibe:
- **Total** gasto
- **Média** por gasto
- **Maior gasto** (descrição e valor)
- **Total por categoria** (todas as categorias, mesmo as com R$ 0.00)

Exemplo:

```
----- RESUMO -----
Total: R$ 54.50
Média: R$ 27.25
Maior gasto: Mercado (R$ 50.00)

Por categoria:
Alimentação: R$ 50.00
Transporte: R$ 4.50
Lazer: R$ 0.00
Outros: R$ 0.00
```

- Sem gastos: `Nenhum gasto cadastrado.` (e não pode dar erro de divisão por zero).

### RF06 — Filtrar por categoria
- Pede uma categoria válida e lista apenas os gastos dela, no mesmo formato do RF03.
- Se nenhum gasto for encontrado, exibe aviso.

---

## 📏 6. Regras de negócio e requisitos não funcionais

- **RN01:** valores sempre positivos.
- **RN02:** as três listas devem ter sempre o mesmo tamanho.
- **RN03:** valores exibidos com **2 casas decimais**.
- **RNF01:** o programa **nunca pode encerrar com erro** por causa de uma entrada do usuário.
- **RNF02:** código legível, com nomes de variáveis claros e comentários onde necessário.
- **RNF03:** feito apenas com o conteúdo do curso até o momento.

---

## ✅ 7. Critérios de aceite

O projeto está pronto quando:

- [ ] Todas as opções do menu funcionam como descrito.
- [ ] Digitar letras onde se espera número não quebra o programa.
- [ ] Digitar uma opção de menu inexistente não quebra o programa.
- [ ] Remover/listar/resumir sem gastos não quebra o programa.
- [ ] Remover um gasto não desalinha as listas.
- [ ] O resumo mostra valores corretos (conferidos com uma calculadora).
- [ ] O README está completo e o projeto está no GitHub.

## 🧪 8. Casos de teste sugeridos

Tente "quebrar" seu próprio programa:

| # | Ação | Resultado esperado |
|---|---|---|
| 1 | Listar sem gastos | Aviso, sem erro |
| 2 | Adicionar valor `abc` | Aviso e pede novamente |
| 3 | Adicionar valor `-10` e `0` | Rejeita |
| 4 | Adicionar descrição vazia | Rejeita |
| 5 | Remover o gasto nº `99` | Aviso, sem erro |
| 6 | Remover o gasto nº `abc` | Aviso, sem erro |
| 7 | Resumo sem gastos | Aviso, sem erro |
| 8 | Filtrar categoria sem gastos | Aviso |
| 9 | Menu: digitar `7` ou `x` | Aviso e volta ao menu |
| 10 | Adicionar 3 gastos, remover o do meio, listar | Numeração e dados corretos |

---

## 📅 9. Plano de desenvolvimento (7 dias)

| Dia | Entrega |
|---|---|
| 1 | Esqueleto do menu com `while True` e `break` |
| 2 | Adicionar gasto, com validação |
| 3 | Listar e remover gastos |
| 4 | Resumo: total, média e maior gasto |
| 5 | Resumo por categoria e filtro |
| 6 | Testes (tabela da seção 8) e correções |
| 7 | README final e publicação no GitHub |

> 💡 Faça um **commit ao fim de cada dia**, com mensagem clara. O histórico mostra sua evolução.

## 🚀 10. Evoluções futuras (versão 2+)

Conforme o estudo avançar, o projeto pode crescer:

- Reorganizar o código em **funções**.
- Trocar as listas paralelas por **dicionários**.
- Salvar e carregar gastos em **arquivo CSV ou JSON**.
- Separar o código em **módulos**.
- Guardar os dados em **SQLite** (banco de dados).
- Gerar relatórios por mês.
- Escrever **testes automatizados**.

---

## ▶️ 11. Como executar

```bash
# 1. Clone o repositório
git clone <URL-DO-SEU-REPOSITORIO>

# 2. Entre na pasta
cd <NOME-DA-PASTA>

# 3. Execute (requer Python 3 instalado)
python main.py
```

## 🧠 12. O que aprendi

*(Preencha ao final do projeto, com suas palavras.)*

- Principais dificuldades:
- O que fiz para resolver:
- O que faria diferente:

## 👤 Autor

*(Seu nome, link do GitHub e do LinkedIn.)*
