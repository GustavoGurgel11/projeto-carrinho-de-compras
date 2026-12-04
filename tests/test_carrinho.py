
# Testes do sistema de Carrinho de Compras

import unittest

from src.produto import Produto
from src.carrinho import Carrinho

from src.pagamento import (
    Pagamento,
    PagamentoPix,
    PagamentoCartao
)

from src.fabrica_pagamento import (
    CriadorPagamentoPix,
    CriadorPagamentoCartao,
    CriadorPagamentoBoleto
)


class TestCarrinho(unittest.TestCase):

    def setUp(self):
        self.produto = Produto("Notebook", 3000.00)
        self.carrinho = Carrinho()

    # 1. Testar adição de produto
    def test_adicionar_produto(self):
        self.carrinho.adicionar_produto(self.produto)

        self.assertEqual(len(self.carrinho.itens), 1)

    # 2. Testar cálculo do total
    def test_calcular_total(self):
        self.carrinho.adicionar_produto(self.produto, 2)

        self.assertEqual(self.carrinho.calcular_total(), 6000.00)

    # 3. Testar remoção de produto
    def test_remover_produto(self):
        self.carrinho.adicionar_produto(self.produto)

        resultado = self.carrinho.remover_produto(self.produto)

        self.assertTrue(resultado)
        self.assertEqual(len(self.carrinho.itens), 0)

    # 4. Testar limpeza do carrinho
    def test_limpar_carrinho(self):
        self.carrinho.adicionar_produto(self.produto)

        self.carrinho.limpar_carrinho()

        self.assertEqual(len(self.carrinho.itens), 0)

    # 5. Testar quantidade de itens
    def test_quantidade_itens(self):
        self.carrinho.adicionar_produto(self.produto, 3)

        self.assertEqual(self.carrinho.quantidade_itens(), 3)

    # 6. Testar pagamento via PIX
    def test_pagamento_pix(self):
        pagamento = Pagamento(PagamentoPix())

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("PIX", resultado)

    # 7. Testar pagamento via cartão
    def test_pagamento_cartao(self):
        pagamento = Pagamento(PagamentoCartao())

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("cartão", resultado)

    # 8. Testar quantidade inválida
    def test_quantidade_invalida(self):
        with self.assertRaises(ValueError):
            self.carrinho.adicionar_produto(self.produto, 0)

    # 9. Testar Factory Method com PIX
    def test_factory_method_pix(self):
        criador = CriadorPagamentoPix()
        pagamento = criador.criar_pagamento()

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("PIX", resultado)

    # 10. Testar Factory Method com cartão
    def test_factory_method_cartao(self):
        criador = CriadorPagamentoCartao()
        pagamento = criador.criar_pagamento()

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("cartão", resultado)

    # 11. Testar Factory Method com boleto
    def test_factory_method_boleto(self):
        criador = CriadorPagamentoBoleto()
        pagamento = criador.criar_pagamento()

        resultado = pagamento.realizar_pagamento(100)

        self.assertIn("Boleto", resultado)


if __name__ == "__main__":
    unittest.main()
