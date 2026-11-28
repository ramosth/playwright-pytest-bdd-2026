"""Página da lista de produtos do Sauce Demo."""

from playwright.sync_api import Page


class ProdutosPage:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.locator('[data-test="title"]')