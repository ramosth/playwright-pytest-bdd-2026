# language: pt
# Objetivo: cenários da US05 (Adicionar ao carrinho), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US05 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@carrinho
Funcionalidade: Adicionar produtos ao carrinho
  Como cliente da Swag Labs
  Quero adicionar produtos ao carrinho
  Para comprar vários itens de uma vez

  # Produtos citados pela chave de data/produtos.yaml, separados por vírgula.
  # "o carrinho deve conter os produtos ..." confere nome, descrição e preço de cada um pelo catálogo.

  Contexto:
    Dado que estou logado com o usuário STANDARD

  Cenário: US05-CA01 - Adicionar um produto
    Quando adiciono ao carrinho os produtos BACKPACK
    Então o botão do produto BACKPACK na lista deve ser "Remove"
    E o contador do carrinho deve ser 1
    Quando abro o carrinho
    Então o carrinho deve conter os produtos BACKPACK

  Cenário: US05-CA02 - Adicionar dois produtos
    Quando adiciono ao carrinho os produtos BACKPACK, BIKE_LIGHT
    Então o contador do carrinho deve ser 2
    Quando abro o carrinho
    Então o carrinho deve conter os produtos BACKPACK, BIKE_LIGHT

  Cenário: US05-CA03 - Adicionar todos os produtos
    Quando adiciono ao carrinho todos os produtos do catálogo
    Então o contador do carrinho deve ser igual à quantidade de produtos do catálogo
    Quando abro o carrinho
    Então o carrinho deve conter todos os produtos do catálogo

  Cenário: US05-CA04 - Cada produto entra com quantidade 1
    Quando adiciono ao carrinho os produtos BACKPACK, BIKE_LIGHT
    E abro o carrinho
    Então cada produto do carrinho deve ter quantidade 1
