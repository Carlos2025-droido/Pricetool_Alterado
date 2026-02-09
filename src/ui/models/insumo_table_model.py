from PySide6.QtCore import QAbstractTableModel, Qt, QModelIndex


class InsumoTableModel(QAbstractTableModel):
    """
    mode:
        - "base"         → exibe kg / L
        - "normalizado"  → exibe g / ml
    """

    HEADERS_BASE = [
        "Nome",
        "Qtd. Comprada",
        "Unidade de Compra",
        "Total (Base)",
        "Unidade Base",
        "Custo Unitário (Base)"
    ]

    HEADERS_NORMALIZADO = [
        "Nome",
        "Qtd. Comprada",
        "Unidade de Compra",
        "Total (Normalizado)",
        "Unidade",
        "Custo Unitário (Base)"
    ]

    def __init__(self, insumos, mode="base"):
        super().__init__()
        self.insumos = insumos
        self.mode = mode

    # -------------------------
    # Qt overrides
    # -------------------------

    def rowCount(self, parent=QModelIndex()):
        return len(self.insumos)

    def columnCount(self, parent=QModelIndex()):
        return len(self.headers)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid() or role != Qt.DisplayRole:
            return None

        insumo = self.insumos[index.row()]
        col = index.column()

        if col == 0:
            return insumo.nome

        if col == 1:
            return insumo.quantidade_comercial

        if col == 2:
            return insumo.unidade_comercial

        # -------------------------
        # BASE
        # -------------------------
        if self.mode == "base":
            if col == 3:
                return f"{insumo.total_base:.3f}"

            if col == 4:
                return insumo.unidade_base

        # -------------------------
        # NORMALIZADO
        # -------------------------
        if self.mode == "normalizado":
            if col == 3:
                return f"{insumo.total_minimo:.0f}"

            if col == 4:
                return insumo.unidade_minima

        # -------------------------
        # Comum
        # -------------------------
        if col == 5:
            return f"{insumo.preco_unitario_base:.4f}"

        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role != Qt.DisplayRole:
            return None

        if orientation == Qt.Horizontal:
            return self.headers[section]

        return section + 1

    # -------------------------
    # Helpers
    # -------------------------

    @property
    def headers(self):
        return (
            self.HEADERS_BASE
            if self.mode == "base"
            else self.HEADERS_NORMALIZADO
        )