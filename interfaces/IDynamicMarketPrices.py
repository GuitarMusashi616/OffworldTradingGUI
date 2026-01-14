from abc import ABC, abstractmethod

from Cash import Cash
from interfaces.IMarketPrices import IMarketPrices
from Resource import Resource

class IDynamicMarketPrices(IMarketPrices):
    @abstractmethod
    def on_confirmed_buy(self, resource: Resource, amount: int):
        pass

    @abstractmethod
    def on_confirmed_sell(self, resource: Resource, amount: int):
        pass

    @abstractmethod
    def get_max_buyable(self, resource: Resource, cash: Cash) -> int:
        pass