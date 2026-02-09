from PySide6.QtWidgets import QWidget, QPushButton, QTableView, QTabWidget
from PySide6.QtCore import Qt

from controllers.insumo_controller import InsumoController
from ui.models.insumo_table_model import InsumoTableModel
from ui.dialogs.insumo_dialog import InsumoDialog


class InsumosView(QWidget):
    def __init__(self):
        super().__init__()

        self.controller = InsumoController()

        self._criar_layout()
        self._carregar_modelos()

    # -------------------------
    # Layout
    # -------------------------
    # -------------------------
    def _criar_layout(self):
        # Remove layout automático
        self.setLayout(None)

        # Abas
        self.tabs = QTabWidget(self)
        self.tabs.setGeometry(10, 20, 760, 400)  # x, y, largura, altura

        self.tabs.setStyleSheet(""" QTabWidget::pane {border: 1px solid #444;background: #1e1e1e;
         }QTabBar::tab {background: #2d2d4d4;color: white;padding: 6px;font-size: 10pt;font-weight: bold;
         }QTabBar::tab:selected {background: #0078d7;color: white;
         }QTabBar::tab:hover {background: #3a3a3a;
         } """)


        self.tabela_base = QTableView()
        self.tabela_normalizada = QTableView()

        self.tabs.addTab(self.tabela_base, "Total (Base)")
        self.tabs.addTab(self.tabela_normalizada, "Total (g / ml)")

       



        
        # Botões
        #botão adicionar
        self.btn_add = QPushButton("Adicionar Insumo", self)
        self.btn_add.setGeometry(350, 440, 200, 35)
        self.btn_add.setCursor(Qt.PointingHandCursor)
        self.btn_add.clicked.connect(self._adicionar_insumo)
        self.btn_add.setStyleSheet("""QPushButton {background-color: #198754;color: white;border: none;border-radius: 5px;
        font-size: 13px;font-weight: bold;} QPushButton:hover {background-color: #157347;}QPushButton:pressed {background-color: #0f5132;}""")



        #botao excluir
        self.btn_remover = QPushButton("Remover", self)
        self.btn_remover.setGeometry(570, 440, 200, 35)
        self.btn_remover.setCursor(Qt.PointingHandCursor)
        self.btn_remover.clicked.connect(self._remover_insumo)
        self.btn_remover.setStyleSheet("""QPushButton {background-color: #dc3545;color: white;border: none;border-radius: 5px;
        font-size: 13px;font-weight: bold;}QPushButton:hover {background-color: #bb2d3b;}QPushButton:pressed {background-color: #842029;}""")

        
    # -------------------------------------------------------------------------------------------------------------------------------------------
    # Modelos
    # --------------------------------------------------------------------------------------------------------------------------------------------
    def _carregar_modelos(self):
        insumos = self.controller.listar_insumos()

        self.model_base = InsumoTableModel(insumos, mode="base")
        self.model_normalizado = InsumoTableModel(insumos, mode="normalizado")

        self.tabela_base.setModel(self.model_base)
        self.tabela_normalizada.setModel(self.model_normalizado)

    # -------------------------
    # Ações
    # -------------------------
    def _adicionar_insumo(self):
        dialog = InsumoDialog()
        if dialog.exec():
            dados = dialog.get_dados()
            self.controller.adicionar_insumo(**dados)

            # Atualiza ambas as tabelas
            self.model_base.layoutChanged.emit()
            self.model_normalizado.layoutChanged.emit()

    def _remover_insumo(self):
        # Remove baseado na aba ativa
        if self.tabs.currentIndex() == 0:
            tabela = self.tabela_base
        else:
            tabela = self.tabela_normalizada

        index = tabela.currentIndex()
        if index.isValid():
            self.controller.remover_insumo(index.row())

            self.model_base.layoutChanged.emit()
            self.model_normalizado.layoutChanged.emit()
