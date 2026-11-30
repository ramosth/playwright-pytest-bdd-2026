# language: pt
# Objetivo: cenários da US09 (Resumo do pedido), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US09 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@checkout
Funcionalidade: Resumo do pedido
  Como cliente da Swag Labs
  Quero ver o valor dos itens, a taxa e o total antes de concluir
  Para saber exatamente quanto vou pagar

  # Os valores esperados são CALCULADOS pelo teste a partir dos preços de data/produtos.yaml:
  #   item total = soma dos preços | taxa = 8% do item total, arredondada para 2 casas | total = item total + taxa
  # Se um preço mudar no catálogo, o cálculo acompanha. Valores de referência: tabela do docs/requisitos.md.

  Contexto:
    Dado que estou logado com o usuário STANDARD

  Esquema do Cenário: <id> - Resumo com <descricao>
    Dado que adicionei ao carrinho os produtos <produtos>
    Quando sigo para o checkout
    E preencho os dados do comprador PADRAO
    E clico em "Continue"
    Então o resumo do pedido deve listar os produtos <produtos>
    E o resumo do pedido deve mostrar item total, taxa de 8% e total calculados pelos preços do catálogo

    Exemplos:
      | id        | descricao                     | produtos                          |
      | US09-CA01 | 1 item, o mais barato         | ONESIE                            |
      | US09-CA02 | 1 item, o mais caro           | FLEECE_JACKET                     |
      | US09-CA03 | 2 itens                       | BACKPACK, BIKE_LIGHT              |
      | US09-CA04 | 3 itens, dois com mesmo preço | BOLT_T_SHIRT, RED_T_SHIRT, ONESIE |

  Cenário: US09-CA05 - Resumo com todos os produtos do catálogo
    Dado que adicionei ao carrinho todos os produtos do catálogo
    Quando sigo para o checkout
    E preencho os dados do comprador PADRAO
    E clico em "Continue"
    Então o resumo do pedido deve listar todos os produtos do catálogo
    E o resumo do pedido deve mostrar item total, taxa de 8% e total calculados pelos preços do catálogo
