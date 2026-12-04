# Módulo de pagamento
# Design Pattern: Strategy

from abc import ABC, abstractmethod


class EstrategiaPagamento(ABC):

    @abstractmethod
    def pagar(self, valor):
        pass


class PagamentoPix(EstrategiaPagamento):

    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado via PIX."


class PagamentoCartao(EstrategiaPagamento):

    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado via cartão."


class PagamentoBoleto(EstrategiaPagamento):

    def pagar(self, valor):
        return f"Boleto gerado no valor de R$ {valor:.2f}."


class Pagamento:
    def __init__(self, estrategia):
        self.estrategia = estrategia

    def realizar_pagamento(self, valor):
        if valor <= 0:
            raise ValueError("O valor deve ser maior que zero.")

        return self.estrategia.pagar(valor)
