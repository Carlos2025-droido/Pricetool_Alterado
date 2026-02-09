from PySide6.QtCore import QAbstractTableModel, Qt, QModelIndex


class ProdutoTableModel(QAbstractTableModel):
    HEADERS = ["Nome do Produto"]

    def __init__(self, produtos):
        super().__init__()
        self.produtos = produtos

    def rowCount(self, parent=QModelIndex()):
        return len(self.produtos)

    def columnCount(self, parent=QModelIndex()):
        return 1

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None

        produto = self.produtos[index.row()]

        if role == Qt.DisplayRole:
            return produto.nome

        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            return self.HEADERS[section]
        return None
