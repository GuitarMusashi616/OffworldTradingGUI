# pyright: strict

from IBuyListener import IBuyListener
from IMarketPrices import IMarketPrices
from ISellListener import ISellListener
from Resource import Resource
import math

class DynamicMarketPrices(IMarketPrices, IBuyListener, ISellListener):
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

    def on_sell(self, resource: Resource, amount: int):
        pass
    
    def on_buy(self, resource: Resource, amount: int):
        if self.prices[resource] <= 10:
            units_per_dollar_increase = 40/self.prices[resource]
            self.prices[resource] += math.floor(amount / units_per_dollar_increase)
            return

        if self.prices[resource] <= 100:
            units_per_dollar_increase = 40/(0.1*self.prices[resource]+10)
            self.prices[resource] += math.floor(amount / units_per_dollar_increase)
            return

        units_per_dollar_increase = 40/(0.01*self.prices[resource]+20)
        self.prices[resource] += math.floor(amount / units_per_dollar_increase)


    def get_price(self, resource: Resource, amount: int = 1) -> int:
        return self.prices[resource] * amount