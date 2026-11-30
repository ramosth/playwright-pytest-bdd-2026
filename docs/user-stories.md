<!--
Objetivo: histórias (US) e critérios de aceite (CA) com id, a ponte entre os requisitos e os .feature.
Atualizar quando: um requisito mudar ou um critério for criado ou alterado. Sempre ANTES de mexer no .feature.
-->

# User stories: Sauce Demo (núcleo)

Histórias e critérios de aceite a partir do [docs/requisitos.md](requisitos.md).
Cada critério (CA) aponta para as regras (RN/OBS) que ele cobre e vira um ou mais cenários no `.feature`.

Convenções:
- ID do critério: `USxx-CAyy`. O nome do cenário no `.feature` começa com esse ID (rastreabilidade direta).
- **Dados centralizados:** produtos em `data/produtos.yaml` e usuários/compradores em `data/usuarios.yaml`. Os cenários citam só a **chave** (BACKPACK, STANDARD, PADRAO...); o código busca nome, preço, descrição, senha etc. nesses arquivos. Se um dado mudar, muda num lugar só.
- Usuário padrão: STANDARD (`standard_user`), salvo quando o critério diz outro.
- Comprador padrão: PADRAO (Maria Silva, CEP 20000-000).
- Ficam literais no cenário só os **valores digitados de propósito** para testar erro (ex.: senha errada, campo em branco).
- **Falha esperada**: o critério descreve o comportamento CORRETO; o defeito conhecido do site faz o teste falhar (no pytest, `xfail`).

## Visão geral

| Épico | História | Feature planejada | Tag |
|---|---|---|---|
| Acesso | US01 Login | `login/login.feature` | `@login` |
| Catálogo | US02 Lista de produtos | `produtos/lista.feature` | `@produtos` |
| Catálogo | US03 Ordenação | `produtos/ordenacao.feature` | `@produtos` |
| Catálogo | US04 Detalhes do produto | `produtos/detalhes.feature` | `@produtos` |
| Carrinho | US05 Adicionar ao carrinho | `carrinho/adicionar.feature` | `@carrinho` |
| Carrinho | US06 Remover do carrinho | `carrinho/remover.feature` | `@carrinho` |
| Carrinho | US07 Persistência do carrinho | `carrinho/persistencia.feature` | `@carrinho` |
| Checkout | US08 Dados do comprador | `checkout/dados.feature` | `@checkout` |
| Checkout | US09 Resumo do pedido | `checkout/resumo.feature` | `@checkout` |
| Checkout | US10 Concluir a compra | `checkout/concluir.feature` | `@checkout` |
| Checkout | US11 Desistir da compra | `checkout/desistir.feature` | `@checkout` |
| Checkout | US12 Recibo em PDF | `checkout/recibo.feature` | `@checkout` |

---

## Épico: Acesso

### US01 - Login

> **Como** cliente da Swag Labs
> **Quero** entrar com o meu usuário e senha
> **Para** acessar o catálogo e fazer minhas compras

| CA | Critério | Regras |
|---|---|---|
| US01-CA01 | Com `standard_user`, o login leva à lista de produtos. | RN-LOG-01 |
| US01-CA02 | Com `problem_user`, `performance_glitch_user`, `error_user` e `visual_user`, o login também leva à lista de produtos (um cenário por usuário). | RN-LOG-01 |
| US01-CA03 | Com `locked_out_user`, aparece "Epic sadface: Sorry, this user has been locked out." e continuo na página de login. | RN-LOG-02, RN-LOG-07 |
| US01-CA04 | Com usuário e senha em branco, aparece "Epic sadface: Username is required". | RN-LOG-03, RN-LOG-07 |
| US01-CA05 | Só com a senha preenchida, aparece "Epic sadface: Username is required". | RN-LOG-03, RN-LOG-07 |
| US01-CA06 | Só com o usuário preenchido, aparece "Epic sadface: Password is required". | RN-LOG-04, RN-LOG-07 |
| US01-CA07 | Com a senha errada (`senha_errada`), aparece "Epic sadface: Username and password do not match any user in this service". | RN-LOG-05, RN-LOG-07 |
| US01-CA08 | Com usuário inexistente (`user1` / `pass1`), aparece a mesma mensagem do CA07. | RN-LOG-05, RN-LOG-07 |
| US01-CA09 | Com `STANDARD_USER` (maiúsculas), aparece a mesma mensagem do CA07. | RN-LOG-06, RN-LOG-07 |
| US01-CA10 | Com `performance_glitch_user`, o login termina em até 10 segundos, e o tempo medido fica registrado no relatório. | OBS-04 (introdução a performance) |

