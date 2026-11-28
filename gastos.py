"""Regras do Controle de Gastos: cadastrar, listar e somar."""


def cadastrar_gasto(gastos, descricao, valor, categoria):
    """Adiciona um gasto (um dicionário) na lista."""
    gasto = {
        "descricao": descricao,
        "valor": valor,
        "categoria": categoria,
    }
    gastos.append(gasto)


def listar_gastos(gastos):
    """Mostra os gastos na tela, numerados."""
    if len(gastos) == 0:
        print("Nenhum gasto cadastrado ainda.")
    for i in range(len(gastos)):
        dicionario = gastos[i]
        print(f"{i + 1}. {dicionario['descricao']} ({dicionario}) — R$ {dicionario['valor']:.2f}")


def calcular_total(gastos):
    """Soma o valor de todos os gastos."""
    total = 0
    for g in gastos:
        total = total + g["valor"]
    return total


def total_por_categoria(gastos):
    """Devolve um dicionário com o total de cada categoria."""
    totais = {}
    for g in gastos:
        categoria = g["categoria"]
        if categoria in totais:
            totais[categoria] = totais[categoria] + g["valor"]
        else:
            totais[categoria] = g["valor"]
    return totais


def maior_gasto(gastos):
    """Devolve o gasto de maior valor, ou None se a lista estiver vazia."""
    if len(gastos) == 0:
        return None
    maior = gastos[0]
    for g in gastos:
        if g["valor"] > maior["valor"]:
            maior = g
    return maior
