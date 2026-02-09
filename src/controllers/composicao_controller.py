from models.item_composicao import ItemComposicao
from data.app_state import app_state


class ComposicaoController:
    def adicionar_item(self, produto, insumo, quantidade):
        app_state.composicoes.append(
            ItemComposicao(produto, insumo, quantidade)
        )

    def remover_item(self, index):
        if 0 <= index < len(app_state.composicoes):
            app_state.composicoes.pop(index)

    def listar_por_produto(self, produto):
        return [c for c in app_state.composicoes if c.produto == produto]
