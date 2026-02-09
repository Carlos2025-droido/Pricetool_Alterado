from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton,
    QTableView, QHBoxLayout
)
from PySide6.QtCore import Qt
from controllers.produto_controller import ProdutoController
from ui.models.produto_table_model import ProdutoTableModel
from ui.dialogs.produto_dialog import ProdutoDialog


class ProdutosView(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = ProdutoController()

        self._criar_layout()
        self._carregar_model()

    def _criar_layout(self):
        layout = QVBoxLayout(self)

        # Tabela
        self.tabela = QTableView()
        self.tabela.setFixedSize(760, 350)  # largura e altura fixa
        self.tabela.setStyleSheet("""
            font-size: 10pt;
            font-weight: bold;
            border: 1px solid #ced4da;
            border-radius: 5px;
            background-color: #ffffff;
        """)
        layout.addWidget(self.tabela)

        # Botões
        botoes = QHBoxLayout()



     #....................................................................
        btn_add = QPushButton("Adicionar Produto", self)
        btn_add.setGeometry(350, 440, 200, 35)  # x, y, largura, altura
        btn_add.clicked.connect(self._adicionar_produto)
        # Estilo botão
        btn_add.setStyleSheet("""
            QPushButton {
                font-size: 10pt;
                font-weight: bold;
                border-radius: 5px;
                padding: 6px;
                background-color: #28a745;  /* verde */
                color: white;               /* texto branco */
            }
            QPushButton:hover {
                background-color: #218838;  /* verde mais escuro no hover */
            }
        """)
        btn_add.setCursor(Qt.PointingHandCursor)  # cursor de mão





        #remover
        btn_remover = QPushButton("Remover", self)
        btn_remover.setGeometry(570, 440, 200, 35)  # x, y, largura, altura
        btn_remover.clicked.connect(self._remover_produto)
        # Estilo botão
        btn_remover.setStyleSheet("""
            QPushButton {
                font-size: 10pt;
                font-weight: bold;
                border-radius: 5px;
                padding: 6px;
                background-color: #dc3545;  /* vermelho */
                color: white;               /* texto branco */
            }
            QPushButton:hover {
                background-color: #c82333;  /* vermelho mais escuro no hover */
            }
        """)
        btn_remover.setCursor(Qt.PointingHandCursor)  # cursor de mão





        #................................................................................................................................................................
    def _carregar_model(self):
        self.model = ProdutoTableModel(self.controller.listar_produtos())
        self.tabela.setModel(self.model)
    def _adicionar_produto(self):
        dialog = ProdutoDialog()
        if dialog.exec():
            dados = dialog.get_dados()
            self.controller.adicionar_produto(**dados)
            self.model.layoutChanged.emit()

    def _remover_produto(self):
        index = self.tabela.currentIndex()
        if index.isValid():
            self.controller.remover_produto(index.row())
            self.model.layoutChanged.emit()

