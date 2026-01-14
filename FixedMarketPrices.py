# pyright: strict

from Cash import Cash
from interfaces.IMarketPrices import IMarketPrices
from Resource import Resource

class FixedMarketPrices(IMarketPrices):
    def __init__(self):
        self.prices = {
            Resource.POWER: Cash(40),
            Resource.WATER: Cash(20),
            Resource.FOOD: Cash(60),
            Resource.OXYGEN: Cash(40),
            Resource.FUEL: Cash(40),
            Resource.ALUMINUM: Cash(20),
            Resource.IRON: Cash(20),
            Resource.STEEL: Cash(60),
            Resource.CARBON: Cash(20),
            Resource.SILICON: Cash(20),
            Resource.CHEMICALS: Cash(80),
            Resource.GLASS: Cash(80),
            Resource.ELECTRONICS: Cash(100)
        }

    def get_price(self, resource: Resource, amount: int = 1) -> Cash:
        return self.prices[resource] * amount