"""Página de detalhes de um produto do Sauce Demo.

Objetivo: Page Object da página de detalhes (/inventory-item.html?id=...): os locators e as ações. Sem asserções.
Atualizar quando: a tela de detalhes mudar ou um passo precisar de um elemento ou de uma ação nova dessa tela.
"""

from playwright.sync_api import Page


class DetalhesPage:
    def __init__(self, page: Page):
        self.page = page
        self.nome = page.locator('[data-test="inventory-item-name"]')
        self.descricao = page.locator('[data-test="inventory-item-desc"]')
        self.preco = page.locator('[data-test="inventory-item-price"]')
        self.imagem = page.locator('[data-test$="-img"]')