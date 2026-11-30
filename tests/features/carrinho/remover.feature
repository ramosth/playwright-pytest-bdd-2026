# language: pt
# Objetivo: cenários da US06 (Remover do carrinho), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US06 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@carrinho
Funcionalidade: Remover produtos do carrinho
  Como cliente da Swag Labs
  Quero remover produtos do carrinho
  Para comprar só o que eu realmente quero

  Contexto:
    Dado que estou logado com o usuário STANDARD

  Cenário: US06-CA01 - Remover pela lista de produtos
    Dado que adicionei ao carrinho os produtos BACKPACK, BIKE_LIGHT, FLEECE_JACKET
    Quando removo o produto BACKPACK pela lista de produtos
    Então o contador do carrinho deve ser 2
    E o botão do produto BACKPACK na lista deve ser "Add to cart"
    Quando abro o carrinho
    Então o carrinho deve conter os produtos BIKE_LIGHT, FLEECE_JACKET

  Cenário: US06-CA02 - Remover pela página do carrinho
    Dado que adicionei ao carrinho os produtos BACKPACK, BIKE_LIGHT
    Quando abro o carrinho
    E removo o produto BACKPACK pela página do carrinho
    Então o carrinho deve conter os produtos BIKE_LIGHT
    E o contador do carrinho deve ser 1

  Cenário: US06-CA03 - Remover todos os produtos
    Dado que adicionei ao carrinho os produtos BACKPACK, BIKE_LIGHT
    Quando abro o carrinho
    E removo o produto BACKPACK pela página do carrinho
    E removo o produto BIKE_LIGHT pela página do carrinho
    Então o carrinho deve estar vazio
    E o contador do carrinho não deve aparecer

  Cenário: US06-CA04 - Continue Shopping mantém o carrinho
    Dado que adicionei ao carrinho os produtos BACKPACK, BIKE_LIGHT
    Quando abro o carrinho
    E clico em "Continue Shopping"
    Então devo ver a lista de produtos
    E o contador do carrinho deve ser 2
