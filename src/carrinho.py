# Classe Carrinho

from src.item_carrinho import ItemCarrinho


class Carrinho:
    def __init__(self):
        self.itens = []

    def adicionar_produto(self, produto, quantidade=1):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        for item in self.itens:
            if item.produto == produto:
                item.aumentar_quantidade(quantidade)
                return

        novo_item = ItemCarrinho(produto, quantidade)
        self.itens.append(novo_item)

    def remover_produto(self, produto):
        for item in self.itens:
            if item.produto == produto:
                self.itens.remove(item)
                return True

        return False

    def calcular_total(self):
        return sum(
            item.calcular_subtotal()
            for item in self.itens
        )

    def listar_itens(self):
        if not self.itens:
            return "Carrinho vazio."

        return "\n".join(str(item) for item in self.itens)

    def limpar_carrinho(self):
        self.itens.clear()

    def quantidade_itens(self):
        return sum(item.quantidade for item in self.itens)
