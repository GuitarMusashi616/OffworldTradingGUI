# pyright: strict

from decimal import Decimal, Context, setcontext
from interfaces.IDynamicMarketPrices import IDynamicMarketPrices
from Resource import Resource
from Cash import Cash  # Assuming Cash class is in Cash.py

# Set global precision high enough to prevent drift even with billions of dollars
# Standard float is ~15 digits. We use 50 to ensure perfect conservation.
setcontext(Context(prec=50))

class ContinuousMarketPrices(IDynamicMarketPrices):
    def __init__(self):
        # We store initial prices as Decimals for precision math
        self.initial_prices = {
            Resource.POWER: Decimal('40'),
            Resource.WATER: Decimal('20'),
            Resource.FOOD: Decimal('60'),
            Resource.OXYGEN: Decimal('40'),
            Resource.FUEL: Decimal('40'),
            Resource.ALUMINUM: Decimal('20'),
            Resource.IRON: Decimal('20'),
            Resource.STEEL: Decimal('60'),
            Resource.CARBON: Decimal('20'),
            Resource.SILICON: Decimal('20'),
            Resource.CHEMICALS: Decimal('80'),
            Resource.GLASS: Decimal('80'),
            Resource.ELECTRONICS: Decimal('100')
        }
        
        self.net_supply = {r: Decimal('0') for r in Resource}
        
        # Liquidity Constant as Decimal
        self.k = Decimal('0.0035')

    def _calculate_integral_value(self, resource: Resource, delta_s: int) -> Decimal:
        """
        Performs the integration using high-precision Decimal math.
        """
        p0 = self.initial_prices[resource]
        s_start = self.net_supply[resource]
        s_end = s_start + Decimal(delta_s)
        
        # We use Decimal.exp() instead of math.exp() to maintain precision
        # Term = e^(-k * s_end) - e^(-k * s_start)
        term_end = (-self.k * s_end).exp()
        term_start = (-self.k * s_start).exp()
        
        term = term_end - term_start
        
        # Result = (P0 / -k) * term
        total_value = (p0 / -self.k) * term
        
        return total_value

    def on_confirmed_sell(self, resource: Resource, amount: int):
        self.net_supply[resource] += Decimal(amount)
    
    def on_confirmed_buy(self, resource: Resource, amount: int):
        self.net_supply[resource] -= Decimal(amount)

    def get_price(self, resource: Resource, amount: int = 1) -> Cash:
        """
        Returns a Cash object representing the Cost (if buying) or Revenue (if selling).
        """
        # +amount = Buy = Remove Supply (-amount)
        # -amount = Sell = Add Supply (+amount)
        delta_s = -amount
        
        # Calculate in high precision Decimal
        value = self._calculate_integral_value(resource, delta_s)
        
        # Return absolute value wrapped in Cash
        return Cash(abs(value)) # type: ignore

    def get_max_buyable(self, resource: Resource, cash: Cash) -> int:
        """
        Calculates max affordable units using Decimal.ln()
        """
        # Convert Cash input to Decimal for calculation
        c_val = cash.get_dec()
        
        if c_val <= 0:
            return 0
            
        p0 = self.initial_prices[resource]
        s_start = self.net_supply[resource]
        
        # Spot Price = P0 * e^(-k * s)
        p_spot = p0 * (-self.k * s_start).exp()
        
        # Inverse Integral: q = (1/k) * ln( (Cash * k / P_spot) + 1 )
        try:
            inner_term = (c_val * self.k / p_spot) + Decimal('1')
            
            # Use Decimal.ln() 
            q = (Decimal('1') / self.k) * inner_term.ln()
            
            return int(q) # Truncate to integer
        except:
            return 0