# pyright: strict

from interfaces.IDynamicMarketPrices import IDynamicMarketPrices
from Resource import Resource
import math

class ContinuousMarketPrices(IDynamicMarketPrices):
    def __init__(self):
        self.initial_prices = {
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
        self.net_supply = {r: 0 for r in Resource}
        self.k = 0.0035

    def _calculate_integral_value(self, resource: Resource, delta_s: int) -> float:
        p0 = self.initial_prices[resource]
        s_start = self.net_supply[resource]
        s_end = s_start + delta_s
        term = math.exp(-self.k * s_end) - math.exp(-self.k * s_start)
        return (p0 / -self.k) * term

    def on_confirmed_sell(self, resource: Resource, amount: int):
        self.net_supply[resource] += amount
    
    def on_confirmed_buy(self, resource: Resource, amount: int):
        self.net_supply[resource] -= amount

    def get_price(self, resource: Resource, amount: int = 1) -> int:
        cost = self._calculate_integral_value(resource, -amount)
        return int(abs(cost))

    def get_sell_revenue(self, resource: Resource, amount: int) -> int:
        revenue = self._calculate_integral_value(resource, amount)
        return int(abs(revenue))
    
    def get_max_buyable(self, resource: Resource, cash: int) -> int:
        if cash <= 0:
            return 0
        p0 = self.initial_prices[resource]
        s_start = self.net_supply[resource]
        p_spot = p0 * math.exp(-self.k * s_start)
        try:
            q = (1.0 / self.k) * math.log((cash * self.k / p_spot) + 1)
            return int(math.floor(q))
        except ValueError:
            return 0