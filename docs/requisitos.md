<!--
Objetivo: regras de negócio do Sauce Demo (RN e OBS) que os testes cobrem.
Atualizar quando: o comportamento do site mudar ou o escopo aumentar. É o PRIMEIRO arquivo a mudar:
  depois vêm user-stories.md, o .feature e o código.
-->

# Requisitos: Sauce Demo (núcleo)

Levantamento das regras de negócio do Sauce Demo usadas neste projeto.
Base: o comportamento já validado nos projetos Java (Selenium + Cucumber) e os dados do catálogo.

## 1. Ambiente

| Item | Valor |
|---|---|
| Site | https://www.saucedemo.com |
| Senha de todos os usuários | `secret_sauce` |
| Moeda | dólar (`$`), 2 casas decimais |
| Onde o carrinho fica guardado | no navegador (localStorage); o logout só apaga a sessão |

### Usuários de teste

| Usuário | Comportamento |
|---|---|
| `standard_user` | funciona normalmente (usuário de referência) |
| `locked_out_user` | bloqueado: não consegue entrar |
| `problem_user` | entra, mas tem defeitos de propósito (ordenação, detalhes, carrinho) |
| `performance_glitch_user` | entra com lentidão; o resto funciona |
| `error_user` | entra, mas algumas ações dão erro (ordenação abre alerta) |
| `visual_user` | entra, mas os preços exibidos na lista são aleatórios |

### Catálogo (6 produtos)

| Chave | Nome | id na URL | Preço |
|---|---|---|---|
| BACKPACK | Sauce Labs Backpack | 4 | 29.99 |
| BIKE_LIGHT | Sauce Labs Bike Light | 0 | 9.99 |
| BOLT_T_SHIRT | Sauce Labs Bolt T-Shirt | 1 | 15.99 |
| FLEECE_JACKET | Sauce Labs Fleece Jacket | 5 | 49.99 |
| ONESIE | Sauce Labs Onesie | 2 | 7.99 |
| RED_T_SHIRT | Test.allTheThings() T-Shirt (Red) | 3 | 15.99 |

O mais barato é o ONESIE (7.99) e o mais caro, o FLEECE_JACKET (49.99). BOLT_T_SHIRT e RED_T_SHIRT têm o mesmo preço.
As descrições completas entram no código como dado fixo (etapa 5).

## 2. Login

| ID | Regra |
|---|---|
| RN-LOG-01 | Usuário e senha válidos levam à lista de produtos (`/inventory.html`). |
| RN-LOG-02 | `locked_out_user` não entra: "Epic sadface: Sorry, this user has been locked out." |
| RN-LOG-03 | Usuário em branco: "Epic sadface: Username is required" (vale também com os dois campos em branco). |
| RN-LOG-04 | Senha em branco: "Epic sadface: Password is required". |
| RN-LOG-05 | Usuário inexistente ou senha errada: "Epic sadface: Username and password do not match any user in this service". |
| RN-LOG-06 | O usuário diferencia maiúsculas de minúsculas (`STANDARD_USER` cai na RN-LOG-05). |
| RN-LOG-07 | Em qualquer erro, a pessoa continua na página de login. |

## 3. Produtos

### Lista e ordenação

| ID | Regra |
|---|---|
| RN-PRD-01 | A lista mostra os 6 produtos, cada um com nome, descrição, preço e botão "Add to cart". |
| RN-PRD-02 | A ordenação padrão é "Name (A to Z)". |
| RN-PRD-03 | Opções de ordenação: "Name (A to Z)", "Name (Z to A)", "Price (low to high)", "Price (high to low)". |
| RN-PRD-04 | Depois de ordenar, a opção escolhida fica selecionada e a lista segue a ordem pedida. |

### Detalhes

| ID | Regra |
|---|---|
| RN-PRD-05 | Clicar no nome do produto abre a página de detalhes (`/inventory-item.html?id=<id>`). |
| RN-PRD-06 | A página de detalhes mostra o mesmo nome, descrição e preço da lista, mais a imagem. |
| RN-PRD-07 | Dá para adicionar e remover o produto pela página de detalhes (o botão alterna entre "Add to cart" e "Remove"). |
| RN-PRD-08 | "Back to products" volta para a lista. |

## 4. Carrinho

| ID | Regra |
|---|---|
| RN-CAR-01 | Adicionar um produto muda o botão para "Remove" e soma 1 no contador do ícone do carrinho. |
| RN-CAR-02 | O contador mostra a quantidade de produtos; com o carrinho vazio, o contador não aparece. |
| RN-CAR-03 | Cada produto entra no carrinho uma vez só (não existe quantidade maior que 1). |
| RN-CAR-04 | Dá para remover pela lista de produtos ou pela página do carrinho. |
| RN-CAR-05 | A página do carrinho lista os produtos com nome, descrição e preço. |
| RN-CAR-06 | "Continue Shopping" volta para a lista, mantendo o carrinho. |
| RN-CAR-07 | O carrinho continua igual ao navegar entre páginas, ao recarregar a página e depois de logout e login. |

