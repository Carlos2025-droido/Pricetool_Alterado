from PySide6.QtCore import QAbstractTableModel, Qt, QModelIndex


class ComposicaoTableModel(QAbstractTableModel):
    HEADERS = [
        "Insumo",
        "Quantidade",
        "Preço Unitário",
        "Custo Aplicado"
    ]

    def __init__(self, itens):
        super().__init__()
        self.itens = itens

    def rowCount(self, parent=QModelIndex()):
        return len(self.itens)

    def columnCount(self, parent=QModelIndex()):
        return len(self.HEADERS)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None

        item = self.itens[index.row()]
        col = index.column()

        if role == Qt.DisplayRole:
            if col == 0:
                return item.insumo.nome
            elif col == 1:
                return item.quantidade
            elif col == 2:
                return f"{item.insumo.preco_unitario:.2f}"
            elif col == 3:
                return f"{item.custo_aplicado:.2f}"

        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            return self.HEADERS[section]
        return None
