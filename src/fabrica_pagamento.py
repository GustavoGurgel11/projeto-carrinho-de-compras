# Design Pattern: Factory Method
# Categoria: Criacional

from abc import ABC, abstractmethod

from src.pagamento import (
    Pagamento,
    PagamentoPix,
    PagamentoCartao,
    PagamentoBoleto
)


class CriadorPagamento(ABC):

    @abstractmethod
    def criar_estrategia(self):
        pass

    def criar_pagamento(self):
        estrategia = self.criar_estrategia()
        return Pagamento(estrategia)


class CriadorPagamentoPix(CriadorPagamento):

    def criar_estrategia(self):
        return PagamentoPix()


class CriadorPagamentoCartao(CriadorPagamento):

    def criar_estrategia(self):
        return PagamentoCartao()


class CriadorPagamentoBoleto(CriadorPagamento):

    def criar_estrategia(self):
        return PagamentoBoleto()
