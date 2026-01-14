from unittest import TestCase, main

from ContinuousMarketPrices import ContinuousMarketPrices
from Resource import Resource

class ContinuousMarketPricesTest(TestCase):
    def test_continuity(self):
        market_prices = ContinuousMarketPrices()
        starting_cash = 100_000
        cash = starting_cash
        cost = market_prices.get_price(Resource.STEEL, 100)
        cash -= cost
        market_prices.on_confirmed_buy(Resource.STEEL, 100)
        print(f"Buying {100}x {Resource.STEEL} for ${cost: .2f}")

        gain = market_prices.get_price(Resource.STEEL, -100)
        cash += gain
        print(f"Selling {100}x {Resource.STEEL} for ${gain: .2f}")

        assert starting_cash == cash, "Cash is not conserved"

if __name__ == "__main__":
    main()