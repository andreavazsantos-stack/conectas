"""Guarda e lê os gastos no arquivo gastos.json."""

import json

ARQUIVO = "gastos.json"


def carregar():
    """Lê os gastos salvos. Se o arquivo ainda não existe, devolve uma lista vazia."""
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar(gastos):
    """Grava a lista de gastos no arquivo, substituindo o que havia antes."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(gastos, arquivo, ensure_ascii=False, indent=2)