---

## Épico: Catálogo

### US02 - Lista de produtos

> **Como** cliente
> **Quero** ver todos os produtos com as informações principais
> **Para** escolher o que comprar

| CA | Critério | Regras |
|---|---|---|
| US02-CA01 | A lista mostra todos os produtos do catálogo (`data/produtos.yaml`), cada um com nome, descrição e preço iguais aos do catálogo e o botão "Add to cart". | RN-PRD-01 |
| US02-CA02 | Ao entrar, a ordenação selecionada é "Name (A to Z)". | RN-PRD-02 |

### US03 - Ordenação

> **Como** cliente
> **Quero** ordenar os produtos por nome ou por preço
> **Para** encontrar mais rápido o que procuro

Ordens esperadas:
- **Name (A to Z):** Sauce Labs Backpack, Sauce Labs Bike Light, Sauce Labs Bolt T-Shirt, Sauce Labs Fleece Jacket, Sauce Labs Onesie, Test.allTheThings() T-Shirt (Red)
- **Name (Z to A):** a mesma lista ao contrário
- **Price (low to high):** 7.99, 9.99, 15.99, 15.99, 29.99, 49.99
- **Price (high to low):** 49.99, 29.99, 15.99, 15.99, 9.99, 7.99

Dois jeitos de conferir a ordem:
- **CA01, ordem fixa:** a ordem esperada fica escrita no cenário (pelas chaves do catálogo). É o exemplo de base.
- **CA02 a CA04, ordem calculada:** o teste guarda a lista **antes** de ordenar, ordena uma **cópia** dela em Python e compara com a lista que o site mostra **depois**. Funciona com qualquer quantidade de produtos, sem precisar atualizar o cenário quando o catálogo mudar.

Os dois produtos de 15.99 podem aparecer em qualquer ordem entre si; por isso a ordenação por preço é conferida pelos **preços**, não pelos nomes.

| CA | Critério | Regras |
|---|---|---|
| US03-CA01 | Ao entrar, os produtos estão em "Name (A to Z)". | RN-PRD-02 |
| US03-CA02 | Ao escolher "Name (Z to A)", a opção fica selecionada, nenhum alerta aparece e a lista fica de Z a A. | RN-PRD-03, RN-PRD-04 |
| US03-CA03 | Ao escolher "Price (low to high)", a opção fica selecionada, nenhum alerta aparece e os preços ficam do menor para o maior. | RN-PRD-03, RN-PRD-04 |
| US03-CA04 | Ao escolher "Price (high to low)", a opção fica selecionada, nenhum alerta aparece e os preços ficam do maior para o menor. | RN-PRD-03, RN-PRD-04 |

Cada CA roda com os 5 usuários que conseguem entrar. Resultado esperado por usuário:

| Usuário | CA01 (A-Z) | CA02 (Z-A) | CA03 (preço ↑) | CA04 (preço ↓) |
|---|---|---|---|---|
| `standard_user` | passa | passa | passa | passa |
| `performance_glitch_user` | passa | passa | passa | passa |
| `problem_user` | passa | falha esperada (OBS-01) | falha esperada (OBS-01) | falha esperada (OBS-01) |
| `error_user` | passa | falha esperada (OBS-02) | falha esperada (OBS-02) | falha esperada (OBS-02) |
| `visual_user` | passa | passa | falha esperada (OBS-03) | falha esperada (OBS-03) |

### US04 - Detalhes do produto

> **Como** cliente
> **Quero** ver os detalhes de um produto e comprá-lo por lá
> **Para** decidir a compra com todas as informações

