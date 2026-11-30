"""Passos do login.

Objetivo: passos (step definitions) usados só pelo login.feature e a ligação com ele (scenarios).
Atualizar quando: o login.feature ganhar um passo novo. Se um passo daqui passar a ser usado em outro .feature,
  ele muda para o conftest.py.
"""

import re
import time

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage
from pages.produtos_page import ProdutosPage
from utils.dados import USUARIOS

# Liga este arquivo aos cenários do .feature (caminho a partir do bdd_features_base_dir do pytest.ini)
scenarios("login/login.feature")


@pytest.fixture
def contexto():
    """Caderno de anotações do cenário: um passo guarda, outro passo lê."""
    return {}


@given("que estou na página de login")
def abrir_pagina_de_login(login_page: LoginPage):
    login_page.abrir()


@when(parsers.parse("faço login com o usuário {chave}"))
def fazer_login(login_page: LoginPage, contexto: dict, chave: str):
    usuario = USUARIOS[chave]
    contexto["inicio_do_login"] = time.perf_counter()
    login_page.fazer_login(usuario["username"], usuario["senha"])


@then("devo ver a lista de produtos")
def ver_lista_de_produtos(page: Page, produtos_page: ProdutosPage):
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    # Espera até 10 s (o padrão é 5 s): o performance_glitch_user às vezes demora mais que 5 s
    # para entrar, e 10 s é o limite aceito para o login (US01-CA10).
    expect(produtos_page.titulo).to_have_text("Products", timeout=10_000)


@then(parsers.parse('devo ver a mensagem de erro "{mensagem}"'))
def ver_mensagem_de_erro(login_page: LoginPage, mensagem: str):
    expect(login_page.mensagem_erro).to_have_text(mensagem)


@then("devo continuar na página de login")
def continuar_na_pagina_de_login(login_page: LoginPage):
    expect(login_page.botao_login).to_be_visible()


@when(parsers.re(r'digito o usuário "(?P<usuario>[^"]*)" e a senha "(?P<senha>[^"]*)" e clico em Login'))  # fmt: skip
def digitar_usuario_e_senha(login_page: LoginPage, usuario: str, senha: str):
    login_page.fazer_login(usuario, senha)


@then("o login deve levar no máximo 10 segundos")
def conferir_tempo_do_login(contexto: dict):
    duracao = time.perf_counter() - contexto["inicio_do_login"]
    print(f"Tempo do login: {duracao:.2f} s")
    assert duracao <= 10, f"O login levou {duracao:.2f} s, acima do limite de 10 s"
