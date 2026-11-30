# language: pt
# Objetivo: cenários da US04 (Detalhes do produto), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US04 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@produtos
Funcionalidade: Detalhes do produto
  Como cliente da Swag Labs
  Quero ver os detalhes de um produto e comprá-lo por lá
  Para decidir a compra com todas as informações

  # Id da URL, nome, descrição e preço esperados vêm de data/produtos.yaml.

  Contexto:
    Dado que estou logado com o usuário STANDARD

  Esquema do Cenário: <id> - Detalhes do produto <produto>
    Quando abro os detalhes do produto <produto>
    Então devo estar na página de detalhes do produto <produto>
    E a página de detalhes deve mostrar o nome, a descrição, o preço e a imagem do produto <produto>

    Exemplos:
      | id         | produto       |
      | US04-CA01a | BACKPACK      |
      | US04-CA01b | BIKE_LIGHT    |
      | US04-CA01c | BOLT_T_SHIRT  |
      | US04-CA01d | FLEECE_JACKET |
      | US04-CA01e | ONESIE        |
      | US04-CA01f | RED_T_SHIRT   |

  Cenário: US04-CA02 - Adicionar e remover pela página de detalhes
    Quando abro os detalhes do produto BACKPACK
    E adiciono o produto ao carrinho pela página de detalhes
    Então o botão da página de detalhes deve ser "Remove"
    E o contador do carrinho deve ser 1
    Quando removo o produto do carrinho pela página de detalhes
    Então o botão da página de detalhes deve ser "Add to cart"
    E o contador do carrinho não deve aparecer

  Cenário: US04-CA03 - Voltar para a lista pela página de detalhes
    Quando abro os detalhes do produto BACKPACK
    E clico em "Back to products"
    Então devo ver a lista de produtos