| CA | Critério | Regras |
|---|---|---|
| US04-CA01 | Ao abrir cada um dos 6 produtos, a URL tem o id do produto e a página mostra o mesmo nome, descrição e preço do catálogo, mais a imagem (um cenário por produto). | RN-PRD-05, RN-PRD-06 |
| US04-CA02 | Na página de detalhes do BACKPACK, "Add to cart" troca o botão para "Remove" e o contador vai para 1; "Remove" volta o botão e o contador some. | RN-PRD-07, RN-CAR-02 |
| US04-CA03 | "Back to products" volta para a lista de produtos. | RN-PRD-08 |

---

## Épico: Carrinho

### US05 - Adicionar ao carrinho

> **Como** cliente
> **Quero** adicionar produtos ao carrinho
> **Para** comprar vários itens de uma vez

| CA | Critério | Regras |
|---|---|---|
| US05-CA01 | Ao adicionar o BACKPACK, o botão dele vira "Remove", o contador mostra 1 e o carrinho lista o BACKPACK com nome, descrição e preço. | RN-CAR-01, RN-CAR-02, RN-CAR-05 |
| US05-CA02 | Ao adicionar BACKPACK e BIKE_LIGHT, o contador mostra 2 e o carrinho lista os dois. | RN-CAR-01, RN-CAR-02, RN-CAR-05 |
| US05-CA03 | Ao adicionar todos os produtos do catálogo, o contador mostra a quantidade de produtos do catálogo e o carrinho lista todos. | RN-CAR-01, RN-CAR-02, RN-CAR-03 |
| US05-CA04 | No carrinho, cada produto aparece com quantidade 1. | RN-CAR-03 |

### US06 - Remover do carrinho

> **Como** cliente
> **Quero** remover produtos do carrinho
> **Para** comprar só o que eu realmente quero

| CA | Critério | Regras |
|---|---|---|
| US06-CA01 | Com BACKPACK, BIKE_LIGHT e FLEECE_JACKET no carrinho, remover o BACKPACK pela lista deixa o contador em 2, o botão dele volta a "Add to cart" e o carrinho lista só os outros dois. | RN-CAR-04 |
| US06-CA02 | Com BACKPACK e BIKE_LIGHT no carrinho, remover o BACKPACK pela página do carrinho deixa só o BIKE_LIGHT e o contador em 1. | RN-CAR-04 |
| US06-CA03 | Removendo todos pela página do carrinho, o carrinho fica vazio e o contador some. | RN-CAR-02, RN-CAR-04 |
| US06-CA04 | "Continue Shopping" volta para a lista, mantendo o carrinho. | RN-CAR-06 |

### US07 - Persistência do carrinho

> **Como** cliente
> **Quero** que o carrinho continue com os meus produtos
> **Para** não perder o que escolhi

Situação inicial de todos os CAs: BACKPACK e BIKE_LIGHT no carrinho.

| CA | Critério | Regras |
|---|---|---|
| US07-CA01 | Depois de abrir os detalhes do ONESIE e voltar, o contador continua em 2 e os dois continuam marcados como adicionados. | RN-CAR-07 |
| US07-CA02 | Depois de recarregar a página, o contador continua em 2 e os dois continuam marcados. | RN-CAR-07 |
| US07-CA03 | Depois de logout e novo login com o mesmo usuário, o contador continua em 2 e o carrinho lista os dois. | RN-CAR-07 |
| US07-CA04 | O carrinho fica guardado no localStorage do navegador, com os ids dos dois produtos (vindos do catálogo). | RN-CAR-07 (ambiente) |

---

## Épico: Checkout

### US08 - Dados do comprador

> **Como** cliente
> **Quero** informar meus dados para a entrega
> **Para** seguir com a compra

Situação inicial: BACKPACK no carrinho e tela de dados aberta.

| CA | Critério | Regras |
|---|---|---|
| US08-CA01 | Com nome, sobrenome e CEP preenchidos, "Continue" abre o resumo do pedido. | RN-CHK-01, RN-CHK-05 |
| US08-CA02 | Sem o nome: "Error: First Name is required". | RN-CHK-02, RN-CHK-03 |
| US08-CA03 | Sem o sobrenome: "Error: Last Name is required". | RN-CHK-02, RN-CHK-03 |
| US08-CA04 | Sem o CEP: "Error: Postal Code is required". | RN-CHK-02, RN-CHK-03 |
| US08-CA05 | Com tudo em branco: "Error: First Name is required". | RN-CHK-02, RN-CHK-03 |

