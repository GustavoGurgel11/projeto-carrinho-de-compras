# Classe ItemCarrinho

class ItemCarrinho:
    def __init__(self, produto, quantidade=1):
        self.produto = produto
        self.quantidade = quantidade

    def calcular_subtotal(self):
        return self.produto.preco * self.quantidade

    def aumentar_quantidade(self, quantidade):
        if quantidade > 0:
            self.quantidade += quantidade

    def diminuir_quantidade(self, quantidade):
        if 0 < quantidade <= self.quantidade:
            self.quantidade -= quantidade

    def __str__(self):
        return (
            f"{self.produto.nome} | "
            f"Quantidade: {self.quantidade} | "
            f"Subtotal: R$ {self.calcular_subtotal():.2f}"
        )
