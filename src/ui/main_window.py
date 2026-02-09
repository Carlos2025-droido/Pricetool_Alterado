from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QStackedWidget,
    QVBoxLayout,
    QToolBar,
    QTabWidget
)
from PySide6.QtGui import QAction
from PySide6.QtCore import QSize, Qt

from ui.telas.dashboard_view import DashboardView
from ui.telas.insumos_view import InsumosView
from ui.telas.produtos_view import ProdutosView
from ui.telas.composicao_view import ComposicaoView
from ui.telas.custos_view import CustosView


class Telas:
    DASHBOARD = 0
    INSUMOS = 1
    PRODUTOS = 2
    COMPOSICAO = 3
    CUSTOS = 4


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Price Tool — Formação de Preço")
        self.resize(1000, 600)

        # Cor de fundo da janela principal
        self.setStyleSheet("background-color: #555555;")  # tom creme restaurante

        self._criar_telas()
        self._criar_toolbar()

    def _criar_telas(self):
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)

        self.stack = QStackedWidget()

        # Abas/Telas
        self.dashboard = DashboardView()
        self.insumos = InsumosView()
        self.produtos = ProdutosView()
        self.composicao = ComposicaoView()
        self.custos = CustosView()

        # Adiciona as telas ao stack
        self.stack.addWidget(self.dashboard)
        self.stack.addWidget(self.insumos)
        self.stack.addWidget(self.produtos)
        self.stack.addWidget(self.composicao)
        self.stack.addWidget(self.custos)

        # Estiliza títulos das abas caso haja QTabWidget nas telas
        for tela in [self.dashboard, self.insumos, self.produtos, self.composicao, self.custos]:
            for child in tela.findChildren(QTabWidget):
                child.setStyleSheet("""
                    QTabBar::tab {
                        font-weight: bold;
                        font-size: 10pt;
                        background: #fef9f0; /* cor das abas */
                        padding: 5px;
                        border-radius: 4px;
                        margin: 1px;
                    }
                    QTabBar::tab:selected {
                        background: #ff9900; /* aba ativa laranja */
                        color: white;
                    }
                """)

        layout.addWidget(self.stack)
        self.setCentralWidget(central_widget)

    def _criar_acao(self, nome, indice, icone=""):
        action = QAction(f"{icone}\n{nome}", self)
        action.setCheckable(True)
        action.triggered.connect(lambda: self._mudar_tela(indice))
        return action

    def _mudar_tela(self, indice):
        self.stack.setCurrentIndex(indice)
        for act in self.toolbar.actions():
            act.setChecked(False)
        self.toolbar.actions()[indice].setChecked(True)

    def _criar_toolbar(self):
        self.toolbar = QToolBar("Navegação")
        self.toolbar.setIconSize(QSize(58, 48))
        self.toolbar.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
        self.toolbar.setStyleSheet("""
            QToolBar {
                background-color: #555555;  /* barra de navegação laranja suave */
            }
            QToolButton {
                font-weight: bold;
                font-size: 10pt;
            }
            QToolButton:checked {
                background-color: #ff9900;  /* botão ativo laranja escuro */
                color: white;
            }
        """)
        self.addToolBar(self.toolbar)

        # Adiciona ações com emojis coerentes com restaurante
        self.toolbar.addAction(self._criar_acao("Dashboard", Telas.DASHBOARD, "📊"))
        self.toolbar.addAction(self._criar_acao("Insumos", Telas.INSUMOS, "📦"))
        self.toolbar.addAction(self._criar_acao("Produtos", Telas.PRODUTOS, "🍎"))
        self.toolbar.addAction(self._criar_acao("Composição", Telas.COMPOSICAO, "🍽"))
        self.toolbar.addAction(self._criar_acao("Custos", Telas.CUSTOS, "💰"))

        # Inicialmente marca Dashboard
        self.toolbar.actions()[0].setChecked(True)
