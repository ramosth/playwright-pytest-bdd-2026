"""Página da lista de produtos do Sauce Demo.

Objetivo: Page Object da lista de produtos (/inventory.html): os locators e as ações. Sem asserções.
Atualizar quando: a tela mudar ou um passo precisar de um elemento ou de uma ação nova dessa tela
  (cresce bastante na etapa 7).
"""

from playwright.sync_api import Page

# Usado em dois lugares: na lista de todos os preços e no preço de um produto
PRECO = '[data-test="inventory-item-price"]'


class ProdutosPage:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.locator('[data-test="title"]')
        self.itens = page.locator('[data-test="inventory-item"]')
        self.nomes = page.locator('[data-test="inventory-item-name"]')
        self.precos = page.locator(PRECO)
        self.ordenacao_ativa = page.locator('[data-test="active-option"]')
        self.ordenacao = page.locator('[data-test="product-sort-container"]')

    def item(self, nome: str):
        return self.itens.filter(has_text=nome)

    def descricao_do_produto(self, nome: str):
        return self.item(nome).locator('[data-test="inventory-item-desc"]')

    def preco_do_produto(self, nome: str):
        return self.item(nome).locator(PRECO)

    def botao_do_produto(self, nome: str):
        return self.item(nome).locator("//button[contains(@class, 'btn_inventory')]")

    def ordenar_por(self, opcao: str):
        self.ordenacao.select_option(label=opcao)

    def abrir_detalhes(self, nome: str):
        self.nomes.filter(has_text=nome).click()
