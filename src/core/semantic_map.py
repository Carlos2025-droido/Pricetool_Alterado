# src/core/semantic_map.py

MAPA_SEMANTICO = {
    # PESO
    "saco": {"dimensao": "peso", "unidade_padrao": "kg"},
    "sacos": {"dimensao": "peso", "unidade_padrao": "kg"},
    "sacaria": {"dimensao": "peso", "unidade_padrao": "kg"},
    "big bag": {"dimensao": "peso", "unidade_padrao": "t"},
    "bigbag": {"dimensao": "peso", "unidade_padrao": "t"},
    "fardo": {"dimensao": "peso", "unidade_padrao": "kg"},

    # VOLUME
    "caixa": {"dimensao": "volume", "unidade_padrao": "L"},
    "caixas": {"dimensao": "volume", "unidade_padrao": "L"},
    "galão": {"dimensao": "volume", "unidade_padrao": "L"},
    "galao": {"dimensao": "volume", "unidade_padrao": "L"},
    "tambor": {"dimensao": "volume", "unidade_padrao": "m3"},
    "bombona": {"dimensao": "volume", "unidade_padrao": "L"},
    "barril": {"dimensao": "volume", "unidade_padrao": "m3"},

    # CONTAGEM
    "pacote": {"dimensao": "contagem", "unidade_padrao": "un"},
    "cartela": {"dimensao": "contagem", "unidade_padrao": "un"},
    "kit": {"dimensao": "contagem", "unidade_padrao": "un"},
}


def inferir_sugestao_por_nome(nome: str):
    if not nome:
        return None

    nome = nome.lower()

    for termo, sugestao in MAPA_SEMANTICO.items():
        if termo in nome:
            return sugestao

    return None
