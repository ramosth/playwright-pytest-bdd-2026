# language: pt
# Objetivo: cenários da US03 (Ordenação), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US03 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@produtos
Funcionalidade: Ordenação da lista de produtos
  Como cliente da Swag Labs
  Quero ordenar os produtos por nome ou por preço
  Para encontrar mais rápido o que procuro

  # Dois jeitos de conferir a ordem:
  #   CA01 (ordem fixa):    a ordem esperada está escrita no cenário, pelas chaves do catálogo.
  #   CA02 a CA04 (ordem calculada): o teste guarda a lista ANTES de ordenar, ordena uma cópia
  #     dela em Python e compara com a lista que o site mostra DEPOIS. Funciona com qualquer
  #     quantidade de produtos. Por preço, compara os preços (produtos de mesmo preço podem
  #     trocar de lugar entre si).
  #
  # Os cenários descrevem o comportamento CORRETO. Defeitos conhecidos (@falha_esperada):
  #   PROBLEM: a ordenação não muda a lista (OBS-01)
  #   ERROR:   ordenar abre um alerta de erro e não ordena (OBS-02)
  #   VISUAL:  os preços da lista são aleatórios (OBS-03)
  # Letra no fim do id = usuário: a STANDARD, b PERFORMANCE_GLITCH, c PROBLEM, d ERROR, e VISUAL.

  Esquema do Cenário: <id> - Ordenação padrão por nome (A a Z) - <usuario>
    Dado que estou logado com o usuário <usuario>
    Então a ordenação selecionada deve ser "Name (A to Z)"
    E os produtos devem estar na ordem BACKPACK, BIKE_LIGHT, BOLT_T_SHIRT, FLEECE_JACKET, ONESIE, RED_T_SHIRT

    Exemplos: Todos os usuários
      | id         | usuario            |
      | US03-CA01a | STANDARD           |
      | US03-CA01b | PERFORMANCE_GLITCH |
      | US03-CA01c | PROBLEM            |
      | US03-CA01d | ERROR              |
      | US03-CA01e | VISUAL             |

  Esquema do Cenário: <id> - Ordenar por nome (Z a A) - <usuario>
    Dado que estou logado com o usuário <usuario>
    Quando ordeno os produtos por "Name (Z to A)"
    Então não deve aparecer alerta
    E a ordenação selecionada deve ser "Name (Z to A)"
    E a lista deve estar ordenada por nome, de Z a A

    Exemplos: Usuários sem defeito na ordenação por nome
      | id         | usuario            |
      | US03-CA02a | STANDARD           |
      | US03-CA02b | PERFORMANCE_GLITCH |
      | US03-CA02e | VISUAL             |

    @falha_esperada
    Exemplos: Usuários com defeito na ordenação
      | id         | usuario |
      | US03-CA02c | PROBLEM |
      | US03-CA02d | ERROR   |

  Esquema do Cenário: <id> - Ordenar por preço (menor para maior) - <usuario>
    Dado que estou logado com o usuário <usuario>
    Quando ordeno os produtos por "Price (low to high)"
    Então não deve aparecer alerta
    E a ordenação selecionada deve ser "Price (low to high)"
    E a lista deve estar ordenada por preço, do menor para o maior

    Exemplos: Usuários sem defeito na ordenação por preço
      | id         | usuario            |
      | US03-CA03a | STANDARD           |
      | US03-CA03b | PERFORMANCE_GLITCH |

    @falha_esperada
    Exemplos: Usuários com defeito na ordenação por preço
      | id         | usuario |
      | US03-CA03c | PROBLEM |
      | US03-CA03d | ERROR   |
      | US03-CA03e | VISUAL  |

  Esquema do Cenário: <id> - Ordenar por preço (maior para menor) - <usuario>
    Dado que estou logado com o usuário <usuario>
    Quando ordeno os produtos por "Price (high to low)"
    Então não deve aparecer alerta
    E a ordenação selecionada deve ser "Price (high to low)"
    E a lista deve estar ordenada por preço, do maior para o menor

    Exemplos: Usuários sem defeito na ordenação por preço
      | id         | usuario            |
      | US03-CA04a | STANDARD           |
      | US03-CA04b | PERFORMANCE_GLITCH |

    @falha_esperada
    Exemplos: Usuários com defeito na ordenação por preço
      | id         | usuario |
      | US03-CA04c | PROBLEM |
      | US03-CA04d | ERROR   |
      | US03-CA04e | VISUAL  |
