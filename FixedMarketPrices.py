# pyright: strict

from interfaces.IMarketPrices import IMarketPrices
from Resource import Resource

class FixedMarketPrices(IMarketPrices):
    def __init__(self):
        self.prices = {
            Resource.POWER: 40,
            Resource.WATER: 20,
            Resource.FOOD: 60,
            Resource.OXYGEN: 40,
            Resource.FUEL: 40,
            Resource.ALUMINUM: 20,
            Resource.IRON: 20,
            Resource.STEEL: 60,
            Resource.CARBON: 20,
            Resource.SILICON: 20,
            Resource.CHEMICALS: 80,
            Resource.GLASS: 80,
            Resource.ELECTRONICS: 100
        }

    def get_price(self, resource: Resource, amount: int = 1) -> int:
        return self.prices[resource] * amount