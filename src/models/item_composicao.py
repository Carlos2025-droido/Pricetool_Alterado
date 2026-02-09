class ItemComposicao:
    def __init__(self, produto, insumo, quantidade):
        self.produto = produto
        self.insumo = insumo
        self.quantidade = quantidade

    @property
    def custo_aplicado(self):
        return self.quantidade * self.insumo.preco_unitario
