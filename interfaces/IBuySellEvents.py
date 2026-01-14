# pyright: strict

from abc import ABC, abstractmethod
from Resource import Resource

class IBuySellEvents(ABC):
    @abstractmethod
    def on_buy(self, resource: Resource, amount: int):
        pass

    @abstractmethod
    def on_sell(self, resource: Resource, amount: int):
        pass

