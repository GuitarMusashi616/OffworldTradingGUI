# pyright: strict

from abc import ABC, abstractmethod
from Resource import Resource

class IMarketPrices(ABC):
    @abstractmethod
    def get_price(self, resource: Resource, amount: int) -> int:
        pass