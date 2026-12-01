"""Fixtures e passos compartilhados por todos os arquivos de teste.

Objetivo: fixtures dos Page Objects, passos usados por mais de um .feature, hooks das evidências
  e o nome do relatório com data e hora.
Atualizar quando: criar um Page Object novo (ganha uma fixture aqui), um passo passar a ser usado em mais de
  um .feature (sai do test_*.py e vem para cá), ou mudar algo nas evidências ou nos relatórios.

O pytest carrega este arquivo sozinho (o nome conftest.py é obrigatório).
Tudo o que estiver aqui pode ser usado em qualquer arquivo dentro de tests/, sem import.
"""

import base64
import re
from datetime import datetime
from pathlib import Path

import allure
import pytest
import pytest_html
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, then, when

from pages.cabecalho import Cabecalho
from pages.detalhes_page import DetalhesPage
from pages.login_page import LoginPage
from pages.produtos_page import ProdutosPage
from utils.dados import USUARIOS

# ---------- Fixtures: as páginas, prontas para usar nos passos ----------


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def produtos_page(page: Page) -> ProdutosPage:
    return ProdutosPage(page)


@pytest.fixture
def detalhes_page(page: Page) -> DetalhesPage:
    return DetalhesPage(page)


@pytest.fixture
def cabecalho(page: Page) -> Cabecalho:
    return Cabecalho(page)


@pytest.fixture
def contexto():
    """Caderno de anotações do cenário: um passo guarda, outro passo lê."""
    return {}


# ---------- Passos usados por várias funcionalidades ----------


@given(parsers.parse("que estou logado com o usuário {chave}"))
def estar_logado(login_page: LoginPage, produtos_page: ProdutosPage, chave: str):
    usuario = USUARIOS[chave]
    login_page.abrir()
    login_page.fazer_login(usuario["username"], usuario["senha"])
    # Espera até 10 s (o padrão é 5 s): o performance_glitch_user às vezes demora mais que 5 s
    # para entrar, e 10 s é o limite aceito para o login (US01-CA10).
    expect(produtos_page.titulo).to_have_text("Products", timeout=10_000)


@then(parsers.parse("o contador do carrinho deve ser {quantidade:d}"))
def ver_contador_do_carrinho(cabecalho: Cabecalho, quantidade: int):
    expect(cabecalho.contador_do_carrinho).to_have_text(str(quantidade))


@then("o contador do carrinho não deve aparecer")
def nao_ver_contador_do_carrinho(cabecalho: Cabecalho):
    expect(cabecalho.contador_do_carrinho).not_to_be_visible()


@then("devo ver a lista de produtos")
def ver_lista_de_produtos(page: Page, produtos_page: ProdutosPage):
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    # Espera até 10 s (o padrão é 5 s): o performance_glitch_user às vezes demora mais que 5 s
    # para entrar, e 10 s é o limite aceito para o login (US01-CA10).
    expect(produtos_page.titulo).to_have_text("Products", timeout=10_000)


@when(parsers.parse('clico em "{botao}"'))
def clicar_no_botao(page: Page, botao: str):
    page.get_by_role("button", name=botao, exact=True).click()


# ---------- Evidências: print do estado final de todo cenário ----------
# As funções "pytest_bdd_..." são hooks: o pytest-bdd chama cada uma sozinho, no momento certo.

PASTA_EVIDENCIAS = Path(__file__).parents[1] / "evidencias"


def salvar_evidencia(page: Page, scenario, status: str):
    id_cenario = scenario.name.split(" - ")[0]

    # Apaga as evidências antigas DESTE cenário (em PASSED e em FAILED)
    for arquivo_antigo in PASTA_EVIDENCIAS.glob(f"*/{id_cenario}_*.png"):
        arquivo_antigo.unlink()

    data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    caminho = PASTA_EVIDENCIAS / status / f"{id_cenario}_{data_hora}.png"
    imagem = page.screenshot(path=caminho, full_page=True)
    return imagem


def pytest_bdd_before_scenario(request):
    # Antes do cenário: começa como "passou"
    request.node.status_cenario = "PASSED"


def pytest_bdd_step_error(request):
    # Um passo deu erro (ex.: o expect não bateu)
    request.node.status_cenario = "FAILED"


def pytest_bdd_step_func_lookup_error(request):
    # Um passo do .feature não tem função Python
    request.node.status_cenario = "FAILED"


def pytest_bdd_after_scenario(request, scenario):
    # Depois do cenário (passando ou falhando): tira o print e guarda na pasta do status
    imagem = salvar_evidencia(
        request.getfixturevalue("page"), scenario, request.node.status_cenario
    )

    # Coloca o print dentro do relatório HTML (pytest-html)
    imagem_em_texto = base64.b64encode(imagem).decode()
    request.getfixturevalue("extras").append(pytest_html.extras.png(imagem_em_texto))

    # Coloca o print dentro do relatório Allure
    allure.attach(imagem, name="Evidência", attachment_type=allure.attachment_type.PNG)


# ---------- Relatórios: pasta reports/ e data e hora no nome do HTML ----------

PASTA_RELATORIOS = Path(__file__).parents[1] / "reports"


def pytest_configure(config):
    # Cria a pasta reports/ antes de tudo: o cucumber.json não cria a pasta sozinho
    PASTA_RELATORIOS.mkdir(exist_ok=True)

    # Só muda o nome se a execução pediu o relatório (opção --html)
    if config.option.htmlpath:
        data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        config.option.htmlpath = f"reports/relatorio_{data_hora}.html"


# ---------- Defeitos conhecidos: a tag @falha_esperada vira "falha esperada" do pytest ----------


def pytest_collection_modifyitems(items):
    for item in items:
        if item.get_closest_marker("falha_esperada"):
            item.add_marker(
                pytest.mark.xfail(
                    reason="Defeito conhecido do site (docs/requisitos.md, OBS-01 a OBS-03)",
                    strict=True,
                )
            )
