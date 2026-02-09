# src/core/units.py

UNIDADES = {
    "peso": {
        "base": "g",
        "maior_unidade": "t",
        "fatores": {
            "mg": 0.001,
            "g": 1,
            "kg": 1_000,
            "t": 1_000_000,
        },
    },
    "volume": {
        "base": "ml",
        "maior_unidade": "m3",
        "fatores": {
            "ml": 1,
            "L": 1_000,
            "m3": 1_000_000,
        },
    },
    "contagem": {
        "base": "un",
        "fatores": {
            "un": 1,
            "dz": 12,
        },
    },
}


class UnidadeInvalida(Exception):
    pass


def validar_unidade(dimensao: str, unidade: str):
    if dimensao not in UNIDADES:
        raise UnidadeInvalida(f"Dimensão inválida: {dimensao}")

    if unidade not in UNIDADES[dimensao]["fatores"]:
        raise UnidadeInvalida(
            f"Unidade '{unidade}' não pertence à dimensão '{dimensao}'"
        )


def converter_para_base(quantidade: float, unidade: str, dimensao: str) -> float:
    validar_unidade(dimensao, unidade)
    fator = UNIDADES[dimensao]["fatores"][unidade]
    return quantidade * fator


def custo_por_unidade_base(
    valor_total: float,
    quantidade: float,
    unidade: str,
    dimensao: str
) -> float:
    quantidade_base = converter_para_base(quantidade, unidade, dimensao)
    if quantidade_base <= 0:
        raise ValueError("Quantidade deve ser maior que zero")
    return valor_total / quantidade_base