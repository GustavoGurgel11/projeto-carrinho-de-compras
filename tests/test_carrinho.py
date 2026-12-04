# Testes do carrinho

import unittest

from src.produto import Produto
from src.carrinho import Carrinho
from src.pagamento import (
    Pagamento,
    PagamentoPix,
    PagamentoCartao
)


class TestCarrinho(unittest.TestCase):

    def setUp(self):
        self.produto = Produto("Notebook", 3000.00)
        self.carrinho = Carrinho()

    def test_adicionar_produto(self):
        self.carrinho.adicionar_produto(self.produto)

        self.assertEqual(len(self.carrinho.itens), 1)

    def test_calcular_total(self):
        self.carrinho.adicionar_produto(self.produto, 2)

        self.assertEqual(self.carrinho.calcular_total(), 6000.00)

    def test_remover_produto(self):
        self.carrinho.adicionar_produto(self.produto)

        resultado = self.carrinho.remover_produto(self.produto)

        self.assertTrue(resultado)
        self.assertEqual(len(self.carrinho.itens), 0)

    def test_limpar_carrinho(self):
        self.carrinho.adicionar_produto(self.produto)

        self.carrinho.limpar_carrinho()

        self.assertEqual(len(self.carrinho.itens), 0)

    def test_quantidade_itens(self):
        self.carrinho.adicionar_produto(self.produto, 3)

        self.assertEqual(self.carrinho.quantidade_itens(), 3)

    def test_pagamento_pix(self):
        pagamento = Pagamento(PagamentoPix())

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("PIX", resultado)

    def test_pagamento_cartao(self):
        pagamento = Pagamento(PagamentoCartao())

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("cartão", resultado)

    def test_quantidade_invalida(self):
        with self.assertRaises(ValueError):
            self.carrinho.adicionar_produto(self.produto, 0)


if __name__ == "__main__":
    unittest.main()
  
