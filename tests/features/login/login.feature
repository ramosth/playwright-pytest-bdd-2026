# language: pt
# Objetivo: cenários da US01 (Login), um por critério de aceite de docs/user-stories.md.
# Atualizar quando: um critério da US01 mudar ou for criado. Atualize docs/user-stories.md ANTES.
@login
Funcionalidade: Login
  Como cliente da Swag Labs
  Quero entrar com o meu usuário e senha
  Para acessar o catálogo e fazer minhas compras

  # Usuários citados pela chave de data/usuarios.yaml (STANDARD, PROBLEM...).
  # Nos cenários de erro, usuário e senha são os VALORES digitados de propósito, por isso ficam literais.

  Contexto:
    Dado que estou na página de login

  Esquema do Cenário: <id> - Login válido com o usuário <usuario>
    Quando faço login com o usuário <usuario>
    Então devo ver a lista de produtos

    @smoke
    Exemplos: Usuário padrão
      | id        | usuario  |
      | US01-CA01 | STANDARD |

    Exemplos: Demais usuários que conseguem entrar
      | id         | usuario            |
      | US01-CA02a | PROBLEM            |
      | US01-CA02b | PERFORMANCE_GLITCH |
      | US01-CA02c | ERROR              |
      | US01-CA02d | VISUAL             |

  Cenário: US01-CA03 - Usuário bloqueado
    Quando faço login com o usuário LOCKED_OUT
    Então devo ver a mensagem de erro "Epic sadface: Sorry, this user has been locked out."
    E devo continuar na página de login

  Esquema do Cenário: <id> - <descricao>
    Quando digito o usuário "<usuario>" e a senha "<senha>" e clico em Login
    Então devo ver a mensagem de erro "<mensagem>"
    E devo continuar na página de login

    Exemplos:
      | id        | descricao                    | usuario       | senha        | mensagem                                                                  |
      | US01-CA04 | Usuário e senha em branco    |               |              | Epic sadface: Username is required                                        |
      | US01-CA05 | Só a senha preenchida        |               | secret_sauce | Epic sadface: Username is required                                        |
      | US01-CA06 | Só o usuário preenchido      | standard_user |              | Epic sadface: Password is required                                        |
      | US01-CA07 | Senha errada                 | standard_user | senha_errada | Epic sadface: Username and password do not match any user in this service |
      | US01-CA08 | Usuário inexistente          | user1         | pass1        | Epic sadface: Username and password do not match any user in this service |
      | US01-CA09 | Usuário em letras maiúsculas | STANDARD_USER | secret_sauce | Epic sadface: Username and password do not match any user in this service |

  @performance
  Cenário: US01-CA10 - Login do performance_glitch_user em até 10 segundos
    Quando faço login com o usuário PERFORMANCE_GLITCH
    Então devo ver a lista de produtos
    E o login deve levar no máximo 10 segundos
