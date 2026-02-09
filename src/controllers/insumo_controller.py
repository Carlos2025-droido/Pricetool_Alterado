from models.insumo import Insumo
from data.app_state import app_state


class InsumoController:
    def listar_insumos(self):
        return app_state.insumos

    def adicionar_insumo(
        self,
        nome,
        valor_compra,

        quantidade_comercial,
        unidade_comercial,

        conteudo_por_unidade,
        unidade_fisica,
        dimensao
    ):
        insumo = Insumo(
            nome=nome,
            valor_compra=valor_compra,

            quantidade_comercial=quantidade_comercial,
            unidade_comercial=unidade_comercial,

            conteudo_por_unidade=conteudo_por_unidade,
            unidade_fisica=unidade_fisica,
            dimensao=dimensao
        )

        app_state.insumos.append(insumo)

    def remover_insumo(self, index):
        if 0 <= index < len(app_state.insumos):
            app_state.insumos.pop(index)
