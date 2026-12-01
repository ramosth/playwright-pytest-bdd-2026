<!--
Objetivo: referência rápida para quem está começando: comandos completos, erros já vistos e o que ler.
Atualizar quando: ao fim de cada etapa (ou subetapa), com os comandos novos, os erros que apareceram
  e a documentação de cada assunto.
-->

# Guia de consulta

Referência rápida do projeto, escrita para quem está começando do zero.
Aqui ficam os **comandos completos** (sempre inteiros, prontos para copiar), o que cada pedaço significa,
os erros que já apareceram e **o que ler** para aprofundar cada assunto.

O guia cresce a cada etapa do projeto.

**Sumário**

0. [Checklist: preparar o projeto antes de rodar](#0-checklist-preparar-o-projeto-antes-de-rodar)
1. [Como ler um comando](#1-como-ler-um-comando)
2. [Ambiente virtual (venv)](#2-ambiente-virtual-venv)
3. [Instalar e conferir as bibliotecas (pip)](#3-instalar-e-conferir-as-bibliotecas-pip)
4. [Rodar os testes (pytest)](#4-rodar-os-testes-pytest)
5. [Codegen: gravar ações e descobrir locators](#5-codegen-gravar-ações-e-descobrir-locators)
6. [Inspector: rodar o teste passo a passo](#6-inspector-rodar-o-teste-passo-a-passo)
7. [Git: os comandos do dia a dia](#7-git-os-comandos-do-dia-a-dia)
8. [Erros que já apareceram e o que significam](#8-erros-que-já-apareceram-e-o-que-significam)
9. [Glossário](#9-glossário)
10. [Onde aprender: documentação por assunto](#10-onde-aprender-documentação-por-assunto)
11. [Formatação do código Python (Ruff)](#11-formatação-do-código-python-ruff)
12. [Locators: como encontrar elementos na página](#12-locators-como-encontrar-elementos-na-página)
13. [Nomes no Python: arquivo, classe, fixture e tipos](#13-nomes-no-python-arquivo-classe-fixture-e-tipos)
14. [Evidências: o que é guardado, onde e por quanto tempo](#14-evidências-o-que-é-guardado-onde-e-por-quanto-tempo)
15. [Relatórios: pytest-html, Allure e arquivos de resultado](#15-relatórios-pytest-html-allure-e-arquivos-de-resultado)
16. [Passo e ação: o que vai no step_defs e o que vai no Page Object](#16-passo-e-ação-o-que-vai-no-step_defs-e-o-que-vai-no-page-object)
17. [VS Code: ensinar os parâmetros dos passos (customParameters)](#17-vs-code-ensinar-os-parâmetros-dos-passos-customparameters)
18. [Asserções: as conferências do Playwright (expect)](#18-asserções-as-conferências-do-playwright-expect)
19. [Parâmetros nos passos: parsers.parse e parsers.re](#19-parâmetros-nos-passos-parsersparse-e-parsersre)
20. [Medir tempo e passar dados entre passos (fixture contexto)](#20-medir-tempo-e-passar-dados-entre-passos-fixture-contexto)
21. [Listas e dicionários: for, split e append](#21-listas-e-dicionários-for-split-e-append)
22. [Selects, alertas do navegador e funções entregues a outro](#22-selects-alertas-do-navegador-e-funções-entregues-a-outro)
23. [Defeitos conhecidos: a tag @falha_esperada e o xfail](#23-defeitos-conhecidos-a-tag-falha_esperada-e-o-xfail)

---

## 0. Checklist: preparar o projeto antes de rodar

Use esta lista num PC novo, depois de clonar o repositório, ou quando algo "parou de funcionar" sem motivo aparente.
Cada item aponta para a seção que explica os detalhes.

| # | O que conferir | Comando ou caminho |
|---|---|---|
| 1 | Python 3.14 instalado | `py -0` (seção 2) |
| 2 | venv criada e **ativa** (`(.venv)` no começo da linha) | `py -3.14 -m venv .venv` e `.\.venv\Scripts\Activate.ps1` (seção 2) |
| 3 | Bibliotecas instaladas e compatíveis | `python -m pip install -r requirements.txt` e `python -m pip check` (seção 3) |
| 4 | Navegador do Playwright baixado | `python -m playwright install chromium` (seção 3) |
| 5 | Extensões do VS Code instaladas | aba de extensões (`Ctrl+Shift+X`) → digite `@recommended` na busca → instalar as que aparecerem sem o botão "Desinstalar" |
| 6 | VS Code usando o Python da venv | `Ctrl+Shift+P` → *Python: Select Interpreter* → escolher o `.venv` |
| 7 | Tudo funcionando | `python -m pytest -m smoke -v` → esperado: `1 passed` (seção 4) |

### As extensões recomendadas (`.vscode/extensions.json`)

O arquivo `.vscode/extensions.json` lista as extensões que o projeto precisa. Ele **não instala nada sozinho**:
ao abrir a pasta, se faltar alguma, o VS Code mostra um aviso oferecendo a instalação.
Se o aviso não aparecer (ou for fechado sem querer), a busca `@recommended` na aba de extensões mostra a lista.

| Extensão | Para quê |
|---|---|
| **Python** (Microsoft) | entender o código Python: documentação ao passar o mouse, Ctrl+clique, autocompletar, escolher a venv |
| **Ruff** (Astral Software) | formatar o código Python ao salvar (seção 11) |
| **Cucumber (Gherkin) Full Support** (Alexander Krechik) | cores, formatação e autocompletar nos arquivos `.feature` |

Os arquivos `requirements.txt`, `.vscode/extensions.json` e `.vscode/settings.json` vão para o Git para que
qualquer pessoa que clonar o projeto chegue ao mesmo ambiente: o primeiro diz quais **bibliotecas** instalar,
o segundo quais **extensões**, o terceiro como o **editor** deve se comportar.

---

## 1. Como ler um comando

Todos os comandos deste guia são digitados no **PowerShell**, dentro da pasta do projeto.

Quando a venv está ativa, a linha do terminal fica assim:

```
(.venv) PS D:\dev\playwright-pytest-bdd-2026>
```

- `(.venv)`: a venv do projeto está ativa (ver seção 2).
- `PS`: você está no PowerShell.
- `D:\dev\playwright-pytest-bdd-2026`: a pasta onde você está. Os comandos deste guia esperam que você esteja **na raiz do projeto**.

### As partes de um comando

Exemplo: `python -m pytest -m smoke -v`

| Pedaço | Tipo | O que faz |
|---|---|---|
| `python` | **programa** | o Python (o da venv, se ela estiver ativa) |
| `-m pytest` | **opção do Python** | "rode o módulo `pytest`" |
| `-m smoke` | **opção do pytest** | "só os testes com a tag `smoke`" |
| `-v` | **opção do pytest** | mostrar uma linha por teste |

**Regra de ouro:** cada opção pertence ao programa que vem **antes** dela.
Tudo o que vem **antes** de `pytest` é do Python; tudo o que vem **depois** é do pytest.
Por isso o mesmo `-m` aparece duas vezes com significados diferentes.

### Opção curta e opção longa

- **Curta:** um traço e uma letra: `-v`, `-m`, `-k`, `-x`.
- **Longa:** dois traços e uma palavra: `--headed`, `--help`, `--collect-only`.
- Algumas opções recebem um **valor** logo depois: `-m smoke`, `--slowmo 500`.
- Quando o valor tem espaço, vai **entre aspas**: `-m "login and not falha_esperada"`.

### Como descobrir as opções de qualquer comando

Todo programa tem uma ajuda embutida, com a opção `--help` (o texto é sempre em inglês):

```powershell
python --help
python -m pip --help
python -m pip install --help
python -m pytest --help
python -m playwright --help
python -m playwright codegen --help
git --help
git commit --help
```

Dica: a ajuda do pytest é longa. Para procurar uma palavra dentro dela:

```powershell
python -m pytest --help | Select-String "headed"
```

---

## 2. Ambiente virtual (venv)

**O que é:** uma cópia leve do Python só deste projeto, na pasta `.venv`.
Tudo o que for instalado com a venv ativa fica **só neste projeto**, sem misturar com outros.
A pasta `.venv` **não vai para o Git** (está no `.gitignore`): ela é descartável e pode ser recriada a qualquer momento.

### Conferir o Python instalado no Windows

```powershell
py --version
py -0
```

- `py` é o **launcher do Python** no Windows (um "atalho" que sabe onde estão as versões instaladas).
- `py --version` mostra a versão padrão.
- `py -0` lista **todas** as versões instaladas.

### Criar a venv (uma vez por projeto)

```powershell
py -3.14 -m venv .venv
```

- `py -3.14`: use o Python 3.14.
- `-m venv`: rode o módulo `venv`, que cria ambientes virtuais.
- `.venv`: nome da pasta que será criada.

### Ativar a venv (toda vez que abrir um terminal novo)

```powershell
.\.venv\Scripts\Activate.ps1
```

Aparece `(.venv)` no começo da linha. Ativar só muda o **PATH** daquele terminal: o `.venv\Scripts` passa a ser
a primeira pasta onde o Windows procura o `python` e o `pip`.

Se o PowerShell bloquear o script (erro de "execution policy"), rode **uma vez só**:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### Desativar a venv

```powershell
deactivate
```

### Conferir qual Python e qual pip estão sendo usados

```powershell
python -c "import sys; print(sys.executable)"
where.exe python
where.exe pip
```

- O primeiro imprime o caminho do Python que está rodando. Com a venv ativa, deve terminar em `.venv\Scripts\python.exe`.
- `where.exe` lista, **em ordem**, todos os `python.exe` / `pip.exe` que o Windows encontra no PATH. O **primeiro** da lista é o que roda.

### Recriar a venv do zero (quando ela quebrar)

```powershell
deactivate
Remove-Item -Recurse -Force .venv
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install chromium
```

---

## 3. Instalar e conferir as bibliotecas (pip)

**O que é:** o `pip` é o instalador de bibliotecas do Python (equivalente ao Maven no Java).
As bibliotecas vêm do **PyPI** (pypi.org), o repositório público de pacotes Python.

**Sempre use `python -m pip`, nunca só `pip`.** Assim o pip usado é, com certeza, o do mesmo Python que está rodando
(o da venv). O `pip` sozinho é o primeiro `pip.exe` que o Windows encontrar, que pode ser de outro Python.

### Atualizar o próprio pip

```powershell
python -m pip install --upgrade pip
```

### Instalar todas as bibliotecas do projeto

```powershell
python -m pip install -r requirements.txt
```

- `install`: instalar.
- `-r requirements.txt`: ler a lista de bibliotecas desse arquivo.

O `requirements.txt` deste projeto é escrito **à mão**, só com as bibliotecas que o projeto usa diretamente,
cada uma com a versão fixa (`pytest==9.2.0`). As dependências delas o pip resolve sozinho.

### Conferir se as bibliotecas instaladas são compatíveis entre si

```powershell
python -m pip check
```

Resposta esperada: `No broken requirements found.`

### Ver o que está instalado

```powershell
python -m pip list
python -m pip freeze
python -m pip show pytest-bdd
```

- `list`: tabela com nome e versão de tudo o que está instalado.
- `freeze`: a mesma coisa, no formato do `requirements.txt` (`nome==versão`).
  Mostra **também** as dependências das dependências, por isso tem bem mais linhas que o nosso `requirements.txt`.
- `show <nome>`: detalhes de uma biblioteca (versão, de quem ela depende, quem depende dela).

### Baixar o navegador do Playwright

```powershell
python -m playwright install chromium
```

O Playwright **não usa o Chrome instalado no seu PC**: cada versão do Playwright vem casada com uma versão exata
do navegador, que ele baixa para `C:\Users\<você>\AppData\Local\ms-playwright`.
Rode de novo sempre que mudar a versão do `playwright` no `requirements.txt`.

Para os três navegadores (etapa 10):

```powershell
python -m playwright install chromium firefox webkit
```

---

## 4. Rodar os testes (pytest)

**O que é:** o pytest é o executor de testes (equivalente ao JUnit). O pytest-bdd é um "complemento" dele
que lê os arquivos `.feature` (equivalente ao Cucumber).

### Como o pytest encontra os testes

1. Lê o `pytest.ini` e vê `testpaths = tests`: procura dentro da pasta `tests/`.
2. Dentro dela, procura arquivos com nome **`test_*.py`** (ex.: `test_login.py`). Arquivos com outro nome são ignorados.
3. Dentro de cada arquivo, a linha `scenarios("login/login.feature")` transforma cada cenário do `.feature` em um teste.
   Ela aceita **vários** `.feature`, separados por vírgula: `scenarios("produtos/lista.feature", "produtos/ordenacao.feature")`.
4. **Só depois** aplica os filtros (`-m`, `-k`).

Na saída, `collected 13 items / 12 deselected / 1 selected` quer dizer: achou 13, o filtro tirou 12, vai rodar 1.

**Por que o comando aponta para o `.py`, e não para o `.feature`?** Para o pytest, teste é **código Python**.
O `.feature` sozinho é só texto: ele só vira teste quando um `test_*.py` o chama com `scenarios(...)`.
Por isso o caminho do comando é sempre o do arquivo da pasta `step_defs` (e ele roda **todos** os `.feature`
ligados a esse arquivo). Para rodar **por funcionalidade**, o jeito BDD é pela **tag** do `.feature`:
`python -m pytest -m produtos -v`.

### Comandos

| Objetivo | Comando completo |
|---|---|
| Rodar **todos** os testes | `python -m pytest` |
| Rodar todos, uma linha por teste | `python -m pytest -v` |
| Rodar todos, saída resumida | `python -m pytest -q` |
| Rodar só os testes com uma **tag** | `python -m pytest -m smoke` |
| Combinar tags | `python -m pytest -m "login and not falha_esperada"` |
| Uma tag **ou** outra | `python -m pytest -m "login or produtos"` |
| Rodar testes cujo **nome** contém um texto | `python -m pytest -k "us01ca10"` |
| Rodar **dois ou mais** testes pelo nome | `python -m pytest -k "US01-CA01 or US01-CA02a" -v` |
| Rodar todos os que **começam** com um id (CA02a, CA02b...) | `python -m pytest -k "US01-CA02" -v` |
| Rodar pelo nome, **tirando** alguns | `python -m pytest -k "US01 and not CA10" -v` |
| Rodar **um arquivo** | `python -m pytest tests/step_defs/test_login.py` |
| Só **listar** o que rodaria, sem rodar | `python -m pytest --collect-only -q` |
| Listar o que rodaria com um filtro | `python -m pytest -m smoke --collect-only -q` |
| Parar no **primeiro** teste que falhar | `python -m pytest -x` |
| **Ver** o navegador | `python -m pytest -m smoke --headed` |
| Ver o navegador, devagar | `python -m pytest -m smoke --headed --slowmo 500` |
| Ver as tags registradas | `python -m pytest --markers` |
| Mostrar no fim o que **todos** os testes imprimiram (`print`), inclusive os que passaram | `python -m pytest -k "us01ca10" -v -rA` |
| Listar sem gerar relatórios (sem efeito colateral) | `python -m pytest --collect-only -q -o addopts=""` |

O que cada opção faz:

| Opção | Significado |
|---|---|
| `-v` | *verbose*: uma linha por teste, com o nome e o resultado (`PASSED`, `FAILED`) |
| `-q` | *quiet*: o mínimo de texto |
| `-m "expressão"` | filtra pelas **tags** do `.feature` (`@smoke`, `@login`...). Aceita `and`, `or`, `not` e parênteses. |
| `-k "texto"` | filtra pelo **nome** do teste (o nome que aparece no `--collect-only`). Aceita `and`, `or`, `not`. |
| `--collect-only` | lista os testes que seriam executados, sem executar |
| `-x` | para tudo no primeiro teste que falhar |
| `--headed` | abre a janela do navegador (o padrão é sem janela, o *headless*) |
| `--slowmo 500` | espera 500 milissegundos entre cada ação do navegador (só para acompanhar com os olhos) |
| `--markers` | lista as tags registradas no `pytest.ini` |
| `-rA` | no resumo do fim, mostra **todos** os testes e, na seção `PASSES`, o que os testes que passaram imprimiram (sem ele, só aparece o `print` dos que falharam) |
| `-o addopts=""` | *override*: só nesta execução, trata o `addopts` do `pytest.ini` como **vazio** (veja abaixo) |

**Listar sem efeito colateral (`-o addopts=""`):** o `addopts` do `pytest.ini` vale para **toda** execução do pytest,
inclusive as que só listam (`--collect-only`, `--fixtures`, `--markers`). Por isso, mesmo sem rodar teste nenhum,
ele cria `reports/junit.xml`, `reports/cucumber.json` e mais um `reports/relatorio_*.html` vazio.
Para só **olhar**, sem gerar arquivo nenhum, acrescente `-o addopts=""` no fim do comando.
Atenção: isso desliga **tudo** do `addopts`, inclusive o `--strict-markers` e os prints do Playwright,
então use só para listar, nunca para rodar os testes de verdade.

**`-m` × `-k`:** o `-m` olha as **tags**; o `-k` olha o **nome do teste**.
Use `-k` quando quiser um cenário específico que não tem tag só dele.

**Atenção: use um `-k` só.** Para juntar vários nomes, escreva tudo dentro das **mesmas aspas**, com `or`.
Se repetir a opção (`-k "A" -k "B"`), o pytest **considera só o último** e roda apenas o B.
O mesmo vale para o `-m`.

- `or` = "um **ou** outro": junta testes.
- `and` = "os dois **ao mesmo tempo**": o nome precisa conter os dois textos. `-k "US01-CA01 and US01-CA02a"` não roda nada,
  porque nenhum teste se chama as duas coisas.
- **O nome do teste muda conforme o tipo de cenário** (confira sempre com `python -m pytest --collect-only -q`):
  - `Cenário: US01-CA03 - Usuário bloqueado` vira `test_us01ca03__usuário_bloqueado`: o id fica **sem hífen**,
    então o filtro é `-k "us01ca03"`;
  - `Esquema do Cenário: <id> - ...` vira `test_id__...[US01-CA01-STANDARD]`: o id aparece **com hífen**, entre colchetes,
    então o filtro é `-k "US01-CA01"`.
- O `-k` procura o texto **dentro** do nome (por isso `US01-CA02` pega o CA02a, CA02b, CA02c e CA02d)
  e não diferencia maiúsculas de minúsculas (`us01-ca01` também funciona).

### Como ler a saída

```
tests\step_defs\test_login.py .....FFFFFFFF                                [100%]
```

| Símbolo | Significado |
|---|---|
| `.` | passou |
| `F` | falhou (*failed*): uma verificação não bateu |
| `E` | erro (*error*): algo quebrou antes ou depois do teste (ex.: preparação) |
| `s` | pulado (*skipped*) |
| `x` | falhou, mas a falha era esperada (*xfail*): etapa 7 |

No fim aparece o resumo (`1 passed, 12 deselected in 5.99s`) e, com `-ra` (já configurado no `pytest.ini`),
a lista do que não passou e o motivo.

### O que o `pytest.ini` faz

É o arquivo de configuração do pytest (equivalente ao `junit-platform.properties`).
Tudo o que está nele vale para **toda** execução, sem precisar repetir no comando.

| Linha | Para quê |
|---|---|
| `testpaths = tests` | onde procurar os testes |
| `bdd_features_base_dir = tests/features` | a partir de onde o `scenarios()` procura os `.feature` |
| `base_url = https://www.saucedemo.com` | endereço do site: `page.goto("/")` abre a página inicial |
| `disable_test_id_escaping_and_forfeit_all_rights_to_community_support = True` | mostra os **acentos** dos Exemplos no nome do teste (veja abaixo) |
| `addopts = --strict-markers -ra` | opções sempre ligadas: tag desconhecida vira erro; resumo do que não passou no fim |
| `markers = ...` | lista das tags válidas, com descrição |
| `filterwarnings = ...` | avisos que podem ser ignorados (cada um com o motivo comentado) |

**Os acentos no nome do teste (etapa 6.2).** Num Esquema, a parte do nome **entre colchetes** são os valores
de uma linha da tabela de Exemplos. Por padrão, o pytest troca ali todo caractere fora do inglês básico por um código:
`Usuário` aparece como `Usu\xe1rio` (`\xe1` = `á`, `\xfa` = `ú`). Não é erro: ele faz isso porque alguns terminais
e plugins se perdem com acento. A parte **antes** dos colchetes (o nome da função) nunca é trocada.

A opção de nome assustador (`..._forfeit_all_rights_to_community_support` = "abrir mão do suporte da comunidade")
desliga essa troca. Os autores escolheram o nome para ninguém ligar sem pensar. Aqui pode, porque:
o projeto é em português, usamos `PYTHONUTF8=1` (também nas esteiras), e os arquivos de resultado
(`junit.xml`, `cucumber.json`, Allure, prints) já usam o nome do cenário com acento. O pior caso é **cosmético**
(um console mal configurado mostrando um caractere estranho no log), nunca um teste quebrado.

---

## 5. Codegen: gravar ações e descobrir locators

**O que é:** você usa o site com o mouse e o teclado, e o Playwright escreve o código correspondente.

```powershell
python -m playwright codegen https://www.saucedemo.com
```

Abrem duas janelas: o **navegador** (onde você interage) e o **Playwright Inspector** (onde o código aparece).

| Recurso | Como usar |
|---|---|
| Gravar ações | clicar e digitar no navegador; cada ação vira uma linha de código |
| Ver o locator de um elemento | passar o mouse sobre o elemento |
| Gravar uma **verificação** (asserção) | usar os botões da barra que aparece no topo do navegador (visível, texto, valor) |
| Escolher a linguagem | menu *Target* no Inspector (use **Python** ou **Pytest**) |
| Copiar o código | botão de copiar no Inspector |
| Recomeçar | botão *Clear* |

Opções úteis (ver todas com `python -m playwright codegen --help`):

```powershell
python -m playwright codegen --target python-pytest https://www.saucedemo.com
python -m playwright codegen -o rascunho.py https://www.saucedemo.com
python -m playwright codegen --device "iPhone 15" https://www.saucedemo.com
```

- `--target python-pytest`: gera o código no formato de teste do pytest.
- `-o rascunho.py`: salva o código num arquivo.
- `--device "iPhone 15"`: abre o site simulando um celular.

**Limitações (importante):**

- O código gerado é um **rascunho**, não o código final.
- Ele grava o que você **fez**, não o que você **quis testar**: quase sempre faltam verificações.
- Ele grava os seus "vícios": um clique no campo antes de digitar, por exemplo, que não é necessário.
- Não organiza nada: sem Page Objects, sem reaproveitamento, dados fixos no código.
- A qualidade do locator depende do site: o Sauce Demo tem `data-test` em tudo, por isso os locators ficam bons.
  Em sites sem isso, ele usa CSS ou texto, que quebram com facilidade.

Use o codegen para **descobrir** como localizar e manipular um elemento; o código do projeto você escreve e organiza.

### Por que o codegen sugere texto em listas (etapa 7.1)

O codegen sempre sugere um locator que acha **exatamente um** elemento na página. Numa lista, o `data-test`
se **repete** (os 6 cartões de produto têm `data-test="inventory-item-desc"`), então ele não serve para achar um só,
e o codegen troca por outra coisa:

| O que o codegen sugeriu | Por quê | O que o projeto usa |
|---|---|---|
| `page.get_by_text("$29.99")` | o `data-test="inventory-item-price"` aparece 6 vezes | o `data-test` + o cartão do produto: `itens.filter(has_text=nome).locator('[data-test="inventory-item-price"]')` |
| `page.get_by_text("carry.allTheThings() with the")` | o mesmo, com a descrição | o mesmo, com `inventory-item-desc` |
| `page.locator('[data-test="inventory-item"]').first` | o `.first` = "pegue o **primeiro** dos encontrados" | todos: `to_have_count(...)`, ou um só, pelo `filter` |

Texto e "o primeiro" quebram fácil: o preço pode mudar, e a ordem da lista muda com a ordenação.

**Como usar cada ferramenta:**

1. **F12 (DevTools do navegador), aba *Elements*:** mostra os **atributos de verdade** do elemento
   (`data-test`, `id`, `class`...). É onde você **descobre** o que existe.
2. **Codegen/Inspector, *Pick locator*:** mostra **um** locator que acha **um** elemento. Bom para elementos únicos
   (botão de login, campo de usuário). Em listas, desconfie: confira no F12.
3. **Inspector, aba *Locator*:** **digite** o seu locator, no mesmo formato que ele mostra (ex.: `locator("[data-test=\"inventory-item\"]")`),
   e veja **quantos** elementos ficam destacados na página. É o jeito de **testar** o locator antes de escrever o código.

---

## 6. Inspector: rodar o teste passo a passo

**O que é:** o modo de depuração (*debug*) do Playwright. O teste para antes de cada ação e você avança no seu ritmo.

```powershell
$env:PWDEBUG = "1"
python -m pytest -m smoke
Remove-Item Env:PWDEBUG
```

- `$env:PWDEBUG = "1"`: cria a variável de ambiente `PWDEBUG` **só neste terminal**. O Playwright vê a variável e entra em modo debug.
- O segundo comando roda o teste (pode ser qualquer filtro).
- `Remove-Item Env:PWDEBUG`: apaga a variável. **Sem isso, todo teste rodado nesse terminal vai parar no debug.**

No modo debug, o navegador abre com janela, o tempo limite das ações é desligado, e o teste pausa antes da primeira ação.

| Botão do Inspector | O que faz |
|---|---|
| *Resume* (▶) | continua até o fim (ou até a próxima pausa) |
| *Step over* | executa **uma** ação e para de novo |
| *Pick locator* | ative o botão **primeiro**; depois passe o mouse sobre um elemento do navegador para ver o locator. Clicar no elemento leva o locator para a aba *Locator*. |
| *Record* (gravar) e os botões de asserção (visibilidade, texto, valor) | são do modo de **gravação** (codegen); no modo debug ficam desativados ou sem uso |
| Aba *Locator* | mostra o locator escolhido com o *Pick locator*. O texto é **editável**: troque o locator ali (ex.: `get_by_role("button", name="Login")`) e o navegador destaca os elementos que ele encontra. Bom para testar um locator **antes** de colocar no código. |
| Aba *Log* | mostra o que o Playwright esperou antes de agir (útil quando algo demora ou não aparece) |

---

## 7. Git: os comandos do dia a dia

| Objetivo | Comando completo |
|---|---|
| Ver o que mudou | `git status` |
| Ver o histórico resumido | `git log --oneline -5` |
| Preparar todas as mudanças | `git add .` |
| Criar o commit | `git commit -m "tipo: descrição"` |
| Juntar mudanças ao **último** commit (só se ainda **não** foi enviado) | `git commit --amend -m "tipo: descrição"` |
| Enviar para o GitHub | `git push` |

No `git status`, `ahead 1` quer dizer: 1 commit feito no seu PC que ainda não foi para o GitHub.

---

## 8. Erros que já apareceram e o que significam

| Erro / sintoma | Significado | O que fazer |
|---|---|---|
| `where.exe pip` mostra o pip global mesmo com a venv ativa | a venv está sem o `pip.exe` (atualização do pip interrompida) | recriar a venv (seção 2) |
| `'carinho' not found in markers configuration option` + `Interrupted: 1 error during collection` | tag com erro de digitação no `.feature`; com `--strict-markers`, **nenhum** teste roda | corrigir a tag ou registrá-la no `pytest.ini` |
| `StepDefinitionNotFoundError: Step definition is not found: When "..."` | o passo existe no `.feature`, mas ainda não existe função Python para ele | escrever o passo no arquivo de steps |
| `AssertionError: Locator expected to have text ... element(s) not found` + `timeout 5000ms` | o `expect` esperou 5 segundos e o elemento não apareceu | conferir o locator (Inspector); se for lentidão do site, ver o tempo de espera (etapa 6) |
| O mesmo teste às vezes passa, às vezes falha, sem nada mudar | teste **instável** (*flaky*): em geral, um tempo de espera no limite | investigar a causa; nunca "rodar de novo até passar" |
| `PytestRemovedIn10Warning: Session-scoped fixtures defined as instance methods...` | aviso do pytest 9 sobre a fixture `base_url` do pytest-playwright 0.10.0; não é código nosso | já filtrado no `pytest.ini`; **não** subir para o pytest 10 antes de o pytest-playwright ser atualizado |
| Acento aparece como `�` quando a saída passa por `\|` no PowerShell | codificação de caracteres do terminal | rodar `$env:PYTHONUTF8 = "1"` no terminal |
| Ao salvar um `.feature` no VS Code, a indentação fica bagunçada | o formatador da extensão de Gherkin não conhece as palavras em português | o projeto tem `.vscode/settings.json` com `formatConfOverride` (Funcionalidade, Cenário, Dado...); para desfazer o estrago: `git restore caminho/do/arquivo.feature` |
| Passo do `.feature` com **sublinhado amarelo** e a mensagem `Was unable to find step for "..."` | a extensão de Gherkin não achou função Python para esse passo (o mesmo aviso do `StepDefinitionNotFoundError`, só que no editor, antes de rodar) | se o passo ainda não foi implementado, é o aviso certo; se já existe, conferir o `.vscode/settings.json` (`gherkinDefinitionPart` e `customParameters`) e recarregar o VS Code (`Ctrl+Shift+P` → *Reload Window*) |
| `fixture 'pagina' not found` | um parâmetro de função tem nome que não corresponde a nenhuma fixture | usar o nome exato da fixture (ex.: `page`) |
| `Error: strict mode violation: locator(...) resolved to 3 elements` | o locator encontrou **mais de um** elemento, e o Playwright não escolhe sozinho | deixar o locator mais específico (a mensagem lista o que ele achou); seção 12, *Strict mode* |
| `StepDefinitionNotFoundError` com **aspas vazias** na frase: `When "digito o usuário "" e a senha "" ..."` | o passo existe, mas foi escrito com `parsers.parse`, e o `{usuario}` do parse exige **pelo menos um caractere** | usar `parsers.re` com `[^"]*` (seção 19) |
| Sublinhado amarelo num passo escrito com `parsers.re(r'...(?P<nome>...)...')`, mesmo com a função existindo | a extensão do VS Code não esperava o `r` antes das aspas e, por rodar em JavaScript, não entende o `(?P<` do Python | `r?` no fim do `gherkinDefinitionPart` e o item `(?P<` → `(?<` no `customParameters` (seção 17) |
| Nome do teste com `\xe1`, `\xfa` no lugar de `á`, `ú` (só dentro dos `[ ]`) | o pytest troca os acentos dos valores dos Exemplos por códigos | opção `disable_test_id_escaping...` no `pytest.ini` (seção 4) |

---

## 9. Glossário

| Termo | Significado |
|---|---|
| **venv** | ambiente virtual: o Python isolado do projeto (pasta `.venv`) |
| **pip** | instalador de bibliotecas do Python |
| **PyPI** | repositório público de bibliotecas Python (pypi.org) |
| **módulo** | um arquivo `.py` |
| **pacote** | uma pasta de módulos, marcada com um `__init__.py` |
| **import** | trazer código de um módulo para usar no arquivo atual |
| **fixture** | algo que o pytest **prepara e entrega** para o teste, pelo nome do parâmetro (ex.: `page`) |
| **marker** | etiqueta de um teste no pytest; cada tag do `.feature` vira um marker |
| **tag** | etiqueta no `.feature` (`@smoke`), usada para filtrar |
| **passo / step** | uma linha do cenário (`Dado`, `Quando`, `Então`) ligada a uma função Python |
| **Esquema do Cenário** | cenário com tabela de Exemplos: o mesmo passo a passo roda uma vez por linha (parametrização) |
| **locator** | a "receita" para encontrar um elemento na página (`get_by_role("button", name="Login")`) |
| **asserção** | verificação; se não bater, o teste falha (`expect(...).to_have_text(...)`) |
| **headless / headed** | sem janela / com janela do navegador |
| **flaky** | teste instável: falha às vezes, sem mudança no código |
| **smoke** | teste rápido que diz se o ambiente e o site estão de pé |
| **PATH** | lista de pastas onde o Windows procura os programas, em ordem |
| **variável de ambiente** | configuração que vale para o terminal (ex.: `PWDEBUG`, `PYTHONUTF8`) |

---

## 10. Onde aprender: documentação por assunto

**Idioma:** só a documentação do **Python** tem versão oficial em **português**.
Playwright, pytest, pytest-bdd e pip são em **inglês**. Para essas, o tradutor do navegador
(Chrome/Edge: botão direito na página → *Traduzir para português*) funciona bem, mas **mantenha os códigos em inglês**:
o tradutor às vezes "traduz" nomes de funções.

Legenda: **[PT]** em português · **[EN]** em inglês · ⭐ ler primeiro

### Ambiente e pip (etapa 0)

| O que ler | Onde |
|---|---|
| ⭐ Ambientes virtuais e pacotes **[PT]** | https://docs.python.org/pt-br/3/tutorial/venv.html |
| Usando o Python no Windows (o launcher `py`) **[PT]** | https://docs.python.org/pt-br/3/using/windows.html |
| Guia de uso do pip **[EN]** | https://pip.pypa.io/en/stable/user_guide/ |
| Formato do `requirements.txt` **[EN]** | https://pip.pypa.io/en/stable/reference/requirements-file-format/ |

### Python: a linguagem (todas as etapas)

| O que ler | Onde |
|---|---|
| ⭐ Tutorial do Python, do começo **[PT]** | https://docs.python.org/pt-br/3/tutorial/index.html |
| ⭐ Módulos e pacotes (`import`, `from ... import`, `__init__.py`) **[PT]** | https://docs.python.org/pt-br/3/tutorial/modules.html |
| `pathlib` (`Path`, `__file__`, `.parents`) **[PT]** | https://docs.python.org/pt-br/3/library/pathlib.html |
| `re`: expressões regulares **[PT]** | https://docs.python.org/pt-br/3/library/re.html |
| Guia de expressões regulares (mais didático) **[PT]** | https://docs.python.org/pt-br/3/howto/regex.html |
| Glossário oficial **[PT]** | https://docs.python.org/pt-br/3/glossary.html |

### Gherkin e pytest-bdd (etapa 3)

| O que ler | Onde |
|---|---|
| ⭐ Referência do Gherkin (Funcionalidade, Esquema, Exemplos, tags) **[EN]** | https://cucumber.io/docs/gherkin/reference/ |
| Palavras do Gherkin em cada idioma (inclui português) **[EN]** | https://cucumber.io/docs/gherkin/languages/ |
| ⭐ Documentação do pytest-bdd (scenarios, steps, parsers, tags) **[EN]** | https://pytest-bdd.readthedocs.io/en/stable/ |

### pytest (etapa 4)

| O que ler | Onde |
|---|---|
| ⭐ Primeiros passos **[EN]** | https://docs.pytest.org/en/stable/getting-started.html |
| ⭐ Como chamar o pytest (todas as opções de linha de comando) **[EN]** | https://docs.pytest.org/en/stable/how-to/usage.html |
| Markers (tags, `-m`, `--strict-markers`) **[EN]** | https://docs.pytest.org/en/stable/how-to/mark.html |
| Como o pytest encontra os testes (`test_*.py`) **[EN]** | https://docs.pytest.org/en/stable/explanation/goodpractices.html |
| ⭐ Fixtures (o que é o `page` que chega pronto) **[EN]** | https://docs.pytest.org/en/stable/how-to/fixtures.html |
| Arquivo de configuração (`pytest.ini`) **[EN]** | https://docs.pytest.org/en/stable/reference/customize.html |
| Avisos (*warnings*) e `filterwarnings` **[EN]** | https://docs.pytest.org/en/stable/how-to/capture-warnings.html |

### Playwright (etapa 4 em diante)

| O que ler | Onde |
|---|---|
| ⭐ Introdução e instalação **[EN]** | https://playwright.dev/python/docs/intro |
| ⭐ Plugin do pytest (`page`, `--headed`, `--browser`, `base_url`) **[EN]** | https://playwright.dev/python/docs/test-runners |
| ⭐ Codegen **[EN]** | https://playwright.dev/python/docs/codegen-intro |
| Codegen: recursos avançados **[EN]** | https://playwright.dev/python/docs/codegen |
| ⭐ Debug e Inspector (`PWDEBUG`, *Pick locator*) **[EN]** | https://playwright.dev/python/docs/debug |
| Navegadores (por que o Playwright baixa os próprios) **[EN]** | https://playwright.dev/python/docs/browsers |
| Locators (`get_by_role`, `get_by_placeholder`...): base da etapa 5 **[EN]** | https://playwright.dev/python/docs/locators |
| Asserções (`expect`, espera automática): base da etapa 5 **[EN]** | https://playwright.dev/python/docs/test-assertions |
| Referência completa do `page` (consulta, não leitura) **[EN]** | https://playwright.dev/python/docs/api/class-page |

### YAML (dados do projeto)

| O que ler | Onde |
|---|---|
| Documentação do PyYAML (`safe_load`) **[EN]** | https://pyyaml.org/wiki/PyYAMLDocumentation |

### Sugestão de ordem de leitura (até a etapa 4)

1. Python: *Ambientes virtuais e pacotes* e *Módulos* **[PT]**.
2. pytest: *Primeiros passos* e *Como chamar o pytest*.
3. pytest: *Fixtures* (só a primeira parte, até entender como o `page` chega pronto).
4. Playwright: *Introdução*, *Plugin do pytest*, *Codegen* e *Debug*.
5. Gherkin: *Referência* (você já domina; vale para comparar com o que usou no Cucumber).

### No VS Code (o seu "Ctrl+clique" do Robot)

Funciona com a extensão **Python** instalada e o interpretador `.venv` selecionado
(`Ctrl+Shift+P` → *Python: Select Interpreter*):

- **passar o mouse** sobre uma função (`fill`, `expect`, `to_have_text`): mostra a documentação dela;
- **Ctrl+clique**: abre o código da biblioteca, com a documentação escrita em cima de cada função;
- digitar `page.` e esperar (ou `Ctrl+Espaço`): lista tudo o que o `page` sabe fazer.
- no `.feature`, **Ctrl+clique num passo** abre a função Python que executa esse passo; passo com **sublinhado amarelo** = ainda sem função.

---

## 11. Formatação do código Python (Ruff)

**O que é:** um *formatador* arruma o "visual" do código (espaços, linhas em branco, aspas, quebras de linha)
sempre do mesmo jeito, para ninguém perder tempo com isso. No Python, o padrão de estilo se chama **PEP 8**.
O formatador usado no projeto é o **Ruff** (extensão `charliermarsh.ruff` no VS Code).

O projeto já está configurado (`.vscode/settings.json`): ao **salvar** um arquivo `.py`, o Ruff formata
e organiza os imports sozinho. A extensão já traz o Ruff embutido; não precisa instalar nada com o pip.

Regras do PEP 8 que você vai ver o tempo todo:

| Regra | Exemplo |
|---|---|
| **2 linhas em branco** antes e depois de cada função ou classe do arquivo | entre os `@given`, `@when`, `@then` do `test_login.py` |
| **1 linha em branco** depois da docstring do arquivo (o texto entre `"""` na primeira linha) | |
| Imports em grupos: primeiro os do Python, uma linha em branco, depois os das bibliotecas instaladas | `import re` ... linha em branco ... `import yaml` |
| Indentação de **4 espaços** | dentro de cada função |
| Linha com no máximo **88 caracteres** (padrão do Ruff) | o Ruff quebra linhas de código longas; comentários longos ele não mexe |

Pelo terminal (opcional, se quiser usar fora do VS Code, instale antes com `python -m pip install ruff`):

```powershell
python -m ruff format --diff tests
python -m ruff format tests
python -m ruff check tests
```

- `format --diff`: **mostra** o que mudaria, sem mudar nada.
- `format`: **aplica** a formatação.
- `check`: procura problemas no código (import não usado, variável que não existe...).

| O que ler | Onde |
|---|---|
| PEP 8, o guia de estilo do Python **[EN]** | https://peps.python.org/pep-0008/ |
| Formatador do Ruff **[EN]** | https://docs.astral.sh/ruff/formatter/ |

---

## 12. Locators: como encontrar elementos na página

**O que é:** um *locator* é a "receita" para o Playwright encontrar um elemento. Ele não procura na hora em que é criado:
procura quando você usa (`.click()`, `.fill()`, `expect(...)`), e **espera** o elemento aparecer.

### A regra do projeto (decidida na etapa 5.2)

| Ordem | Quando | Como |
|---|---|---|
| 1 | o elemento tem `data-test` | `page.locator('[data-test="login-button"]')` |
| 2 | não tem `data-test` | `get_by_role`, `get_by_placeholder`, `get_by_label`, `get_by_text` |
| 3 | o locator encontra **vários** elementos | limitar a busca a um pedaço da página (`filter`, ver abaixo) |
| 4 | nada disso funciona | CSS ou XPath combinando atributos |

**Sobre o `get_by_test_id`:** ele procura, por padrão, o atributo **`data-testid`**. O Sauce Demo usa **`data-test`** (sem o "id"),
por isso `page.get_by_test_id("login-button")` **não encontra nada** sem configuração. No Inspector (aba *Locator*) use sempre
`locator('[data-test="..."]')`.

### Os locators prontos do Playwright (os mais usados)

| Locator | Encontra pelo... | Exemplo no Sauce Demo |
|---|---|---|
| `page.get_by_role("button", name="Login")` | papel do elemento (botão, link, caixa de texto...) + o nome que o usuário vê | botão Login |
| `page.get_by_placeholder("Username")` | texto de dica dentro do campo | campo de usuário |
| `page.get_by_label("...")` | rótulo (`<label>`) associado ao campo | (o Sauce Demo não usa rótulos) |
| `page.get_by_text("Products")` | texto visível | título da página |
| `page.get_by_alt_text("...")` | texto alternativo de imagens | imagem de um produto |
| `page.get_by_test_id("...")` | atributo de teste (padrão: `data-testid`) | ver o aviso acima |
| `page.locator("...")` | **CSS** ou **XPath** (tudo o que se vê no F12) | ver as tabelas abaixo |

### CSS: o básico e as combinações

| Quero... | CSS | Exemplo |
|---|---|---|
| só pela **tag** | `tag` | `page.locator("button")` (melhor dentro de outro locator: `cartao.locator("button")`) |
| pelo **id** | `#id` | `page.locator("#user-name")` |
| pela **classe** | `.classe` | `page.locator(".inventory_item")` |
| por **qualquer atributo** | `[atributo="valor"]` | `page.locator('[name="user-name"]')` |
| **tag + id** | `tag#id` | `page.locator("input#user-name")` |
| **tag + classe** | `tag.classe` | `page.locator("button.btn_inventory")` |
| **duas classes** no mesmo elemento | `.classe1.classe2` (sem espaço) | `page.locator(".submit-button.btn_action")` |
| **tag + atributo** | `tag[atributo="valor"]` | `page.locator('input[type="submit"]')` |
| **dois atributos** no mesmo elemento | `[a="x"][b="y"]` (sem espaço) | `page.locator('[type="submit"][value="Login"]')` |
| **classe + atributo** | `.classe[atributo="valor"]` | `page.locator('.form_input[name="password"]')` |
| atributo que **contém** um texto | `[atributo*="pedaço"]` | `page.locator('[class*="btn_inventory"]')` |
| atributo que **começa** com | `[atributo^="início"]` | `page.locator('[data-test^="add-to-cart"]')` (todos os "Add to cart") |
| atributo que **termina** com | `[atributo$="fim"]` | `page.locator('[data-test$="backpack"]')` |
| elemento **dentro** de outro (qualquer nível) | `pai filho` (com espaço) | `page.locator('.inventory_item .inventory_item_price')` |
| **filho direto** | `pai > filho` | `page.locator('.inventory_list > div')` |

**Atenção ao espaço:** `.a.b` (sem espaço) = **um** elemento com as duas classes. `.a .b` (com espaço) = elemento `.b` **dentro** de um `.a`.

**`#` e `.` são atalhos de atributo** (etapa 7.1). A tag sempre vem primeiro, e depois dela vem o "pedaço" que filtra:

| Atalho | É o mesmo que | Observação |
|---|---|---|
| `button#add-to-cart` | `button[id="add-to-cart"]` | o `#` só existe para o `id` |
| `button.btn_inventory` | `button[class~="btn_inventory"]` | o `.` só existe para a `class` |
| `input[type="submit"]` | (não tem atalho) | qualquer outro atributo usa `[ ]` |

**Cuidado com a `class` em colchetes:** um elemento pode ter **várias** classes (`class="btn btn_primary btn_small btn_inventory"`).
- `.btn_inventory` acha, porque procura **uma** classe no meio das outras.
- `[class="btn_inventory"]` **não** acha, porque exige o valor **inteiro**, igualzinho.
- `[class*="btn_inventory"]` acha, porque procura o **pedaço** de texto.

### XPath: as combinações mais comuns

O Playwright reconhece que é XPath quando o texto começa com `//`.

| Quero... | XPath |
|---|---|
| dois atributos | `page.locator("//input[@type='submit' and @value='Login']")` |
| um atributo **ou** outro | `page.locator("//input[@id='user-name' or @name='user-name']")` |
| classe que **contém** | `page.locator("//button[contains(@class, 'btn_inventory')]")` |
| pelo texto exato | `page.locator("//div[text()='Sauce Labs Backpack']")` |
| texto que contém | `page.locator("//div[contains(text(), 'Backpack')]")` |
| subir até um "pai" e descer de novo | `page.locator("//div[text()='Sauce Labs Backpack']/ancestor::div[@data-test='inventory-item']//button")` |

### O jeito Playwright de "subir e descer": `filter`

Em vez de subir com `ancestor`/`parent` no XPath, o Playwright faz **de fora para dentro**: acha o bloco certo e procura dentro dele.

```python
# Dos 6 cartões de produto, fica com o que TEM o texto "Sauce Labs Backpack" e, dentro dele, pega o preço
cartao = page.locator('[data-test="inventory-item"]').filter(has_text="Sauce Labs Backpack")
preco = cartao.locator('[data-test="inventory-item-price"]')
```

| Recurso | Para quê | Exemplo |
|---|---|---|
| `.filter(has_text="...")` | fica só com os que **contêm** aquele texto | cartão do produto pelo nome |
| `.filter(has=outro_locator)` | fica só com os que **contêm** aquele elemento | cartão que tem um botão "Remove" |
| `locator1.locator(...)` | procura **dentro** de outro locator | preço dentro do cartão |
| `.first` / `.last` | o primeiro / o último | `page.locator(".inventory_item").first` |
| `.nth(2)` | o terceiro (a contagem começa em 0) | `page.locator(".inventory_item").nth(2)` |
| `locator1.or_(locator2)` | elemento que atende **um ou o outro** (útil quando o mesmo elemento troca de atributo) | `botao_adicionar.or_(botao_remover)`: o botão "Add to cart"/"Remove" em qualquer estado |
| `locator1.and_(locator2)` | elemento que atende **os dois** locators ao mesmo tempo | `page.get_by_role("button").and_(page.locator(".btn_action"))` |

Prefira `filter` a `.nth()`: se a ordem dos itens mudar, o `.nth()` pega o elemento errado sem avisar.

**Quando o `data-test` muda de um elemento para outro** (etapa 7.6): a imagem da página de detalhes tem
`data-test="item-sauce-labs-backpack-img"`, `data-test="item-sauce-labs-bike-light-img"`... O pedaço que **não** muda
é o fim, então o projeto usa o CSS "termina com": `page.locator('[data-test$="-img"]')`.
Se um dia ele achar mais de um elemento, o *strict mode* (abaixo) avisa na hora.

### *Strict mode*: um locator que acha mais de um elemento (etapa 7.1)

Quando você manda **agir** (clicar, preencher) ou **conferir um elemento** (`to_have_text`, `to_be_visible`...)
e o locator encontra **mais de um**, o Playwright **para** com o erro `strict mode violation ... resolved to 3 elements`,
em vez de escolher um sozinho. É uma proteção: ele não adivinha qual você queria.
A mensagem lista os elementos encontrados, o que ajuda a corrigir.

Exceções: o que trata a **lista inteira** de propósito, como `to_have_count(6)`.

**O caso do projeto:** dentro do cartão do produto, `get_by_role("button")` achou **3** elementos:
o botão "Add to cart" e dois links (a imagem e o nome do produto). Os dois links são `<a>`, mas têm
`role="button"` no HTML. Para o `get_by_role`, o que vale é o **papel** (`role`), não a tag.
A correção foi procurar pela **tag** `<button>` (regra 4 do projeto, CSS):

```python
self.item(nome).locator("button")
```

Por que não o `data-test`? Ele muda com o produto **e** com o estado do botão
(`add-to-cart-sauce-labs-backpack` vira `remove-sauce-labs-backpack` depois do clique).

| O que ler | Onde |
|---|---|
| ⭐ Locators (todos os tipos, `filter`, `and_`) **[EN]** | https://playwright.dev/python/docs/locators |
| Outros seletores (CSS, XPath, texto) **[EN]** | https://playwright.dev/python/docs/other-locators |
| Seletores CSS, referência didática **[PT]** | https://developer.mozilla.org/pt-BR/docs/Web/CSS/CSS_selectors |

---

## 13. Nomes no Python: arquivo, classe, fixture e tipos

No projeto, a mesma palavra aparece em papéis diferentes (`login_page.py`, `LoginPage`, `login_page`).
Os nomes parecidos são uma **convenção**, não uma obrigação. Esta seção separa cada coisa.

### As "caixas" do Python

| Nome | O que é | Exemplos no projeto |
|---|---|---|
| **pacote** | uma **pasta** de módulos (tem um `__init__.py`) | `pages`, `utils`, `playwright` |
| **módulo** | um **arquivo** `.py` | `login_page.py`, `dados.py` |
| **biblioteca** | o que se **instala** com o pip; por dentro, é um ou mais pacotes | `playwright`, `pytest-bdd` |

O ponto no import funciona como a barra de pasta: `playwright.sync_api` = a parte `sync_api` **de dentro** do pacote `playwright`;
`pages.login_page` = o módulo `login_page.py` de dentro do pacote `pages`.

### Três coisas com nomes parecidos

| Onde aparece | O que é | Nome |
|---|---|---|
| `pages/login_page.py` | o **arquivo** (módulo) | `login_page` |
| `class LoginPage:` dentro dele | a **classe** (o "molde" da página) | `LoginPage` |
| `def login_page(page) -> LoginPage:` no `conftest.py` | a **fixture** (quem entrega a página pronta para o passo) | `login_page` |

**Convenção de escrita do Python (PEP 8):**

- arquivos, funções, fixtures e variáveis: **minúsculas com `_`** (`login_page`, `fazer_login`);
- classes: **cada palavra começando com maiúscula, sem `_`** (`LoginPage`, `ProdutosPage`).

Por isso o arquivo e a fixture "coincidem": os dois seguem a mesma regra e receberam o nome da classe que contêm ou entregam.

**A única regra obrigatória:** o **nome do parâmetro** no passo tem que ser **igual ao nome da fixture**.
É assim que o pytest sabe o que entregar. O resto é escolha.

### O mesmo código com nomes sem relação entre si

Arquivo `pages/tela_entrada.py`, classe `TelaDeLogin`, fixture `minha_tela`:

**`pages/tela_entrada.py`**

```python
class TelaDeLogin:
    def __init__(self, page): ...
    def abrir(self): ...
```

**`tests/conftest.py`**

```python
from pages.tela_entrada import TelaDeLogin
#          └── arquivo ─┘        └─ classe ┘


@pytest.fixture
def minha_tela(page: Page) -> TelaDeLogin:
#   └ fixture ┘                └─ classe ┘
    return TelaDeLogin(page)
```

**`tests/step_defs/test_login.py`**

```python
from pages.tela_entrada import TelaDeLogin


@given("que estou na página de login")
def abrir_pagina_de_login(minha_tela: TelaDeLogin):
#                         └ fixture ┘  └─ classe ┘
    minha_tela.abrir()
```

| Se mudar o nome do... | Precisa mudar também |
|---|---|
| **arquivo** | só as linhas de **import** (`from pages.tela_entrada import ...`) |
| **classe** | o import, o `return TelaDeLogin(page)` e os tipos depois dos `:` e do `->` |
| **fixture** | o **nome do parâmetro** em todos os passos que a usam e o uso dentro deles (`minha_tela.abrir()`) |

### Os sinais `:` e `->` (anotações de tipo)

```python
def login_page(page: Page) -> LoginPage:
```

- **`page: Page`**: o `:` diz o **tipo do parâmetro** ("o parâmetro `page` é um objeto da classe `Page`").
- **`-> LoginPage`**: o `->` diz o tipo que a função **devolve**.

No passo:

```python
def abrir_pagina_de_login(login_page: LoginPage):
#                         └─ nome ─┘  └─ tipo ┘
```

- **antes do `:`** = o **nome** do parâmetro (tem que ser o nome da fixture);
- **depois do `:`** = o **tipo**, a **classe** do objeto que vai chegar.

**Os tipos são opcionais.** Sem o `: LoginPage`, o teste roda igual. Eles servem para o VS Code saber que objeto é aquele
e autocompletar (`login_page.` → `abrir`, `fazer_login`). É por isso que o `test_login.py` importa o `LoginPage`:
para poder escrever o tipo, não para criar a página.

O `page: Page` segue a mesma lógica: `page` é o nome da fixture do pytest-playwright; `Page` é a classe, importada de `playwright.sync_api`.

### O que chega no passo

O passo **não recebe o arquivo inteiro**: recebe **um objeto** da classe `LoginPage`, com o que **essa classe** tem:
os locators (`campo_usuario`, `botao_login`...) e os métodos (`abrir`, `fazer_login`).

| O que ler | Onde |
|---|---|
| Classes (o `self`, o `__init__`, os métodos) **[PT]** | https://docs.python.org/pt-br/3/tutorial/classes.html |
| Módulos e pacotes **[PT]** | https://docs.python.org/pt-br/3/tutorial/modules.html |
| Convenções de nomes do PEP 8 **[EN]** | https://peps.python.org/pep-0008/#naming-conventions |
| Fixtures do pytest **[EN]** | https://docs.pytest.org/en/stable/how-to/fixtures.html |


### Aspas simples e duplas (etapa 6.1)

Para o Python, `'texto'` e `"texto"` são **a mesma coisa**. A escolha só importa quando o texto **tem aspas dentro**:
a aspa de fora precisa ser **diferente** da de dentro.

```python
# Certo: aspas simples por fora, duplas por dentro
@then(parsers.parse('devo ver a mensagem de erro "{mensagem}"'))

# Errado: o Python acha que o texto termina na segunda aspa dupla e dá SyntaxError
@then(parsers.parse("devo ver a mensagem de erro "{mensagem}""))
```

Sem aspas dentro do texto, o projeto usa aspas duplas (é o padrão do Ruff).

---

## 14. Evidências: o que é guardado, onde e por quanto tempo

| Tipo | Pasta | O que tem | Quando é gerado | O que fica guardado |
|---|---|---|---|---|
| **1. Investigação** | `test-results/` | foto (`test-failed-1.png`), vídeo (`video.webm`) e trace (`trace.zip`) | só nos cenários que **falharam** | só a **última execução**: a pasta é apagada no início de cada execução |
| **2. Execução** | `evidencias/PASSED/` e `evidencias/FAILED/` | print da página inteira no fim do cenário: `<ID>_<AAAA-MM-DD_HH-MM-SS>.png` | em **todo** cenário, passando ou falhando | o **mais recente de cada cenário**: rodar um cenário apaga só os prints antigos **dele** |
| **3. Registro** | ferramenta de gestão (Jira, Azure...) | evidência ligada a cada cenário pelo ID | pela esteira, depois da execução | o histórico, para sempre (**etapa 19**) |

As pastas `test-results/` e `evidencias/` **não vão para o Git** (`.gitignore`). Nas esteiras, elas viram **artefatos** de cada execução.

### Como funciona

- **Tipo 1:** opções do pytest-playwright no `addopts` do `pytest.ini`: `--screenshot only-on-failure`, `--video retain-on-failure`,
  `--tracing retain-on-failure` ("grava sempre, guarda só se falhar").
- **Tipo 2:** hooks do pytest-bdd no `tests/conftest.py`: `pytest_bdd_before_scenario` marca o cenário como `PASSED`;
  `pytest_bdd_step_error` e `pytest_bdd_step_func_lookup_error` trocam para `FAILED`; `pytest_bdd_after_scenario`
  (chamado sempre, passando ou falhando) tira o print e salva na pasta do status. O ID vem do nome do cenário (o texto antes do " - ").

### Comandos

| Objetivo | Comando completo |
|---|---|
| Abrir o trace de uma falha | `python -m playwright show-trace test-results\<nome-da-pasta>\trace.zip` |

Dica: digite `python -m playwright show-trace test-results\` e use **Tab** (próxima opção), **Shift+Tab** (anterior)
ou **Ctrl+Espaço** (lista todas); depois digite `t` e **Tab** para completar o `trace.zip`.
Sem o `trace.zip` no fim, o Trace Viewer abre com o erro `Could not load trace from ... traces.dir`.

### O que tem no Trace Viewer

| Parte | Para quê |
|---|---|
| Linha do tempo (em cima) | o tempo de cada ação; clique para ir até ela |
| *Actions* (esquerda) | a lista de ações (`goto`, `fill`, `click`, `expect`) |
| *Before* / *After* | a tela antes e depois de cada ação |
| *Locator* | testar um locator naquela tela |
| *Call* / *Log* / *Errors* | detalhes da ação, o que o Playwright esperou, o erro |
| *Console* | mensagens do **próprio site** (as do F12); erros de JavaScript aparecem aqui |
| *Network* | as chamadas que a página fez ao servidor |
| *Source* | o código do teste, na linha da ação |
| *Attachments* | arquivos ligados ao teste (ex.: downloads) |

### Próximos passos (no roteiro)

- **5.6 (feito):** relatórios e arquivos de resultado: ver a seção 15.
- **Etapas 15 e 16:** `test-results/`, `evidencias/` e o relatório guardados como artefatos de cada execução da esteira.
- **Etapa 19 (extra):** integração com o Jira: comentar a evidência em cada cenário pelo ID, via API.

| O que ler | Onde |
|---|---|
| ⭐ Trace Viewer **[EN]** | https://playwright.dev/python/docs/trace-viewer-intro |
| Opções de screenshot, vídeo e trace do plugin do pytest **[EN]** | https://playwright.dev/python/docs/test-runners |
| Hooks do pytest-bdd **[EN]** | https://pytest-bdd.readthedocs.io/en/stable/#hooks |
| `datetime` e os códigos de formatação (`%Y`, `%m`...) **[PT]** | https://docs.python.org/pt-br/3/library/datetime.html#strftime-and-strptime-format-codes |
| `pathlib`: `glob` e `unlink` **[PT]** | https://docs.python.org/pt-br/3/library/pathlib.html |

---

## 15. Relatórios: pytest-html, Allure e arquivos de resultado

O projeto gera **dois relatórios para pessoas** e **dois arquivos para ferramentas**, todos na mesma execução
(opções no `addopts` do `pytest.ini`).

| Saída | Para quem | Onde | Formato |
|---|---|---|---|
| **pytest-html** | pessoas (e-mail, anexo) | `reports/relatorio_<AAAA-MM-DD_HH-MM-SS>.html` | **um arquivo só**, com os prints dentro |
| **Allure** | pessoas (análise detalhada, passo a passo) | `allure-results/` (matéria-prima) → `allure-report/` (o site) | uma pasta (site) |
| **junit.xml** | ferramentas: Azure DevOps, Jenkins, GitHub Actions | `reports/junit.xml` | formato JUnit |
| **cucumber.json** | ferramentas: Xray (Jira) | `reports/cucumber.json` | formato Cucumber JSON |

### pytest-html

- Gerado sozinho em toda execução, com a data e a hora no nome (o `pytest_configure` do `conftest.py` troca o nome).
- Para abrir o mais recente:

```powershell
Start-Process (Get-ChildItem reports\*.html | Sort-Object LastWriteTime | Select-Object -Last 1)
```

- O print do fim de cada cenário entra pelo `conftest.py` (fixture `extras` do pytest-html, imagem em base64).
- Nos cenários que falham, o **pytest-playwright** anexa sozinho a foto da falha, o vídeo e o link do trace.
  O vídeo **não toca dentro do relatório** (testado no VS Code, no Chrome e no Opera): o HTML só aponta para o `.webm`
  da `test-results/`. Para ver o vídeo, abra o arquivo direto na pasta `test-results/`. Atenção: como a `test-results/`
  é apagada a cada execução, os links de vídeo e trace dos relatórios **antigos** deixam de funcionar.

**Quem cria cada arquivo, e quando** (tudo acontece no `python -m pytest`; os comandos `allure` não criam nenhum deles):

| Momento | O que acontece |
|---|---|
| durante a execução, a cada cenário que termina | o pytest anota o resultado (passou/falhou, tempo, erro); o adaptador do Allure grava um arquivo por cenário em `allure-results/` |
| no fim da execução (depois do último cenário) | cada plugin escreve o seu arquivo a partir das anotações: o próprio pytest escreve o `junit.xml`, o pytest-bdd escreve o `cucumber.json` e o pytest-html escreve o `relatorio_*.html` |
| depois, se você quiser | `allure serve` / `allure generate` **leem** a `allure-results/` e montam o site |

O `junit.xml` e o `cucumber.json` têm nome fixo: **cada execução sobrescreve** os da anterior.

### Allure

São duas peças: o **adaptador** Python (`allure-pytest-bdd`, no `requirements.txt`), que grava os resultados durante a execução,
e o **gerador** (`allure`, programa à parte), que transforma os resultados em relatório.

Instalar o gerador (uma vez por PC; precisa de Java 8 ou superior):

```powershell
npm install -g allure-commandline
allure --version
```

| Objetivo | Comando completo |
|---|---|
| Ver rápido (relatório temporário, sem histórico) | `allure serve allure-results` |
| Gerar o relatório numa pasta fixa | `allure generate allure-results -o allure-report --clean` |
| Abrir um relatório já gerado | `allure open allure-report` |

`serve` e `open` deixam o terminal "preso" enquanto o relatório está aberto: **Ctrl+C** para liberar.

**Relatório com histórico** (rodar a sequência inteira toda vez):

```powershell
python -m pytest
if (Test-Path allure-report\history) { Copy-Item -Recurse allure-report\history allure-results\ }
allure generate allure-results -o allure-report --clean
allure open allure-report
```

O que cada linha apaga e guarda:

| Passo | `allure-results/` | `allure-report/` |
|---|---|---|
| 1. `python -m pytest` (com `--clean-alluredir`) | **apagada** e preenchida com a execução atual | não muda (ainda é o relatório anterior, com o histórico) |
| 2. `Copy-Item ...` | recebe a pasta `history` **do relatório anterior** (de `allure-report` **para** `allure-results`) | não muda |
| 3. `allure generate ... --clean` | não muda | **apagada** e gerada de novo: execução atual + histórico anterior |

As duas pastas se limpam sozinhas: não precisa apagar nada à mão. O histórico também tem limite: o Allure 2 guarda os dados
dos **20 relatórios mais recentes** (até 20 colunas em cada gráfico). **Não apague a `allure-report/`** se quiser manter o histórico:
sem ela, o histórico começa do zero.

**Onde a execução atual aparece:** nas abas principais (visão geral, suítes, gráficos) e como o **último ponto** do gráfico de tendência.
A aba **Histórico** de um cenário lista as execuções **anteriores** (a atual é a que está na tela).

**Status no Allure:**

| Status | Cor | Significa |
|---|---|---|
| **Passed** | verde | passou |
| **Failed** | vermelho | uma verificação (`expect`) não bateu: possível **bug do sistema** |
| **Broken** | amarelo | o teste quebrou por outro motivo (passo inexistente, erro no código): problema **do teste** |
| **Skipped** | cinza | não executado (ex.: os passos depois de um passo que quebrou) |

As abas **Histórico** e **Tentativas** de um cenário só têm conteúdo quando há relatórios anteriores (histórico)
ou quando o teste é executado de novo automaticamente após falhar (tentativas).

### O que se acumula e o que se limpa sozinho

| Pasta | Comportamento | Precisa limpar à mão? |
|---|---|---|
| `test-results/` | apagada no início de cada execução | não |
| `evidencias/` | um print por cenário (o mais recente) | não |
| `allure-results/` | apagada no início de cada execução | não |
| `allure-report/` | apagada e gerada de novo a cada `allure generate --clean` | não (e não apague, se quiser o histórico) |
| `reports/relatorio_*.html` | **um arquivo novo por execução: acumula** | só se quiser liberar espaço |

Para apagar os relatórios HTML antigos:

```powershell
Remove-Item reports\relatorio_*.html
```

Todas essas pastas estão no `.gitignore`: nada disso vai para o GitHub.

### Outros comandos úteis

| Objetivo | Comando completo |
|---|---|
| Listar as fixtures que um arquivo de teste enxerga (com o arquivo de origem) | `python -m pytest --fixtures tests/step_defs/test_login.py` |
| O mesmo, **sem** gerar relatórios (recomendado para só listar) | `python -m pytest --fixtures tests/step_defs/test_login.py -o addopts=""` |

| O que ler | Onde |
|---|---|
| ⭐ pytest-html (opções, `extras`) **[EN]** | https://pytest-html.readthedocs.io/en/latest/ |
| ⭐ Allure com pytest-bdd **[EN]** | https://allurereport.org/docs/pytestbdd/ |
| Instalar o Allure Report **[EN]** | https://allurereport.org/docs/v2/install/ |
| Histórico e tendências do Allure **[EN]** | https://allurereport.org/docs/history-and-retries/ |
| JUnit XML no pytest (`--junitxml`) **[EN]** | https://docs.pytest.org/en/stable/how-to/output.html#creating-junitxml-format-files |
| `base64` **[PT]** | https://docs.python.org/pt-br/3/library/base64.html |

---

## 16. Passo e ação: o que vai no step_defs e o que vai no Page Object

Duas camadas, cada uma com um trabalho:

- **Passo** = a função com `@given`, `@when` ou `@then` (no `tests/step_defs/test_*.py` ou no `tests/conftest.py`).
  Representa a **frase do cenário**. Cuida dos **dados** (transforma a chave `STANDARD` em usuário e senha pelo YAML,
  separa uma lista `BACKPACK, BIKE_LIGHT`) e, no `Então`, faz a **conferência** com o `expect`.
- **Ação** = o método dentro da classe do Page Object (em `pages/`). Faz a **mecânica numa tela só**:
  preencher campo, clicar, abrir a página. Recebe os valores prontos e não sabe nada de Gherkin, de YAML nem de `expect`.

**Toda linha do cenário vira um passo.** Nem todo passo precisa de uma ação nova.

### O padrão pelas palavras do Gherkin

| Palavra | O que o passo costuma fazer | Precisa de ação? |
|---|---|---|
| **Dado** | prepara o estado inicial; pode juntar **várias** ações, até de telas diferentes | sim, uma ou mais |
| **Quando** | é a ação do usuário | quase sempre **uma** |
| **Então** | confere o resultado | **não**: usa o locator do Page Object direto no `expect` |
| **E** / **Mas** | **herda** a palavra do passo de cima (`E` depois de `Então` também é conferência) | igual à palavra herdada |

### Ideia 1: dois passos podem usar a mesma ação

```python
# Passo 1: os dados vêm do YAML, pela chave
@when(parsers.parse("faço login com o usuário {chave}"))
def fazer_login(login_page: LoginPage, chave: str):
    usuario = USUARIOS[chave]
    login_page.fazer_login(usuario["username"], usuario["senha"])

# Passo 2 (etapa 6.2): os dados vêm escritos direto no cenário
def digitar_usuario_e_senha(login_page: LoginPage, usuario: str, senha: str):
    login_page.fazer_login(usuario, senha)
```

| | Passo 1 | Passo 2 |
|---|---|---|
| De onde vêm usuário e senha? | do **YAML**, pela chave | **escritos** no cenário |
| O que ele chama no final? | `login_page.fazer_login(...)` | `login_page.fazer_login(...)` |

A diferença é só **de onde vêm os dados**. Na tela acontece a mesma coisa (preencher, preencher, clicar),
então existe **uma** ação e **dois** passos que a usam. Passo e ação **não são um para um**.

### Ideia 2: como decidir olhando um cenário que ainda não tem código

Exemplo: `Quando adiciono ao carrinho os produtos BACKPACK, BIKE_LIGHT`

1. **A frase muda a tela ou só confere?** Muda (clica em "Add to cart"), então precisa de uma **ação**.
   Se só conferisse (`Então`), bastaria o locator no `expect`.
2. **Em qual tela acontece?** Na lista de produtos, então a ação vai no **`ProdutosPage`**
   (por exemplo, `adicionar_ao_carrinho(nome_do_produto)`).
3. **O que fica no passo e o que fica na ação?** Pergunte: **isso é sobre dados ou sobre a tela?**
   - **Passo** (dados): recebe `"BACKPACK, BIKE_LIGHT"`, separa os dois, busca o nome de cada um no YAML
     e chama a ação **uma vez para cada produto**.
   - **Ação** (tela): recebe **um** nome e clica no "Add to cart" dele.

### Onde fica o passo: `test_*.py` ou `conftest.py`?

- Usado por **um** `.feature` só: no `tests/step_defs/test_<assunto>.py` desse `.feature`.
- Usado por **mais de um** `.feature`: no `tests/conftest.py`.

Exemplos do projeto que **mudaram de casa** quando outro arquivo passou a precisar deles:
a fixture `contexto` (etapa 7.3) e o passo `devo ver a lista de produtos` (etapa 7.6), os dois do `test_login.py` para o `conftest.py`.
Sem a mudança, o outro arquivo dá `StepDefinitionNotFoundError` (ou `fixture not found`), mesmo com o passo existindo:
um `test_*.py` **não enxerga** os passos de outro `test_*.py`.
Depois de mudar, apague os imports que ficaram sem uso no arquivo de origem.

### Um pedaço que aparece em todas as páginas: *component object* (etapa 7.6)

O cabeçalho (com o contador do carrinho) aparece no topo de **todas** as páginas depois do login. Ele não é uma página,
é um **pedaço** que se repete. Ganha uma classe própria, com o mesmo padrão de Page Object: `pages/cabecalho.py`,
classe `Cabecalho`, fixture `cabecalho` no `conftest.py`. No mercado, isso se chama *component object*.
E, como os passos do contador aparecem em `.feature` de várias pastas (produtos, carrinho, checkout), eles ficam no `conftest.py`.

### Nomes que dizem o que a coisa é

Um nome que confunde é um nome ruim, mesmo com o código certo. Exemplo do projeto (etapa 7.6): o botão "Add to cart"/"Remove"
da página de detalhes se chamava `botao_do_carrinho`, que parecia o **ícone do carrinho** do topo.
Virou `botao_adicionar_ou_remover`. Para renomear em todos os lugares de uma vez, no VS Code: clique no nome, **F2**,
digite o nome novo, Enter.

### Um passo genérico: `clico em "..."` (etapa 7.6)

```python
@when(parsers.parse('clico em "{botao}"'))
def clicar_no_botao(page: Page, botao: str):
    page.get_by_role("button", name=botao, exact=True).click()
```

- **Um passo para muitos botões:** a frase aparece 16 vezes em 5 `.feature` (`Back to products`, `Continue`, `Cancel`...).
  Fica no `conftest.py` e recebe o texto do botão como parâmetro.
- **`get_by_role("button", name=...)`:** "o **botão** cujo **nome** é este" (regra 2 do projeto). Para um botão, o nome é o texto dele.
- **`exact=True`:** sem ele, o `name=` procura **um pedaço** do nome, sem diferenciar maiúscula de minúscula.
  `name="Continue"` acharia também "**Continue** Shopping": com os dois na tela, daria *strict mode*;
  com só o "Continue Shopping" na tela, clicaria no botão **errado sem avisar**, o que é pior.
- **Exceção consciente à regra "locator mora no Page Object":** o passo serve para **qualquer** página e o locator
  é montado com o **texto que vem do cenário**. Não existe um locator fixo para guardar numa classe, por isso ele usa o `page` direto.

### Dentro do Page Object: no `__init__` ou num método? (etapa 7.1)

```python
class ProdutosPage:
    def __init__(self, page: Page):
        self.titulo = page.locator('[data-test="title"]')            # existe UMA vez na página
        self.itens = page.locator('[data-test="inventory-item"]')    # a lista inteira, sempre a mesma

    def preco_do_produto(self, nome: str):                            # depende de QUAL produto
        return self.item(nome).locator('[data-test="inventory-item-price"]')
```

- **No `__init__`:** o locator que é **sempre o mesmo**, não importa o cenário (o título, o campo de usuário,
  a lista inteira de cartões). Vira um atributo (`self.titulo`).
- **Num método:** o locator que **depende de um dado** (o preço **de qual** produto?). O método recebe o dado
  e devolve o locator pronto. É como uma palavra-chave com argumento no Robot.

Em qualquer um dos dois, o mesmo texto de locator (`'[data-test="inventory-item-price"]'`) deve aparecer **uma vez só**
na classe. Se ele começar a se repetir, é hora de guardá-lo num lugar só e reaproveitar.

Exemplo do projeto (etapa 7.4): o preço passou a ser usado em dois lugares, na lista de todos os preços
e no preço de um produto. Ele virou uma **constante** no topo do `produtos_page.py`
(nome em MAIÚSCULAS = "isto não muda", como o `PASTA_EVIDENCIAS`):

```python
PRECO = '[data-test="inventory-item-price"]'

class ProdutosPage:
    def __init__(self, page: Page):
        self.precos = page.locator(PRECO)                  # todos os preços

    def preco_do_produto(self, nome: str):
        return self.item(nome).locator(PRECO)              # o preço de um produto
```

| O que ler | Onde |
|---|---|
| ⭐ Page Object Model no Playwright Python **[EN]** | https://playwright.dev/python/docs/pom |
| O conceito de Page Object (Martin Fowler) **[EN]** | https://martinfowler.com/bliki/PageObject.html |
| Como escrever um bom Gherkin **[EN]** | https://cucumber.io/docs/bdd/better-gherkin/ |

---

## 17. VS Code: ensinar os parâmetros dos passos (customParameters)

A extensão Cucumber compara cada linha do `.feature` com o texto dos decorators (`@given`, `@when`, `@then`).
Ela **não sabe** o que é `{chave}` ou `{mensagem}`: para ela, isso seria um texto literal e nada casaria
(sublinhado amarelo). O `customParameters`, no `.vscode/settings.json`, diz **o que cada `{nome}` aceita**,
escrito como expressão regular.

**Regra do projeto:** todo parâmetro novo em `parsers.parse` (ou `parsers.re`) ganha uma entrada aqui.

```json
    "cucumberautocomplete.customParameters": [
        {
            "parameter": "{chave}",
            "value": "(?:[A-Z_]+|<\\w+>)"
        },
        {
            "parameter": "{mensagem}",
            "value": "[^\"]*"
        },
        {
            "parameter": "(?P<",
            "value": "(?<"
        }
    ],
```

Os outros parâmetros do projeto (`{texto}`, `{opcao}`, `{chaves}`, `{quantidade:d}`) seguem a mesma ideia:
entre aspas na frase → `[^\"]*`; chaves do YAML separadas por vírgula → `[A-Z_, ]+`; número → `\\d+` (dígitos).
O texto do `"parameter"` é **igual** ao do decorator, inclusive com o `:d`.

### Os dois ajustes para o `parsers.re` (etapa 6.2)

Um passo escrito com `parsers.re(r'... (?P<usuario>[^"]*) ...')` ficava com sublinhado amarelo por dois motivos:

1. **O `r` antes das aspas.** A extensão esperava as aspas logo depois do `parsers.re(`. Solução: no
   `gherkinDefinitionPart`, um `r?` no fim ("pode ter um `r` aqui, ou não"):
   `"@(given|when|then)\\((?:parsers\\.(?:parse|re)\\()?r?"`
2. **O `(?P<nome>`.** É o jeito do **Python** de dar nome a um grupo. A extensão roda em **JavaScript**, que escreve
   `(?<nome>`, sem o `P`, e dá erro com o `(?P<`. Solução: o item `"(?P<"` → `"(?<"` no `customParameters`,
   que troca um pelo outro antes de a extensão ler o passo.

O `customParameters` não serve só para `{nome}`: ele troca **qualquer pedaço de texto** do passo antes de a extensão comparar.

### Por que o `{chave}` é mais detalhado que o `{mensagem}`

O que decide é **o que está em volta** do parâmetro na frase.

- **`{mensagem}` fica entre aspas:** `devo ver a mensagem de erro "{mensagem}"`. As aspas já marcam onde ele começa
  e onde termina, então basta dizer "qualquer coisa que não seja aspa": `[^"]*`.
  Isso cobre o texto escrito (`"Epic sadface: ..."`) **e** o `"<mensagem>"` do Esquema, porque nenhum dos dois tem aspas dentro.
- **`{chave}` fica solto, sem aspas:** `faço login com o usuário {chave}`. Não há nada marcando o limite,
  então descrevemos **o formato** de uma chave válida:
  - `[A-Z_]+` = letras maiúsculas e `_` (`STANDARD`, `PERFORMANCE_GLITCH`): o jeito que as chaves estão no YAML;
  - `<\w+>` = uma palavra entre `<` e `>`: o `<usuario>` do Esquema. A extensão lê o `.feature` **como está escrito**,
    antes de o pytest-bdd trocar o `<usuario>` pelo valor da tabela, por isso ele também precisa ser aceito;
  - `(?: ... | ... )` = "um **ou** outro", sem criar grupo de captura (com grupo de captura a extensão se perde).

**Vantagem do formato rígido:** se alguém escrever `faço login com o usuário standard` (minúsculo), o VS Code
já marca de amarelo, antes de rodar. É um aviso adiantado de que a chave não existe no YAML.

**Atenção:** isso é **só o VS Code**. Quem roda o teste é o pytest-bdd, que usa o `{chave}` do `parsers.parse`
(esse aceita qualquer texto). O `customParameters` não muda o resultado dos testes, só o aviso no editor.

### Os símbolos que aparecem nesses valores

| Símbolo | Significado | Exemplo |
|---|---|---|
| `[ ]` | **um** caractere entre os listados | `[A-Z_]` = uma letra maiúscula ou `_` |
| `[^ ]` | **um** caractere que **não** está na lista | `[^"]` = qualquer caractere menos aspas |
| `+` | **uma ou mais** vezes | `[A-Z_]+` = `STANDARD` |
| `*` | **zero ou mais** vezes (aceita vazio) | `[^"]*` = qualquer texto sem aspas, até vazio |
| `\w` | letra, número ou `_` | `<\w+>` = `<usuario>` |
| `\|` | **ou** | `A\|B` |
| `(?: )` | agrupa sem capturar | `(?:A\|B)` |
| `\\` e `\"` | dentro do JSON, a barra e as aspas precisam ser **escapadas** (o JSON guarda `\\w` e o VS Code lê `\w`) | `"<\\w+>"` |

Depois de mudar o `settings.json`, se o amarelo não sumir: `Ctrl+Shift+P` → *Reload Window*.

| O que ler | Onde |
|---|---|
| Extensão Cucumber (Gherkin) Full Support, opções **[EN]** | https://marketplace.visualstudio.com/items?itemName=alexkrechik.cucumberautocomplete |
| Expressões regulares no Python **[PT]** | https://docs.python.org/pt-br/3/howto/regex.html |

---

## 18. Asserções: as conferências do Playwright (expect)

As conferências ficam **sempre no passo** (`Então`), nunca no Page Object. O `expect` **espera** até a condição
ficar verdadeira (por padrão, até **5 segundos**) e só depois falha. É isso que deixa o teste estável sem `sleep`.

| Conferência | O que confere | Onde usamos |
|---|---|---|
| `expect(page).to_have_url(re.compile(r"/inventory\.html$"))` | o endereço da página (aqui, terminando em `/inventory.html`) | `devo ver a lista de produtos` |
| `expect(locator).to_have_text("Products")` | o **texto** do elemento | `devo ver a lista de produtos`, `devo ver a mensagem de erro` |
| `expect(locator).to_be_visible()` | o elemento **está aparecendo** na tela | `devo continuar na página de login` (o botão de Login continua visível) |
| `expect(locator).to_have_attribute("alt", "Sauce Labs Backpack")` | o **valor de um atributo** do elemento (aqui, o texto alternativo da imagem) | `a página de detalhes deve mostrar ... a imagem` |
| `expect(page).to_have_url(re.compile(rf"/inventory-item\.html\?id={id_do_produto}$"))` | a URL com um **valor que muda** (o `id` do produto), montada com `rf` (seção 19) | `devo estar na página de detalhes do produto ...` |
| `expect(locator).to_have_count(6)` | **quantos** elementos o locator achou | `a lista deve mostrar todos os produtos...` (com `len(PRODUTOS)`) |
| `expect(locator).to_have_text(["A", "B", ...])` | com uma **lista**: a **quantidade**, a **ordem** e o **texto** de cada elemento, tudo de uma vez | `os produtos devem estar na ordem ...` |

Para conferir o contrário, troque o `to_` por `not_to_`: `expect(locator).not_to_be_visible()`.

### Conferir × ler (etapa 7.4)

| Para... | Use | Espera? |
|---|---|---|
| **conferir** como a tela está | `expect(...)` | **sim**, até o `timeout` |
| **ler e guardar** um valor da tela | `locator.all_inner_texts()` (lista com o texto de cada elemento), `locator.inner_text()` (o texto de um) | **não**: lê o que está na tela naquele instante |

Só leia quando tiver certeza de que a tela já carregou (no projeto, o `Dado que estou logado...` já esperou).

### Mudar o tempo de espera de uma conferência: `timeout` (etapa 6.3)

```python
expect(produtos_page.titulo).to_have_text("Products", timeout=10_000)
```

- O tempo é em **milissegundos**: `10_000` = 10 segundos. O `_` só facilita a leitura (`10_000` e `10000` são o mesmo número).
- Vale **só para aquela linha**. As outras continuam com os 5 segundos do padrão.
- **Não deixa o teste mais lento quando passa:** o `expect` termina **assim que** a condição acontece.
  Os 10 s são o **limite**. A diferença só aparece quando **falha** (desiste em 10 s em vez de 5 s).
- Use com motivo, e escreva o motivo num comentário. No projeto: o `performance_glitch_user` às vezes passa
  dos 5 s, e 10 s é o limite que a US01-CA10 aceita para o login. Aumentar o tempo "até passar", sem motivo,
  esconde problema real.

### `expect` × `assert`

| | `expect(...)` (Playwright) | `assert` (Python) |
|---|---|---|
| Para conferir | coisas **da página**: texto, URL, elemento visível | **valores** que já estão prontos: um número, um texto numa variável |
| Espera? | **sim**, até o `timeout` | **não**: confere na hora |
| Exemplo | `expect(locator).to_have_text("Products")` | `assert duracao <= 10, "mensagem se falhar"` |

O texto depois da vírgula do `assert` é a mensagem que aparece quando ele falha.

| O que ler | Onde |
|---|---|
| ⭐ Asserções do Playwright (lista completa) **[EN]** | https://playwright.dev/python/docs/test-assertions |

---

## 19. Parâmetros nos passos: parsers.parse e parsers.re

Os dois servem para **recortar pedaços da frase** do cenário e entregar à função como parâmetros.

| | `parsers.parse` | `parsers.re` |
|---|---|---|
| Como marca o pedaço | `{usuario}` | `(?P<usuario>[^"]*)` |
| Quem decide o que aceitar | o próprio parse (**pelo menos 1 caractere**) | **você**, escrevendo a regra |
| Aceita texto vazio? | **não** | sim, se a regra tiver `*` |
| Quando usar | **quase sempre** (é mais fácil de ler) | quando o parse não dá conta (por exemplo, campo vazio) |

### Só números: `{nome:d}` (etapa 7.6)

```python
@then(parsers.parse("o contador do carrinho deve ser {quantidade:d}"))
def ver_contador_do_carrinho(cabecalho: Cabecalho, quantidade: int):
    expect(cabecalho.contador_do_carrinho).to_have_text(str(quantidade))
```

O `:d` faz **duas** coisas:

1. **Filtra:** só casa se ali tiver **dígitos**. Sem ele, o `{quantidade}` também casaria com a frase
   "o contador do carrinho deve ser **igual à quantidade de produtos do catálogo**" (o `{}` do parse aceita qualquer texto),
   e o pytest-bdd poderia usar o passo errado.
2. **Converte:** entrega o valor já como **número inteiro** (`int`). Por isso, para o `to_have_text`, que compara texto,
   o passo converte de volta com `str(quantidade)`.

### O passo do projeto (etapa 6.2)

```python
@when(parsers.re(r'digito o usuário "(?P<usuario>[^"]*)" e a senha "(?P<senha>[^"]*)" e clico em Login'))  # fmt: skip
def digitar_usuario_e_senha(login_page: LoginPage, usuario: str, senha: str):
    login_page.fazer_login(usuario, senha)
```

Lendo cada parte nova:

- **`r'...'`** (*raw string*, texto cru): o Python deixa o texto exatamente como está escrito, sem tratar a barra `\`
  como especial. Expressão regular usa muita barra, então a regra é **sempre** usar `r` com ela
  (como no `re.compile(r"/inventory\.html$")`).
- **`rf'...'`** (etapa 7.6): os dois prefixos **juntos**. O `r` deixa as barras como estão (o `\.` chega inteiro
  à expressão regular, que entende "um ponto de verdade"); o `f` troca o `{variavel}` pelo valor.
  Exemplo: `rf"/inventory-item\.html\?id={id_do_produto}$"` vira `/inventory-item\.html\?id=4$` para a mochila.
  Quem **interpreta** a expressão regular é o `re.compile`; o `r` só garante que ela chegue sem as barras alteradas.
- **`[^"]*`**: qualquer texto sem aspas, **inclusive vazio** (o `*` é "zero ou mais"; com `+`, "um ou mais", o vazio seria recusado).
- **`( ... )`**: guarda o pedaço que casou.
- **`?P<usuario>`**: dá um **nome** ao pedaço guardado. O nome tem que ser **igual** ao do parâmetro da função:
  é assim que o pytest-bdd sabe que esse pedaço vai para o `usuario`.
- **`# fmt: skip`**: recado para o **Ruff** não quebrar essa linha em várias ao salvar. Quebrada, a extensão do VS Code
  não consegue ler o texto do passo e o `.feature` fica com sublinhado amarelo. Use só em decorator de passo comprido.

### Por que o parse não serviu (o experimento da 6.2)

Antes de procurar o passo, o pytest-bdd **troca** o `<usuario>` e o `<senha>` pelos valores da linha da tabela.
No CA04 as células estão vazias, então a frase vira `digito o usuário "" e a senha "" e clico em Login`.
Com `parsers.parse`, o `{usuario}` não casa com nada entre as aspas, e o resultado foi:
CA04, CA05 e CA06 com `StepDefinitionNotFoundError`; CA07, CA08 e CA09 passando (todos têm algo nos dois campos).

| O que ler | Onde |
|---|---|
| ⭐ Parsers do pytest-bdd (parse, re...) **[EN]** | https://pytest-bdd.readthedocs.io/en/stable/#step-arguments |
| Expressões regulares no Python **[PT]** | https://docs.python.org/pt-br/3/howto/regex.html |
| Strings cruas (`r'...'`) **[PT]** | https://docs.python.org/pt-br/3/reference/lexical_analysis.html#string-and-bytes-literals |
| `# fmt: skip` no Ruff **[EN]** | https://docs.astral.sh/ruff/formatter/#format-suppression |

---

## 20. Medir tempo e passar dados entre passos (fixture contexto)

Usados no **US01-CA10** (etapa 6.3): o login do `performance_glitch_user` em até 10 segundos.

### Medir tempo: `time.perf_counter()`

É um cronômetro: cada chamada devolve um número em **segundos**. O número sozinho não significa nada;
o que importa é a **diferença** entre duas chamadas.

```python
import time

inicio = time.perf_counter()               # aperta o cronômetro
# ... alguma coisa demorada ...
duracao = time.perf_counter() - inicio     # quanto tempo passou, em segundos
print(f"Tempo: {duracao:.2f} s")           # :.2f = mostra com 2 casas decimais (5.4321 vira 5.43)
```

A linha do tempo do CA10:

```
Quando faço login com o usuário PERFORMANCE_GLITCH  → anota o INÍCIO e clica em Login
Então devo ver a lista de produtos                  → espera o título "Products" aparecer (até 10 s)
E o login deve levar no máximo 10 segundos          → pega o tempo AGORA e subtrai o início
```

### Passar um dado de um passo para outro: a fixture `contexto`

Uma variável criada dentro de uma função **some** quando a função termina. Então o início, anotado no
passo do `Quando`, não chegaria sozinho ao passo do `E`. A solução é uma fixture que devolve um **dicionário vazio**:

```python
@pytest.fixture
def contexto():
    """Caderno de anotações do cenário: um passo guarda, outro passo lê."""
    return {}
```

- Dentro de **um cenário**, o pytest cria a fixture **uma vez** e entrega **o mesmo dicionário** a todo passo
  que pede `contexto`. Um passo **escreve** (`contexto["inicio_do_login"] = ...`), outro **lê** (`contexto["inicio_do_login"]`).
- No **cenário seguinte**, a fixture é criada de novo e o dicionário nasce **vazio**: uma anotação nunca vaza
  de um cenário para outro. Por isso **não é** uma variável global (uma global continuaria com o valor do cenário anterior).
- Só recebe o dicionário o passo que **pede** `contexto` no parâmetro.
- Nasceu no `test_login.py` (só o login usava). Na etapa 7.3, o `test_produtos.py` também passou a usar,
  e ela **mudou para o `conftest.py`**, pela regra da seção 16.
- É o mesmo papel do contexto compartilhado entre passos do Cucumber Java com PicoContainer.

### Onde o tempo aparece

O pytest **guarda** tudo o que o teste imprime com `print`, e os relatórios mostram:

| Onde | Como ver |
|---|---|
| Terminal | `python -m pytest -k "us01ca10" -v -rA` → seção `PASSES` |
| pytest-html | clicar na linha do CA10 → `Captured stdout call` |
| Allure | abrir o CA10 → anexo `stdout` |

No Allure também dá para ver **quanto tempo levou cada passo**, ao lado do nome dele (em *Test body*).
Útil para descobrir **em qual passo** está a demora.

| O que ler | Onde |
|---|---|
| `time.perf_counter` **[PT]** | https://docs.python.org/pt-br/3/library/time.html#time.perf_counter |
| Formatação de números no f-string (`:.2f`) **[PT]** | https://docs.python.org/pt-br/3/tutorial/inputoutput.html#formatted-string-literals |
| ⭐ Fixtures: uma por teste, compartilhada pelos passos **[EN]** | https://docs.pytest.org/en/stable/how-to/fixtures.html |
| `assert` no pytest **[EN]** | https://docs.pytest.org/en/stable/how-to/assert.html |

---

## 21. Listas e dicionários: for, split e append

Usados na etapa 7 (produtos). Os dados do catálogo vêm do `data/produtos.yaml`, e o `utils/dados.py` entrega
o `PRODUTOS`: um **dicionário** em que a chave é `BACKPACK`, `BIKE_LIGHT`... e o valor é outro dicionário
com `nome`, `preco` e `descricao`.

### Passar por todos os itens de um dicionário: `for` + `.values()`

```python
for produto in PRODUTOS.values():      # .values() entrega só os VALORES, um por vez
    print(produto["nome"])              # Sauce Labs Backpack, depois Sauce Labs Bike Light, ...
```

| Comando | Entrega |
|---|---|
| `PRODUTOS.values()` | só os valores (os dicionários com nome, preço, descrição) |
| `PRODUTOS.keys()` | só as chaves (`BACKPACK`, `BIKE_LIGHT`...) |
| `PRODUTOS.items()` | os dois juntos: `for chave, produto in PRODUTOS.items():` |
| `len(PRODUTOS)` | a **quantidade** de itens (6) |

Use `len(...)` em vez de escrever o número à mão: se o catálogo mudar, o teste acompanha.

### Transformar um texto numa lista: `split`

```python
"ONESIE, BACKPACK".split(", ")     # resultado: ["ONESIE", "BACKPACK"]
"ONESIE, BACKPACK".split(",")      # resultado: ["ONESIE", " BACKPACK"]  ← espaço DENTRO das aspas
```

O separador tem que ser **exatamente** o que está no texto. No `.feature`, as chaves estão separadas por
**vírgula e espaço**, então o separador é `", "`. Com só a vírgula, o segundo pedaço vem com um espaço na frente,
e `PRODUTOS[" BACKPACK"]` dá erro (`KeyError`: essa chave não existe).

### Montar uma lista: `[]` + `append`

```python
nomes_esperados = []                                   # 1. começa vazia
for chave in chaves.split(", "):                       # 2. para cada chave...
    nomes_esperados.append(PRODUTOS[chave]["nome"])    # 3. ...acrescenta o nome no FIM da lista
```

Como o `append` sempre acrescenta no fim, a lista final fica **na mesma ordem** das chaves.

### Ordenar: `sorted`, `reverse` e `key` (etapa 7.4)

```python
sorted(nomes)                                    # nova lista, A a Z
sorted(nomes, reverse=True)                      # nova lista, Z a A
sorted(precos, key=preco_em_numero)              # ordena PELO número, devolve os textos
```

| | `sorted(lista)` | `lista.sort()` |
|---|---|---|
| A lista original | fica **igual** | é **alterada** |
| Devolve | uma **lista nova**, ordenada | nada (`None`) |

**Texto não ordena como número.** O `sorted` compara texto letra por letra, como num dicionário:
`sorted(["$29.99", "$7.99", "$49.99"])` dá `["$29.99", "$49.99", "$7.99"]` (o `"4"` vem antes do `"7"`).

**O `key=`** recebe uma **função** (sem parênteses: o `sorted` a chama para cada item, só para comparar).
A lista devolvida continua com os itens **originais**:

```python
def preco_em_numero(texto: str) -> float:
    """Transforma o preço da tela em número: "$29.99" vira 29.99."""
    return float(texto.replace("$", ""))
```

- `texto.replace("$", "")`: troca todo `"$"` por nada (apaga o `$`).
- `float(...)`: transforma o texto `"29.99"` no **número** 29.99 (`float` = número com casas decimais).

| O que ler | Onde |
|---|---|
| ⭐ Listas e dicionários (tutorial oficial) **[PT]** | https://docs.python.org/pt-br/3/tutorial/datastructures.html |
| `split` e outros métodos de texto **[PT]** | https://docs.python.org/pt-br/3/library/stdtypes.html#str.split |
| `for` **[PT]** | https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements |
| Como ordenar (`sorted`, `key`, `reverse`) **[PT]** | https://docs.python.org/pt-br/3/howto/sorting.html |

---

## 22. Selects, alertas do navegador e funções entregues a outro

Usados na etapa 7.3 (ordenação).

### Escolher uma opção num `<select>`: `select_option`

```python
self.ordenacao.select_option(label="Name (Z to A)")
```

| Jeito | Escolhe pela... | Exemplo |
|---|---|---|
| `select_option(label="...")` | **texto que aparece na tela** | `label="Name (Z to A)"` (o projeto usa este: é o texto do `.feature`) |
| `select_option(value="...")` | atributo `value` da opção, no HTML | `value="za"` |
| `select_option(index=...)` | posição (começa em 0) | `index=1` |

Escolher a opção que **já está** selecionada não muda nada: o site só reage quando a opção **muda**.

### Alerta do navegador: `page.on("dialog", ...)`

O alerta é a janelinha do **próprio navegador** (com botão OK). Ele não faz parte da página, então nenhum locator o encontra.
Por padrão, o Playwright **fecha o alerta sozinho, sem avisar ninguém**. Para saber que ele apareceu,
pede-se ao Playwright: "**quando** aparecer, chame esta função":

```python
contexto["alertas"] = []

def guardar_alerta(alerta):                      # o Playwright entrega o alerta aqui
    contexto["alertas"].append(alerta.message)   # anota o texto
    alerta.accept()                               # clica em OK (obrigatório: senão a página trava)

page.on("dialog", guardar_alerta)                 # ANTES da ação que pode abrir o alerta
produtos_page.ordenar_por(opcao)
```

- **`"dialog"`** é o nome do evento: "abriu uma janela do navegador" (alerta, confirmação, pergunta).
- **A ordem importa:** o `page.on` vem **antes** da ação. Depois, o alerta já teria sido fechado sozinho, sem ninguém anotar,
  e o teste passaria sem ver o defeito (**falso positivo**).
- **Por que a função fica dentro do passo:** ela precisa enxergar o `contexto` **deste cenário**.
  Uma função criada dentro de outra enxerga as variáveis de quem a criou.
- **`alerta.accept()`**: ao assumir o alerta com o `page.on`, o Playwright para de fechá-lo sozinho. Quem assumiu, fecha.

### Entregar uma função (sem parênteses) × chamar a função (com parênteses)

| Escrito assim | O que acontece |
|---|---|
| `guardar_alerta()` | **chama agora**. Aqui daria erro: falta o alerta, que ainda nem existe. |
| `guardar_alerta` | **entrega** a função para outro chamar **depois**, na hora certa |

O `page.on("dialog", guardar_alerta)` **entrega** a função ao Playwright. Ele a chama quando o alerta aparecer,
passando o alerta como **primeiro argumento**. É a mesma ideia dos hooks (seção 14 e etapa 5): você escreve, outro chama.
A diferença: nos hooks, o pytest acha a função **pelo nome**; aqui, você **entrega** a função.

### O nome do parâmetro é livre (diferente das fixtures)

| Quem chama | Como liga o valor ao parâmetro | O nome importa? |
|---|---|---|
| **pytest**, numa fixture ou num passo | pelo **nome** (`login_page` recebe a fixture `login_page`) | **sim** |
| **Playwright**, numa função entregue com `page.on` | pela **posição** (o 1º argumento é o alerta) | **não**: `alerta`, `dialog`, `janela`... tanto faz |

A documentação do Playwright chama esse objeto de `Dialog`. O projeto usa `alerta` para ficar em português.

| O que ler | Onde |
|---|---|
| ⭐ Alertas e janelas do navegador (*dialogs*) **[EN]** | https://playwright.dev/python/docs/dialogs |
| `select_option` **[EN]** | https://playwright.dev/python/docs/input#select-options |
| Funções no Python (definir, chamar, entregar) **[PT]** | https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions |

---

## 23. Defeitos conhecidos: a tag @falha_esperada e o xfail

Usado na etapa 7.5. Os cenários descrevem o comportamento **correto**. Quando o site tem um defeito **conhecido**
(OBS-01 a OBS-03 do `docs/requisitos.md`), o cenário ganha a tag `@falha_esperada`, e o pytest passa a tratá-lo
como **falha esperada** (*xfail*, de *expected failure*).

### Por que não deixar como falha comum

Com as falhas conhecidas aparecendo como `FAILED`, a execução fica **sempre vermelha**: um erro **novo** se esconde
no meio das falhas de sempre, ou o time se acostuma a ignorar o vermelho.

### O que muda com o `xfail(strict=True)`

| O cenário com a tag... | Resultado | Deixa a execução vermelha? |
|---|---|---|
| **falha** (o defeito continua lá) | `XFAIL`, com o motivo | **não** |
| **passa** (o defeito foi corrigido) | `FAILED` com `[XPASS(strict)]` | **sim**: é o aviso para **revisar o cenário** |

Quando aparecer um `XPASS(strict)`: confirme que o site foi corrigido e **tire a tag** do cenário no `.feature`
(no nosso caso, mudar a linha do usuário para o bloco de Exemplos "sem defeito").

### Como a tag vira `xfail` (no `tests/conftest.py`)

```python
def pytest_collection_modifyitems(items):
    for item in items:                                      # para cada teste coletado...
        if item.get_closest_marker("falha_esperada"):       # ...se ele tem a tag...
            item.add_marker(                                 # ...ganha também o xfail
                pytest.mark.xfail(
                    reason="Defeito conhecido do site (docs/requisitos.md, OBS-01 a OBS-03)",
                    strict=True,
                )
            )
```

- **`pytest_collection_modifyitems`**: hook do **pytest**. Depois de **coletar** os testes, ele chama essa função com a
  lista de **todos** (`items`), para você mudar o que quiser antes de rodar.
- **`item.get_closest_marker("falha_esperada")`**: devolve o marker, se o teste tem a tag; senão, devolve **`None`** ("nada").
- **`if` com `None`**: para o `if`, `None` conta como **falso**. Também contam como falso: `0`, `""` (texto vazio) e `[]` (lista vazia).
  Qualquer outra coisa conta como verdadeiro.
- **A tag continua filtrando:** `python -m pytest -m falha_esperada -v` roda só os defeitos conhecidos.

**Por que não o hook `pytest_bdd_apply_tag` do pytest-bdd?** No código-fonte do pytest-bdd 9, as tags escritas em cima
dos **Exemplos** (o nosso caso) não passam por esse hook. O `pytest_collection_modifyitems` olha o marker depois
que tudo foi montado, então funciona com a tag em qualquer lugar.

### Como cada lugar mostra o *xfail*

| Onde | Como aparece | Cuidado |
|---|---|---|
| Terminal | `XFAIL (motivo)` na linha do teste; no fim, `8 xfailed` | — |
| pytest-html | resultado **XFailed** (laranja); no topo, o contador **Expected failures**; o filtro **Unexpected passes** é o *XPASS* | — |
| Allure | status **Skipped** (cinza), com `XFAIL` e o motivo no topo; no *Test body*, o passo que falhou em vermelho e os seguintes em cinza | **Skipped** no Allure aqui **não** quer dizer "não rodou": quer dizer "falha esperada". Confira a mensagem `XFAIL` |
| `junit.xml` (esteiras) | conta como **skipped** | o Jenkins e o GitHub Actions vão mostrar esses cenários como "pulados" |

O print da evidência continua sendo tirado e vai para `evidencias\FAILED`, porque o cenário **falhou** de verdade.

**Custo:** o cenário em *xfail* roda inteiro até falhar. Se ele falha num `expect`, espera o `timeout` (5 s) antes.
Por isso os defeitos conhecidos deixam a execução mais lenta.

| O que ler | Onde |
|---|---|
| ⭐ `skip` e `xfail` no pytest **[EN]** | https://docs.pytest.org/en/stable/how-to/skipping.html |
| Hook `pytest_collection_modifyitems` **[EN]** | https://docs.pytest.org/en/stable/reference/reference.html#pytest.hookspec.pytest_collection_modifyitems |
| Valores verdadeiros e falsos no Python **[PT]** | https://docs.python.org/pt-br/3/library/stdtypes.html#truth-value-testing |
