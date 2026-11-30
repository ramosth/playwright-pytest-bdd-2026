# language: pt
# Objetivo: cenários da US11 (Desistir da compra), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US11 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@checkout
Funcionalidade: Desistir da compra
  Como cliente da Swag Labs
  Quero poder voltar atrás durante a compra
  Para revisar o pedido sem perder os produtos

  # Cancel na tela de dados -> volta ao carrinho | Cancel no resumo -> volta à lista de produtos

  Contexto:
    Dado que estou logado com o usuário STANDARD
    E que adicionei ao carrinho os produtos BACKPACK, BIKE_LIGHT

  Cenário: US11-CA01 - Cancel na tela de dados volta ao carrinho
    Quando sigo para o checkout
    E clico em "Cancel"
    Então devo estar na página do carrinho
    E o carrinho deve conter os produtos BACKPACK, BIKE_LIGHT

  Cenário: US11-CA02 - Cancel no resumo volta para a lista de produtos
    Quando sigo para o checkout
    E preencho os dados do comprador PADRAO
    E clico em "Continue"
    E clico em "Cancel"
    Então devo ver a lista de produtos
    E o contador do carrinho deve ser 2
