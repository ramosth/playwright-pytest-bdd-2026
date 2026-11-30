"""Passos dos produtos: lista, ordenação e detalhes.

Objetivo: passos (step definitions) usados só pelos .feature da pasta produtos/ e a ligação com eles (scenarios).
Atualizar quando: um .feature de produtos ganhar um passo novo. Se um passo daqui passar a ser usado
  em outra pasta de .feature, ele muda para o conftest.py.
"""

from playwright.sync_api import Page, expect
from pytest_bdd import parsers, scenarios, then, when

from pages.produtos_page import ProdutosPage
from utils.dados import PRODUTOS

scenarios("produtos/lista.feature", "produtos/ordenacao.feature")


@then("a lista deve mostrar todos os produtos do catálogo, com nome, descrição e preço")
def ver_todos_os_produtos(produtos_page: ProdutosPage):
    expect(produtos_page.itens).to_have_count(len(PRODUTOS))
    for produto in PRODUTOS.values():
        nome = produto["nome"]
        descricao = produto["descricao"]
        preco = f"${produto['preco']}"
        expect(produtos_page.item(nome)).to_be_visible()
        expect(produtos_page.descricao_do_produto(nome)).to_have_text(descricao)
        expect(produtos_page.preco_do_produto(nome)).to_have_text(preco)


@then(parsers.parse('cada produto da lista deve ter o botão "{texto}"'))
def ver_botao_em_cada_produto(produtos_page: ProdutosPage, texto: str):
    for produto in PRODUTOS.values():
        expect(produtos_page.botao_do_produto(produto["nome"])).to_have_text(texto)


@then(parsers.parse('a ordenação selecionada deve ser "{opcao}"'))
def ver_ordenacao_selecionada(produtos_page: ProdutosPage, opcao: str):
    expect(produtos_page.ordenacao_ativa).to_have_text(opcao)


@then(parsers.parse("os produtos devem estar na ordem {chaves}"))
def ver_produtos_na_ordem(produtos_page: ProdutosPage, chaves: str):
    nomes_esperados = []
    for chave in chaves.split(", "):
        nomes_esperados.append(PRODUTOS[chave]["nome"])
    expect(produtos_page.nomes).to_have_text(nomes_esperados)


@when(parsers.parse('ordeno os produtos por "{opcao}"'))
def ordenar_produtos(
    page: Page, produtos_page: ProdutosPage, contexto: dict, opcao: str
):
    contexto["alertas"] = []

    def guardar_alerta(alerta):
        contexto["alertas"].append(alerta.message)
        alerta.accept()

    page.on("dialog", guardar_alerta)
    produtos_page.ordenar_por(opcao)


@then("não deve aparecer alerta")
def nao_ver_alerta(contexto: dict):
    assert contexto["alertas"] == [], f"Apareceu alerta: {contexto['alertas']}"
