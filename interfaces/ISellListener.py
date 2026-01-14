# pyright: strict

from abc import ABC, abstractmethod

from Resource import Resource

class ISellListener(ABC):
    @abstractmethod
    def on_sell(self, resource: Resource, amount: int):
        pass