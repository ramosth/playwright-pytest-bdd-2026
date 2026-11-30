"""Página de login do Sauce Demo.

Objetivo: Page Object da tela de login: os locators e as ações (abrir, fazer login). Sem asserções.
Atualizar quando: a tela de login mudar (um data-test, por exemplo) ou um passo precisar de um elemento
  ou de uma ação nova dessa tela.
"""

from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.campo_usuario = page.locator('[data-test="username"]')
        self.campo_senha = page.locator('[data-test="password"]')
        self.botao_login = page.locator('[data-test="login-button"]')
        self.mensagem_erro = page.locator('[data-test="error"]')

    def abrir(self):
        self.page.goto("/")

    def fazer_login(self, usuario: str, senha: str):
        self.campo_usuario.fill(usuario)
        self.campo_senha.fill(senha)
        self.botao_login.click()