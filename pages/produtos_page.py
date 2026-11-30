"""Página da lista de produtos do Sauce Demo.

Objetivo: Page Object da lista de produtos (/inventory.html): os locators e as ações. Sem asserções.
Atualizar quando: a tela mudar ou um passo precisar de um elemento ou de uma ação nova dessa tela
  (cresce bastante na etapa 7).
"""

from playwright.sync_api import Page


class ProdutosPage:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.locator('[data-test="title"]')