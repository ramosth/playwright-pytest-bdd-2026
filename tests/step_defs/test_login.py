"""Passos do login. Etapa 4: só o necessário para o smoke (US01-CA01)."""

import re
from pathlib import Path

import yaml
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

# Liga este arquivo aos cenários do .feature (caminho a partir do bdd_features_base_dir do pytest.ini)
scenarios("login/login.feature")

# PROVISÓRIO: na etapa 5, a leitura dos YAML vai para um módulo próprio
ARQUIVO_USUARIOS = Path(__file__).parents[2] / "data" / "usuarios.yaml"
USUARIOS = yaml.safe_load(ARQUIVO_USUARIOS.read_text(encoding="utf-8"))["usuarios"]


@given("que estou na página de login")
def abrir_pagina_de_login(page: Page):
    page.goto("/")


@when(parsers.parse("faço login com o usuário {chave}"))
def fazer_login(page: Page, chave: str):
    usuario = USUARIOS[chave]
    page.get_by_placeholder("Username").fill(usuario["username"])
    page.get_by_placeholder("Password").fill(usuario["senha"])
    page.get_by_role("button", name="Login").click()


@then("devo ver a lista de produtos")
def ver_lista_de_produtos(page: Page):
    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")
