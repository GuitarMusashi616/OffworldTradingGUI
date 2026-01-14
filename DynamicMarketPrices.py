# pyright: strict

from interfaces.IDynamicMarketPrices import IDynamicMarketPrices
from Resource import Resource
import math

class DynamicMarketPrices(IDynamicMarketPrices):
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

    def on_confirmed_sell(self, resource: Resource, amount: int):
        self.prices[resource] -= self.get_marginal_increase(resource, amount)
    
    def on_confirmed_buy(self, resource: Resource, amount: int):
        self.prices[resource] += self.get_marginal_increase(resource, amount)
    
    def get_marginal_increase(self, resource: Resource, amount: int):
        if self.prices[resource] <= 10:
            units_per_dollar_increase = 40/self.prices[resource]
            return math.floor(amount / units_per_dollar_increase)

        if self.prices[resource] <= 100:
            units_per_dollar_increase = 40/(0.1*self.prices[resource]+10)
            return math.floor(amount / units_per_dollar_increase)
            

        units_per_dollar_increase = 40/(0.01*self.prices[resource]+20)
        return math.floor(amount / units_per_dollar_increase)
    
    def get_price(self, resource: Resource, amount: int = 1) -> int:
        return self.prices[resource] * amount
    
    def get_max_buyable(self, resource: Resource, cash: int) -> int:
        if cash <= 0:
            return 0

        return cash // self.prices[resource]