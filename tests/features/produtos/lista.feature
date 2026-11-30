# language: pt
# Objetivo: cenários da US02 (Lista de produtos), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US02 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@produtos
Funcionalidade: Lista de produtos
  Como cliente da Swag Labs
  Quero ver todos os produtos com as informações principais
  Para escolher o que comprar

  # O catálogo esperado (nome, descrição, preço) fica em data/produtos.yaml.

  Contexto:
    Dado que estou logado com o usuário STANDARD

  Cenário: US02-CA01 - Lista com todos os produtos do catálogo
    Então a lista deve mostrar todos os produtos do catálogo, com nome, descrição e preço
    E cada produto da lista deve ter o botão "Add to cart"

  Cenário: US02-CA02 - Ordenação padrão ao entrar
    Então a ordenação selecionada deve ser "Name (A to Z)"
