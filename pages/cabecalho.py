"""Cabeçalho do Sauce Demo: a barra do topo, que aparece em todas as páginas depois do login.

Objetivo: component object do cabeçalho (contador e ícone do carrinho, menu): os locators e as ações. Sem asserções.
Atualizar quando: o cabeçalho mudar ou um passo precisar de um elemento ou de uma ação nova dele.
"""

from playwright.sync_api import Page


class Cabecalho:
    def __init__(self, page: Page):
        self.page = page
        self.contador_do_carrinho = page.locator('[data-test="shopping-cart-badge"]')