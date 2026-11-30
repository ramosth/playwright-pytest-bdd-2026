# language: pt
# Objetivo: cenários da US07 (Persistência do carrinho), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US07 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@carrinho
Funcionalidade: Persistência do carrinho
  Como cliente da Swag Labs
  Quero que o carrinho continue com os meus produtos
  Para não perder o que escolhi

  # O Sauce Demo guarda o carrinho no navegador (localStorage); o logout só apaga a sessão.

  Contexto:
    Dado que estou logado com o usuário STANDARD
    E que adicionei ao carrinho os produtos BACKPACK, BIKE_LIGHT

  Cenário: US07-CA01 - Carrinho mantido ao navegar entre páginas
    Quando abro os detalhes do produto ONESIE
    E clico em "Back to products"
    Então o contador do carrinho deve ser 2
    E o botão do produto BACKPACK na lista deve ser "Remove"
    E o botão do produto BIKE_LIGHT na lista deve ser "Remove"

  Cenário: US07-CA02 - Carrinho mantido ao recarregar a página
    Quando recarrego a página
    Então o contador do carrinho deve ser 2
    E o botão do produto BACKPACK na lista deve ser "Remove"
    E o botão do produto BIKE_LIGHT na lista deve ser "Remove"

  Cenário: US07-CA03 - Carrinho mantido após logout e login
    Quando faço logout
    E faço login com o usuário STANDARD
    Então devo ver a lista de produtos
    E o contador do carrinho deve ser 2
    Quando abro o carrinho
    Então o carrinho deve conter os produtos BACKPACK, BIKE_LIGHT

  Cenário: US07-CA04 - Carrinho guardado no localStorage do navegador
    Então o localStorage deve guardar o carrinho com os produtos BACKPACK, BIKE_LIGHT
