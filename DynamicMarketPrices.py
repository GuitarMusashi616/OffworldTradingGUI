# pyright: strict

from Cash import Cash
from interfaces.IDynamicMarketPrices import IDynamicMarketPrices
from Resource import Resource

class DynamicMarketPrices(IDynamicMarketPrices):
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

    def on_confirmed_sell(self, resource: Resource, amount: int):
        self.prices[resource] -= self.get_marginal_increase(resource, amount)
    
    def on_confirmed_buy(self, resource: Resource, amount: int):
        self.prices[resource] += self.get_marginal_increase(resource, amount)
    
    def get_marginal_increase(self, resource: Resource, amount: int):
        if self.prices[resource] <= 10:
            units_per_dollar_increase = 40/self.prices[resource]
            return amount / units_per_dollar_increase

        if self.prices[resource] <= 100:
            units_per_dollar_increase = 40/(0.1*self.prices[resource]+10)
            return amount / units_per_dollar_increase
            
        units_per_dollar_increase = 40/(0.01*self.prices[resource]+20)
        return amount / units_per_dollar_increase
    
    def get_price(self, resource: Resource, amount: int = 1) -> Cash:
        return self.prices[resource] * amount
    
    def get_max_buyable(self, resource: Resource, cash: Cash) -> int:
        if cash <= 0:
            return 0

        return int(cash // self.prices[resource])