Em todos os casos de erro, continuo na tela de dados.

### US09 - Resumo do pedido

> **Como** cliente
> **Quero** ver o valor dos itens, a taxa e o total antes de concluir
> **Para** saber exatamente quanto vou pagar

| CA | Produtos | Item total | Tax | Total | Regras |
|---|---|---|---|---|---|
| US09-CA01 | ONESIE (o mais barato) | $7.99 | $0.64 | $8.63 | RN-CHK-05 a 08 |
| US09-CA02 | FLEECE_JACKET (o mais caro) | $49.99 | $4.00 | $53.99 | RN-CHK-05 a 08 |
| US09-CA03 | BACKPACK + BIKE_LIGHT | $39.98 | $3.20 | $43.18 | RN-CHK-05 a 08 |
| US09-CA04 | BOLT_T_SHIRT + RED_T_SHIRT + ONESIE | $39.97 | $3.20 | $43.17 | RN-CHK-05 a 08 |
| US09-CA05 | Todos os produtos do catálogo | $129.94 | $10.40 | $140.34 | RN-CHK-05 a 08 |

Em todos: o resumo lista os mesmos produtos do carrinho.

Os valores esperados são **calculados pelo teste** a partir dos preços do catálogo, pelas regras RN-CHK-06 a 08. Os valores da tabela são a referência para o catálogo atual (e servem para conferir o cálculo).

### US10 - Concluir a compra

> **Como** cliente
> **Quero** concluir o pedido
> **Para** receber os produtos que escolhi

| CA | Critério | Regras |
|---|---|---|
| US10-CA01 | "Finish" no resumo mostra "Thank you for your order!". | RN-CHK-10 |
| US10-CA02 | Depois de concluir, o contador do carrinho some e o carrinho fica vazio. | RN-CHK-11 |
| US10-CA03 | "Back Home" volta para a lista de produtos. | RN-CHK-12 |

### US11 - Desistir da compra

> **Como** cliente
> **Quero** poder voltar atrás durante a compra
> **Para** revisar o pedido sem perder os produtos

Situação inicial: BACKPACK e BIKE_LIGHT no carrinho.

| CA | Critério | Regras |
|---|---|---|
| US11-CA01 | "Cancel" na tela de dados volta para o carrinho, com os dois produtos. | RN-CHK-04 |
| US11-CA02 | "Cancel" no resumo volta para a lista de produtos, com o contador em 2. | RN-CHK-09 |

### US12 - Recibo em PDF

> **Como** cliente
> **Quero** baixar o recibo do meu pedido
> **Para** guardar o comprovante da compra

Em todos os CAs: compra concluída com os dados do comprador padrão; depois, "Generate PDF order".

| CA | Produtos | Item total | Tax | Total |
|---|---|---|---|---|
| US12-CA01 | ONESIE | $7.99 | $0.64 | $8.63 |
| US12-CA02 | BACKPACK + BIKE_LIGHT | $39.98 | $3.20 | $43.18 |
| US12-CA03 | Todos os produtos do catálogo | $129.94 | $10.40 | $140.34 |

Como na US09, os totais esperados são calculados a partir do catálogo; a tabela é a referência.

Em cada CA, o recibo deve ter:
- nome do arquivo `swag-labs-order-AAAA-MM-DD_HH-MM-SS.pdf` com a hora do pedido em UTC (RN-CHK-14);
- os textos fixos (RN-CHK-15);
- nome e CEP do comprador PADRAO, cada produto com o preço do catálogo e os totais calculados (RN-CHK-16);
- a data do pedido no horário local, em inglês (RN-CHK-17).

---

## Fora destas histórias

- OBS-05 (lista vazia ao clicar no ícone do carrinho estando nele): registrado no requisitos.md, sem teste.
- Funcionalidades fora do escopo: ver a seção 7 do requisitos.md.
