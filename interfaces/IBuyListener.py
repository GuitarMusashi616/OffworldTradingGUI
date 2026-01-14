# pyright: strict

from abc import ABC, abstractmethod

from Resource import Resource

class IBuyListener(ABC):
    @abstractmethod
    def on_buy(self, resource: Resource, amount: int):
        pass