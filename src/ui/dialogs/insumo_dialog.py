from PySide6.QtWidgets import (
    QDialog, QLineEdit, QPushButton,
    QMessageBox, QComboBox, QLabel
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from core.units import UNIDADES, converter_para_base
from core.semantic_map import inferir_sugestao_por_nome


class InsumoDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("background-color: #F5F5F5;")
        self.setWindowTitle("Cadastrar Insumo")
        self.setModal(True)

        # TAMANHO DA JANELA
        self.setFixedSize(480, 330)

        self.sugestao_ativa = True

        self._criar_campos()
        self._criar_botoes()
        self._carregar_dimensoes()

    # --------------------
    # Campos
    # --------------------
    def _criar_campos(self):
        fonte_titulo = QFont()
        fonte_titulo.setBold(True)
        fonte_titulo.setPointSize(10)

        # Nome
        lbl_nome = QLabel("Nome do Insumo:", self)
        lbl_nome.setFont(fonte_titulo)
        lbl_nome.setGeometry(20, 20, 150, 20)

        self.nome_input = QLineEdit(self)
        self.nome_input.setGeometry(180, 20, 277, 30)
        self.nome_input.textChanged.connect(self._inferir_por_nome)
        self.nome_input.setStyleSheet("""QLineEdit { border: 1px solid #ced4da; border-radius: 5px; padding-left: 8px; font-size: 12px;
        background-color: #ffffff;}QLineEdit:focus {border: 1px solid #0d6efd; background-color: #f8f9fa; 
       }
        """)


        # Valor
        lbl_valor = QLabel("Valor da Compra:", self)
        lbl_valor.setFont(fonte_titulo)
        lbl_valor.setGeometry(20, 60, 150, 20)

        self.valor_input = QLineEdit(self)
        self.valor_input.setGeometry(180, 60, 277, 30)
        self.valor_input.setPlaceholderText("Ex: 1.250,00")
        self.valor_input.setStyleSheet("""QLineEdit { border: 1px solid #ced4da; border-radius: 5px; padding-left: 8px; font-size: 12px;
        background-color: #ffffff;}QLineEdit:focus {border: 1px solid #0d6efd; background-color: #f8f9fa; 
       }
        """)

        

        # Quantidade
        lbl_qtd = QLabel("Qtd. Comprada:", self)
        lbl_qtd.setFont(fonte_titulo)
        lbl_qtd.setGeometry(20, 100, 150, 20)
        self.qtd_compra_input = QLineEdit(self)
        self.qtd_compra_input.setGeometry(180, 100, 277, 30)
        self.qtd_compra_input.setPlaceholderText("Ex: 10")
        self.qtd_compra_input.setStyleSheet("""QLineEdit { border: 1px solid #ced4da; border-radius: 5px; padding-left: 8px; font-size: 12px;
        background-color: #ffffff;}QLineEdit:focus {border: 1px solid #0d6efd; background-color: #f8f9fa; 
       }
        """)


        # Unidade de compra
        lbl_unidade = QLabel("Unidade de Compra:", self)
        lbl_unidade.setFont(fonte_titulo)
        lbl_unidade.setGeometry(20, 140, 150, 20)
        self.unidade_compra_input = QLineEdit(self)
        self.unidade_compra_input.setGeometry(180, 140, 277, 30)
        self.unidade_compra_input.setPlaceholderText("Ex: saco, caixa")
        
        self.unidade_compra_input.setStyleSheet("""QLineEdit { border: 1px solid #ced4da; border-radius: 5px; padding-left: 8px; font-size: 12px;
        background-color: #ffffff;}QLineEdit:focus {border: 1px solid #0d6efd; background-color: #f8f9fa; 
       }
        """)


        # Conteúdo
        lbl_conteudo = QLabel("Conteúdo por Unidade:", self)
        lbl_conteudo.setFont(fonte_titulo)
        lbl_conteudo.setGeometry(20, 180, 150, 20)
        self.conteudo_input = QLineEdit(self)
        self.conteudo_input.setGeometry(180, 180, 277, 30)
        self.conteudo_input.setPlaceholderText("Ex: 50")
        self.conteudo_input.setStyleSheet("""QLineEdit { border: 1px solid #ced4da; border-radius: 5px; padding-left: 8px; font-size: 12px;
        background-color: #ffffff;}QLineEdit:focus {border: 1px solid #0d6efd; background-color: #f8f9fa; 
        }""")


        # Dimensão 
        lbl_dimensao = QLabel("Dimensão:", self)
        lbl_dimensao.setFont(fonte_titulo)
        lbl_dimensao.setGeometry(18, 230, 150, 20)
        self.dimensao_combo = QComboBox(self)
        self.dimensao_combo.setGeometry(88, 230, 130, 30)
        self.dimensao_combo.currentTextChanged.connect(self._atualizar_unidades)
        self.dimensao_combo.setStyleSheet("""QComboBox {border: 1px solid #ced4da;border-radius: 2px;padding-left: 8px;font-size: 12px;background-color: #ffffff;
        }
        QComboBox QAbstractItemView {background-color: #ffffff;selection-background-color: #0d6efd;selection-color: #ffffff;
        }QComboBox:focus {border: 1px solid #0d6efd;
        }""")





        # Unidade física
        lbl_unidade_fisica = QLabel("Unidade Física:", self)
        lbl_unidade_fisica.setFont(fonte_titulo)
        lbl_unidade_fisica.setGeometry(227, 232, 250, 20)
        self.unidade_fisica_combo = QComboBox(self)
        self.unidade_fisica_combo.setGeometry(325, 230, 130, 30)
        self.unidade_fisica_combo.currentTextChanged.connect(lambda: setattr(self, "sugestao_ativa", False))
        self.unidade_fisica_combo.setStyleSheet("""QComboBox {border: 1px solid #ced4da;border-radius: 2px;padding-left: 8px;font-size: 12px;background-color: #ffffff;
        }
        QComboBox QAbstractItemView { background-color: #ffffff;selection-background-color: #0d6efd;selection-color: #ffffff;}
        QComboBox:focus {border: 1px solid #0d6efd;
        }""")





    # ------------------------------------------------------------------------------------------------------------------------------
    # Botões
    # ----------------------------------------------------------------------------------------------------------------------------------
    def _criar_botoes(self):
        self.salvar = QPushButton("Salvar", self)
        self.salvar.setGeometry(60, 280, 130, 30)
        self.salvar.setCursor(Qt.PointingHandCursor)
        self.salvar.clicked.connect(self._validar)
        self.salvar.setStyleSheet("""QPushButton {background-color: green;color: white;border: none;border-radius: 5px;
        font-size: 13px;font-weight: bold;}QPushButton:hover {background-color: #green;}QPushButton:pressed {background-color: #842029;}""")
        self.salvar.setCursor(Qt.PointingHandCursor)

        self.cancelar = QPushButton("Cancelar", self)
        self.cancelar.setGeometry(290, 280, 130, 30)
        self.cancelar.setCursor(Qt.PointingHandCursor)
        self.cancelar.clicked.connect(self.reject)
        self.cancelar.setStyleSheet("""QPushButton {background-color: #dc1232;color: white;border: none;border-radius: 5px;
        font-size: 13px;font-weight: bold;}QPushButton:hover {background-color: #bb2d3b;}QPushButton:pressed {background-color: #842029;}""")
        self.cancelar.setCursor(Qt.PointingHandCursor)
        




    # ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    # Inferência
    # --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    def _carregar_dimensoes(self):
        self.dimensao_combo.addItems(UNIDADES.keys())
        self._atualizar_unidades()

    def _atualizar_unidades(self):
        dim = self.dimensao_combo.currentText()
        self.unidade_fisica_combo.clear()
        self.unidade_fisica_combo.addItems(
            UNIDADES[dim]["fatores"].keys()
        )

    def _inferir_por_nome(self, texto: str):
        if not texto or not self.sugestao_ativa:
            return

        sugestao = inferir_sugestao_por_nome(texto)
        if sugestao:
            self.dimensao_combo.setCurrentText(sugestao["dimensao"])
            self._atualizar_unidades()
            self.unidade_fisica_combo.setCurrentText(
                sugestao["unidade_padrao"]
            )

    # --------------------
    # Validação
    # --------------------
    def _parse(self, txt):
        try:
            return float(txt.replace(",", "."))
        except:
            return -1

    def _validar(self):
        if not self.nome_input.text().strip():
            QMessageBox.warning(self, "Erro", "Nome obrigatório.")
            return

        valor = self._parse(self.valor_input.text())
        qtd = self._parse(self.qtd_compra_input.text())
        conteudo = self._parse(self.conteudo_input.text())

        if valor <= 0 or qtd <= 0 or conteudo <= 0:
            QMessageBox.warning(self, "Erro", "Valores inválidos")
            return

        self.accept()




    # --------------------------------------------------------------------------------------
    # Saída
    # -------------------------------------------------------------------------------------
    def get_dados(self):
        valor = self._parse(self.valor_input.text())
        qtd = self._parse(self.qtd_compra_input.text())
        conteudo = self._parse(self.conteudo_input.text())

        dim = self.dimensao_combo.currentText()
        unidade_fisica = self.unidade_fisica_combo.currentText()

        conteudo_base = converter_para_base(
            conteudo, unidade_fisica, dim
        )

        quantidade_base_total = qtd * conteudo_base
        custo_unitario_base = valor / quantidade_base_total

        return {
            "nome": self.nome_input.text().strip(),
            "valor_compra": valor,
            "quantidade_compra": qtd,
            "unidade_compra": self.unidade_compra_input.text().strip(),
            "conteudo_por_unidade": conteudo,
            "dimensao": dim,
            "unidade_fisica": unidade_fisica,
            "quantidade_base_total": quantidade_base_total,
            "custo_unitario_base": custo_unitario_base
        }



