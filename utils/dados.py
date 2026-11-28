"""Dados de teste: lê os arquivos da pasta data/ uma vez só."""

from pathlib import Path

import yaml

PASTA_DADOS = Path(__file__).parents[1] / "data"

ARQUIVO_USUARIOS = PASTA_DADOS / "usuarios.yaml"
ARQUIVO_PRODUTOS = PASTA_DADOS / "produtos.yaml"

USUARIOS = yaml.safe_load(ARQUIVO_USUARIOS.read_text(encoding="utf-8"))["usuarios"]
PRODUTOS = yaml.safe_load(ARQUIVO_PRODUTOS.read_text(encoding="utf-8"))["produtos"]
