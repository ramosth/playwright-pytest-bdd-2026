# language: pt
# Objetivo: cenários da US08 (Dados do comprador), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US08 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@checkout
Funcionalidade: Dados do comprador
  Como cliente da Swag Labs
  Quero informar meus dados para a entrega
  Para seguir com a compra

  # Comprador PADRAO: data/usuarios.yaml. Nos cenários de erro, os valores digitados ficam literais.

  Contexto:
    Dado que estou logado com o usuário STANDARD
    E que adicionei ao carrinho os produtos BACKPACK
    E que estou na tela de dados do comprador

  Cenário: US08-CA01 - Dados válidos abrem o resumo do pedido
    Quando preencho os dados do comprador PADRAO
    E clico em "Continue"
    Então devo ver o resumo do pedido

  Esquema do Cenário: <id> - <descricao>
    Quando preencho os dados do comprador com nome "<nome>", sobrenome "<sobrenome>" e CEP "<cep>"
    E clico em "Continue"
    Então devo ver no checkout a mensagem de erro "<mensagem>"
    E devo continuar na tela de dados do comprador

    Exemplos:
      | id        | descricao                 | nome  | sobrenome | cep       | mensagem                       |
      | US08-CA02 | Sem o nome                |       | Silva     | 20000-000 | Error: First Name is required  |
      | US08-CA03 | Sem o sobrenome           | Maria |           | 20000-000 | Error: Last Name is required   |
      | US08-CA04 | Sem o CEP                 | Maria | Silva     |           | Error: Postal Code is required |
      | US08-CA05 | Todos os campos em branco |       |           |           | Error: First Name is required  |
