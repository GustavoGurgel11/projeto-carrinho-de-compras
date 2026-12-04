# Módulo de notificação
# Design Pattern: Observer

from abc import ABC, abstractmethod


class Observador(ABC):

    @abstractmethod
    def atualizar(self, mensagem):
        pass


class Cliente(Observador):

    def atualizar(self, mensagem):
        print(f"Notificação para o cliente: {mensagem}")


class SistemaNotificacao:

    def __init__(self):
        self.observadores = []

    def adicionar_observador(self, observador):
        self.observadores.append(observador)

    def remover_observador(self, observador):
        if observador in self.observadores:
            self.observadores.remove(observador)

    def notificar(self, mensagem):
        for observador in self.observadores:
            observador.atualizar(mensagem)
