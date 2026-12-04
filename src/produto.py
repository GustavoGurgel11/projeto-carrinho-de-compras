# Classe Produto

class Produto:
    def __init__(self, nome, preco, descricao=""):
        self.nome = nome
        self.preco = preco
        self.descricao = descricao

    def exibir_informacoes(self):
        return (
            f"Produto: {self.nome}\n"
            f"Preço: R$ {self.preco:.2f}\n"
            f"Descrição: {self.descricao}"
        )

    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f}"
