# language: pt
# Objetivo: cenários da US10 (Concluir a compra), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US10 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@checkout
Funcionalidade: Concluir a compra
  Como cliente da Swag Labs
  Quero concluir o pedido
  Para receber os produtos que escolhi

  Contexto:
    Dado que estou logado com o usuário STANDARD
    E que adicionei ao carrinho os produtos BACKPACK
    E que estou no resumo do pedido

  Cenário: US10-CA01 - Finish conclui o pedido
    Quando clico em "Finish"
    Então devo ver a confirmação do pedido "Thank you for your order!"

  Cenário: US10-CA02 - Carrinho vazio depois de concluir
    Quando clico em "Finish"
    Então o contador do carrinho não deve aparecer
    Quando abro o carrinho
    Então o carrinho deve estar vazio

  Cenário: US10-CA03 - Back Home volta para a lista de produtos
    Quando clico em "Finish"
    E clico em "Back Home"
    Então devo ver a lista de produtos
