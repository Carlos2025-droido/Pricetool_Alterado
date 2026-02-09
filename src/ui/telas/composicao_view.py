from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QDoubleSpinBox, QPushButton, QTableView)
from PySide6.QtCore import QLocale, Qt

from controllers.composicao_controller import ComposicaoController
from ui.models.composicao_table_model import ComposicaoTableModel
from controllers.produto_controller import ProdutoController
from controllers.insumo_controller import InsumoController


class ComposicaoView(QWidget):
    def __init__(self):
        super().__init__()

        self.produto_controller = ProdutoController()
        self.insumo_controller = InsumoController()
        self.controller = ComposicaoController()

        # 1️⃣ cria widgets
        self._criar_layout()

        # 2️⃣ cria model (sempre existe)
        self.model = ComposicaoTableModel([])
        self.tabela.setModel(self.model)

        # 3️⃣ carrega dados (agora widgets existem)
        self._carregar_dados()

    def _criar_layout(self):
        layout = QVBoxLayout(self)

        # Seleção
        selecao = QHBoxLayout()

        lbl_produto = QLabel("Produto:")
        lbl_produto.setStyleSheet("font-weight: bold; font-size: 10pt;")
        selecao.addWidget(lbl_produto)

        self.produto_combo = QComboBox()
        self.produto_combo.setGeometry(70, 10, 150, 30)
        self.produto_combo.setStyleSheet("""QComboBox {font-size: 10pt;font-weight: bold;border-radius: 5px;padding: 5px;border: 1px solid #28a745;}
        QComboBox:hover { border: 1px solid #218838; }""")
        selecao.addWidget(self.produto_combo)


        lbl_insumo = QLabel("Insumo:")
        lbl_insumo.setStyleSheet("font-weight: bold; font-size: 10pt;")
        selecao.addWidget(lbl_insumo)

        self.insumo_combo = QComboBox()
        self.insumo_combo.setGeometry(270, 10, 150, 30)
        self.insumo_combo.setStyleSheet("""QComboBox {font-size: 10pt;font-weight: bold;border-radius: 5px;padding: 5px;border: 1px solid #28a745;}
        QComboBox:hover { border: 1px solid #218838; }""")
        selecao.addWidget(self.insumo_combo)


        lbl_quantidade = QLabel("Quantidade:")
        lbl_quantidade.setStyleSheet("font-weight: bold; font-size: 10pt;")
        selecao.addWidget(lbl_quantidade)

        self.quantidade_input = QDoubleSpinBox()
        self.quantidade_input.setGeometry(480, 10, 120, 30)
        locale_br = QLocale(QLocale.Portuguese, QLocale.Brazil)
        self.quantidade_input.setLocale(locale_br)
        self.quantidade_input.setDecimals(3)
        self.quantidade_input.setMinimum(0.001)
        self.quantidade_input.setStyleSheet("""QDoubleSpinBox {font-size: 10pt;font-weight: bold;border-radius: 5px;padding: 5px;border: 1px solid #28a745;}
        QDoubleSpinBox:hover { border: 1px solid #218838; }""")
        selecao.addWidget(self.quantidade_input)

        layout.addLayout(selecao)

        # Botões
        botoes = QHBoxLayout()

        btn_add = QPushButton("Adicionar Insumo")
        btn_add.setGeometry(20, 50, 150, 30)
        btn_add.clicked.connect(self._adicionar)
        btn_add.setStyleSheet("""QPushButton {font-size: 10pt;font-weight: bold;border-radius: 5px;padding: 6px;background-color: #28a745;
        color: white;}QPushButton:hover { background-color: #218838; }""")
        btn_add.setCursor(Qt.PointingHandCursor)


        #btn remover
        btn_remover = QPushButton("Remover Selecionado")
        btn_remover.setGeometry(200, 50, 150, 30)
        btn_remover.clicked.connect(self._remover)
        btn_remover.setStyleSheet("""QPushButton {font-size: 10pt;font-weight: bold;border-radius: 5px;padding: 6px;background-color: #dc3545;
        color: white;}QPushButton:hover { background-color: #c82333; }""")
        btn_remover.setCursor(Qt.PointingHandCursor)



        botoes.addWidget(btn_add)
        botoes.addWidget(btn_remover)
        layout.addLayout(botoes)

        # Tabela
        self.tabela = QTableView()
        self.tabela.setGeometry(20, 170, 580, 300)
        self.tabela.setStyleSheet("""QTableView {font-size: 10pt;font-weight: bold;border: 1px solid #28a745;gridline-color: #28a745;}
        QHeaderView::section {background-color: #28a745;color: white;font-weight: bold;padding: 5px;border: none;}
        QTableView::item:selected {background-color: #a8dfb0;color: black;}""")
        layout.addWidget(self.tabela)




    def _carregar_dados(self):
        produtos = self.produto_controller.listar_produtos()
        insumos = self.insumo_controller.listar_insumos()

        self.produto_combo.clear()
        self.insumo_combo.clear()

        for p in produtos:
            self.produto_combo.addItem(p.nome, p)

        for i in insumos:
            self.insumo_combo.addItem(i.nome, i)


    def _adicionar(self):
        produto = self.produto_combo.currentData()
        insumo = self.insumo_combo.currentData()
        quantidade = self.quantidade_input.value()

        if produto and insumo:
            self.controller.adicionar_item(produto, insumo, quantidade)
            itens = self.controller.listar_por_produto(produto)
            self.model.itens = itens
            self.model.layoutChanged.emit()



    def _remover(self):
        index = self.tabela.currentIndex()
        produto = self.produto_combo.currentData()

        if index.isValid() and produto:
            self.controller.remover_item(index.row())
            itens = self.controller.listar_por_produto(produto)
            self.model.itens = itens
            self.model.layoutChanged.emit()

    def showEvent(self, event):
        super().showEvent(event)
        self._carregar_dados()
