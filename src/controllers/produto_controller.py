from models.produto import Produto
from data.app_state import app_state


class ProdutoController:
    def listar_produtos(self):
        return app_state.produtos

    def adicionar_produto(self, nome):
        app_state.produtos.append(Produto(nome))

    def remover_produto(self, index):
        if 0 <= index < len(app_state.produtos):
            app_state.produtos.pop(index)
