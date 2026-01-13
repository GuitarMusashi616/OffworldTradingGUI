# pyright: strict

from IMarketPrices import IMarketPrices
from Resource import Resource

class MarketPrices(IMarketPrices):
    def get_price(self, resource: Resource, amount: int = 1) -> int:
        return 40 * amount