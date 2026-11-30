# language: pt
# Objetivo: cenários da US12 (Recibo em PDF), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US12 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@checkout
Funcionalidade: Recibo do pedido em PDF
  Como cliente da Swag Labs
  Quero baixar o recibo do meu pedido
  Para guardar o comprovante da compra

  # Nome do arquivo: swag-labs-order-AAAA-MM-DD_HH-MM-SS.pdf, com a hora do pedido em UTC.
  # Dentro do PDF: data e hora no horário local, em inglês (ex.: October 15, 2026 at 6:52 PM).
  # Produtos, preços e totais esperados vêm de data/produtos.yaml; comprador PADRAO de data/usuarios.yaml.

  Contexto:
    Dado que estou logado com o usuário STANDARD

  Esquema do Cenário: <id> - Recibo com <descricao>
    Dado que adicionei ao carrinho os produtos <produtos>
    E que concluí a compra com o comprador PADRAO
    Quando gero o recibo em PDF
    Então o nome do arquivo deve ter a data e a hora do pedido em UTC
    E o PDF deve conter os textos fixos do recibo
    E o PDF deve conter o nome e o CEP do comprador PADRAO
    E o PDF deve listar os produtos <produtos> com os preços do catálogo
    E o PDF deve mostrar item total, taxa de 8% e total calculados pelos preços do catálogo
    E o PDF deve mostrar a data do pedido no horário local

    Exemplos:
      | id        | descricao | produtos             |
      | US12-CA01 | 1 item    | ONESIE               |
      | US12-CA02 | 2 itens   | BACKPACK, BIKE_LIGHT |

  Cenário: US12-CA03 - Recibo com todos os produtos do catálogo
    Dado que adicionei ao carrinho todos os produtos do catálogo
    E que concluí a compra com o comprador PADRAO
    Quando gero o recibo em PDF
    Então o nome do arquivo deve ter a data e a hora do pedido em UTC
    E o PDF deve conter os textos fixos do recibo
    E o PDF deve conter o nome e o CEP do comprador PADRAO
    E o PDF deve listar todos os produtos do catálogo com os preços do catálogo
    E o PDF deve mostrar item total, taxa de 8% e total calculados pelos preços do catálogo
    E o PDF deve mostrar a data do pedido no horário local
