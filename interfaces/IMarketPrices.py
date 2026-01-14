# pyright: strict

from abc import ABC, abstractmethod
from Cash import Cash
from Resource import Resource

class IMarketPrices(ABC):
    @abstractmethod
    def get_price(self, resource: Resource, amount: int) -> Cash:
        pass