class Insumo:
    def __init__(
        self,
        nome: str,
        valor_compra: float,

        quantidade_comercial: float,
        unidade_comercial: str,

        conteudo_por_unidade: float,
        unidade_fisica: str,   # kg, g, L, ml, tonelada, m3
        dimensao: str          # "peso" ou "volume"
    ):
        self.nome = nome
        self.valor_compra = valor_compra

        self.quantidade_comercial = quantidade_comercial
        self.unidade_comercial = unidade_comercial

        self.conteudo_por_unidade = conteudo_por_unidade
        self.unidade_fisica = unidade_fisica.lower()
        self.dimensao = dimensao.lower()

        # cálculos automáticos
        self.total_base = self._calcular_total_base()
        self.total_minimo = self._calcular_total_minimo()

    # ----------------------------
    # CONVERSÕES
    # ----------------------------

    def _fator_base(self):
        """
        Converte unidade física para unidade base
        Peso: kg
        Volume: L
        """
        if self.dimensao == "peso":
            return {
                "g": 0.001,
                "kg": 1,
                "tonelada": 1000
            }.get(self.unidade_fisica, 1)

        if self.dimensao == "volume":
            return {
                "ml": 0.001,
                "l": 1,
                "m3": 1000
            }.get(self.unidade_fisica, 1)

        return 1

    def _calcular_total_base(self):
        """
        Total em kg ou L
        """
        return (
            self.quantidade_comercial
            * self.conteudo_por_unidade
            * self._fator_base()
        )

    def _calcular_total_minimo(self):
        """
        Total em g ou ml
        """
        if self.dimensao == "peso":
            return self.total_base * 1000  # kg → g

        if self.dimensao == "volume":
            return self.total_base * 1000  # L → ml

        return 0

    # ----------------------------
    # PROPRIEDADES PARA UI
    # ----------------------------

    @property
    def unidade_base(self):
        return "kg" if self.dimensao == "peso" else "L"

    @property
    def unidade_minima(self):
        return "g" if self.dimensao == "peso" else "ml"

    @property
    def preco_unitario_base(self):
        if self.total_base == 0:
            return 0.0
        return self.valor_compra / self.total_base
