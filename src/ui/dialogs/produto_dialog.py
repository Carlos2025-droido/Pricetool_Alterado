from PySide6.QtWidgets import (QDialog, QVBoxLayout, QFormLayout,QLineEdit, QPushButton, QHBoxLayout,QMessageBox)
from PySide6.QtCore import Qt


class ProdutoDialog(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Cadastrar Produto")
        self.setModal(True)
        self.resize(400, 220)




        self._criar_campos()
        self._criar_botoes()

    def _criar_campos(self):
        form = QFormLayout()

        #campo
        self.nome_input = QLineEdit(self)
        self.nome_input.setGeometry(20, 70, 358, 30)
        self.nome_input.setStyleSheet("""QLineEdit { border: 1px solid #ced4da; border-radius: 5px; padding-left: 8px; font-size: 12px;
        background-color: #ffffff;}QLineEdit:focus {border: 1px solid #0d6efd; background-color: #f8f9fa; 
        }""")

       
        #form.addRow("Nome do Produto:", self.nome_input)

        #self.main_layout = QVBoxLayout(self)
        #self.main_layout.addLayout(form)



    def _criar_botoes(self):
        botoes = QHBoxLayout()


        #botão salva
        btn_salvar = QPushButton("Salvar", self)
        btn_salvar.setGeometry(20, 150, 130, 30) 
        btn_salvar.clicked.connect(self._validar)
        btn_salvar.setStyleSheet("""QPushButton {background-color: green;color: white;border: none;border-radius: 5px;
        font-size: 13px;font-weight: bold;}QPushButton:hover {background-color: #green;}QPushButton:pressed {background-color: #842029;}""")
        btn_salvar.setCursor(Qt.PointingHandCursor)

        #botão cancelar 
        btn_cancelar = QPushButton("Cancelar", self)
        btn_cancelar.setGeometry(245, 150, 130, 30) 
        btn_cancelar.clicked.connect(self.reject)
        btn_cancelar.setStyleSheet("""QPushButton {background-color: #dc1232;color: white;border: none;border-radius: 5px;
        font-size: 13px;font-weight: bold;}QPushButton:hover {background-color: #bb2d3b;}QPushButton:pressed {background-color: #842029;}""")
        btn_cancelar.setCursor(Qt.PointingHandCursor)



       

    def _validar(self):
        if not self.nome_input.text().strip():
            QMessageBox.warning(self, "Erro", "O nome do produto é obrigatório.")
            return

        self.accept()

    def get_dados(self):
        return {
            "nome": self.nome_input.text().strip()
        }
