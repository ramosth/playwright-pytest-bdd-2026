"""Fixtures e passos compartilhados por todos os arquivos de teste.

O pytest carrega este arquivo sozinho (o nome conftest.py é obrigatório).
Tudo o que estiver aqui pode ser usado em qualquer arquivo dentro de tests/, sem import.
"""

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers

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


# ---------- Passos usados por várias funcionalidades ----------


@given(parsers.parse("que estou logado com o usuário {chave}"))
def estar_logado(login_page: LoginPage, produtos_page: ProdutosPage, chave: str):
    usuario = USUARIOS[chave]
    login_page.abrir()
    login_page.fazer_login(usuario["username"], usuario["senha"])
    expect(produtos_page.titulo).to_have_text("Products")