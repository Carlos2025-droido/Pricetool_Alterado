class AppState:
    def __init__(self):
        self.insumos = []
        self.produtos = []
        self.composicoes = []


# instância única (singleton simples)
app_state = AppState()
