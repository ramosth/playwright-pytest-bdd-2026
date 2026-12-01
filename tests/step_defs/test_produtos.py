"""Passos dos produtos: lista, ordenação e detalhes.

Objetivo: passos (step definitions) usados só pelos .feature da pasta produtos/ e a ligação com eles (scenarios).
Atualizar quando: um .feature de produtos ganhar um passo novo. Se um passo daqui passar a ser usado
  em outra pasta de .feature, ele muda para o conftest.py.
"""

import re

from playwright.sync_api import Page, expect
from pytest_bdd import parsers, scenarios, then, when

from pages.detalhes_page import DetalhesPage
from pages.produtos_page import ProdutosPage
from utils.dados import PRODUTOS

scenarios(
    "produtos/lista.feature",
    "produtos/ordenacao.feature",
    "produtos/detalhes.feature",
)


def preco_em_numero(texto: str) -> float:
    """Transforma o preço da tela em número: "$29.99" vira 29.99."""
    return float(texto.replace("$", ""))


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
    contexto["nomes_antes"] = produtos_page.nomes.all_inner_texts()
    contexto["precos_antes"] = produtos_page.precos.all_inner_texts()
    contexto["alertas"] = []

    def guardar_alerta(alerta):
        contexto["alertas"].append(alerta.message)
        alerta.accept()

    page.on("dialog", guardar_alerta)
    produtos_page.ordenar_por(opcao)


@then("não deve aparecer alerta")
def nao_ver_alerta(contexto: dict):
    assert contexto["alertas"] == [], f"Apareceu alerta: {contexto['alertas']}"


@then("a lista deve estar ordenada por nome, de Z a A")
def ver_ordenado_por_nome_z_a(produtos_page: ProdutosPage, contexto: dict):
    nomes_esperados = sorted(contexto["nomes_antes"], reverse=True)
    expect(produtos_page.nomes).to_have_text(nomes_esperados)


@then("a lista deve estar ordenada por preço, do menor para o maior")
def ver_ordenado_por_preco_crescente(produtos_page: ProdutosPage, contexto: dict):
    precos_esperados = sorted(contexto["precos_antes"], key=preco_em_numero)
    expect(produtos_page.precos).to_have_text(precos_esperados)


@then("a lista deve estar ordenada por preço, do maior para o menor")
def ver_ordenado_por_preco_decrescente(produtos_page: ProdutosPage, contexto: dict):
    precos_esperados = sorted(
        contexto["precos_antes"], key=preco_em_numero, reverse=True
    )
    expect(produtos_page.precos).to_have_text(precos_esperados)


@when(parsers.parse("abro os detalhes do produto {chave}"))
def abrir_detalhes_do_produto(produtos_page: ProdutosPage, chave: str):
    produtos_page.abrir_detalhes(PRODUTOS[chave]["nome"])


@then(parsers.parse("devo estar na página de detalhes do produto {chave}"))
def ver_pagina_de_detalhes(page: Page, chave: str):
    id_do_produto = PRODUTOS[chave]["id"]
    expect(page).to_have_url(re.compile(rf"/inventory-item\.html\?id={id_do_produto}$"))


@then(parsers.parse("a página de detalhes deve mostrar o nome, a descrição, o preço e a imagem do produto {chave}"))  # fmt: skip
def ver_detalhes_do_produto(detalhes_page: DetalhesPage, chave: str):
    produto = PRODUTOS[chave]
    expect(detalhes_page.nome).to_have_text(produto["nome"])
    expect(detalhes_page.descricao).to_have_text(produto["descricao"])
    expect(detalhes_page.preco).to_have_text(f"${produto['preco']}")
    expect(detalhes_page.imagem).to_be_visible()
    expect(detalhes_page.imagem).to_have_attribute("alt", produto["nome"])


@when("adiciono o produto ao carrinho pela página de detalhes")
def adicionar_pela_pagina_de_detalhes(detalhes_page: DetalhesPage):
    detalhes_page.adicionar_ao_carrinho()


@when("removo o produto do carrinho pela página de detalhes")
def remover_pela_pagina_de_detalhes(detalhes_page: DetalhesPage):
    detalhes_page.remover_do_carrinho()


@then(parsers.parse('o botão da página de detalhes deve ser "{texto}"'))
def ver_botao_da_pagina_de_detalhes(detalhes_page: DetalhesPage, texto: str):
    expect(detalhes_page.botao_adicionar_ou_remover).to_have_text(texto)