## 5. Checkout

### Dados do comprador

| ID | Regra |
|---|---|
| RN-CHK-01 | "Checkout" no carrinho abre a tela de dados (`/checkout-step-one.html`) com nome, sobrenome e CEP. |
| RN-CHK-02 | Os três campos são obrigatórios; o erro aparece na ordem dos campos: "Error: First Name is required", "Error: Last Name is required", "Error: Postal Code is required". Com tudo em branco, aparece só o do nome. |
| RN-CHK-03 | Com erro, a pessoa continua na tela de dados. |
| RN-CHK-04 | "Cancel" na tela de dados volta para o carrinho, sem perder os produtos. |

### Resumo do pedido

| ID | Regra |
|---|---|
| RN-CHK-05 | "Continue" com os dados válidos abre o resumo (`/checkout-step-two.html`) com os produtos do carrinho. |
| RN-CHK-06 | Item total = soma dos preços dos produtos. |
| RN-CHK-07 | Tax = 8% do item total, arredondada para 2 casas. |
| RN-CHK-08 | Total = item total + tax. |
| RN-CHK-09 | "Cancel" no resumo volta para a lista de produtos, sem perder o carrinho. |

Valores de referência (calculados pelas regras e já conferidos no site):

| Produtos | Item total | Tax | Total |
|---|---|---|---|
| ONESIE (o mais barato) | 7.99 | 0.64 | 8.63 |
| FLEECE_JACKET (o mais caro) | 49.99 | 4.00 | 53.99 |
| BACKPACK + BIKE_LIGHT | 39.98 | 3.20 | 43.18 |
| BOLT_T_SHIRT + RED_T_SHIRT + ONESIE | 39.97 | 3.20 | 43.17 |
| Os 6 produtos | 129.94 | 10.40 | 140.34 |

### Conclusão

| ID | Regra |
|---|---|
| RN-CHK-10 | "Finish" conclui o pedido e mostra "Thank you for your order!" (`/checkout-complete.html`). |
| RN-CHK-11 | Depois de concluir, o carrinho fica vazio. |
| RN-CHK-12 | "Back Home" volta para a lista de produtos. |

### Recibo em PDF

| ID | Regra |
|---|---|
| RN-CHK-13 | Na tela de pedido concluído, o botão "Generate PDF order" baixa o recibo do pedido. |
| RN-CHK-14 | Nome do arquivo: `swag-labs-order-AAAA-MM-DD_HH-MM-SS.pdf`, com a data e a hora do pedido em **UTC**. |
| RN-CHK-15 | O PDF traz os textos fixos: "Swag Labs", "Order Receipt", "ORDER DETAILS", "Order Date", "SHIP TO", "ITEMS", "DESCRIPTION", "PRICE" e "Thank you for your order! It has been dispatched, and will arrive just as fast as the pony can get there." |
| RN-CHK-16 | O PDF traz o comprador (nome e sobrenome), o CEP, cada produto com o preço e os mesmos item total, tax e total do resumo. |
| RN-CHK-17 | A data dentro do PDF está no **horário local**, em inglês (ex.: "October 15, 2026 at 6:52 PM"). |

## 6. Defeitos e observações

| ID | Descrição | Como entra na automação |
|---|---|---|
| OBS-01 | `problem_user`: a ordenação não muda a lista. | falha esperada |
| OBS-02 | `error_user`: ordenar abre um alerta de erro e não ordena. | falha esperada |
| OBS-03 | `visual_user`: os preços da lista são aleatórios (quebra a ordenação por preço). | falha esperada |
| OBS-04 | `performance_glitch_user`: o login demora alguns segundos. | passa (o Playwright espera sozinho) |
| OBS-05 | Depois de remover um item na página do carrinho, clicar no ícone do carrinho estando nela mostra a lista vazia (o contador está certo). | registrado; os testes não clicam no ícone estando no carrinho |

## 7. Escopo

**Dentro (núcleo):** login, lista, ordenação, detalhes, carrinho e checkout (dados, resumo, conclusão, cancelamentos e recibo em PDF).

**Decisões sobre os usuários (confirmadas em 27/11/2026):**
- Login: todos os 6 usuários.
- Ordenação: todos os usuários; os defeitos OBS-01 a OBS-03 entram como **falha esperada** (no pytest, isso se chama `xfail`).
- Demais funcionalidades: só `standard_user`.

**Fora:** menu lateral (logout entra só como passo da persistência do carrinho), Reset App State, About, rodapé, Dynamic Catalog e testes visuais. Teste de carga **não** é feito no Sauce Demo (o site não é nosso); a medição de tempo do `performance_glitch_user` entra só como introdução a performance no front-end.
