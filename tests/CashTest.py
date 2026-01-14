import unittest
import math

from Cash import Cash

class CashTest(unittest.TestCase):
    
    def test_display_formats(self):
        c = Cash(1234.5678)
        self.assertEqual(c.to_int(), 1234)
        self.assertEqual(c.to_currency_string(), "$1,234.57")
        print(f"Display Test: {c} -> Int: {c.to_int()}")

    def test_basic_arithmetic(self):
        c1 = Cash(100)
        c2 = Cash(50)
        
        self.assertEqual((c1 + c2).to_int(), 150)
        self.assertEqual((c1 - 25).to_int(), 75) # Cash - Int
        self.assertEqual((c1 * 2).to_int(), 200)  # Cash * Int
        self.assertEqual((c1 / 2).to_int(), 50)   # Cash / Int
        print("Basic Arithmetic: Passed")

    def test_precision_handling(self):
        # Float math usually fails this: 0.1 + 0.2 != 0.3
        c1 = Cash(0.1)
        c2 = Cash(0.2)
        result = c1 + c2
        self.assertEqual(result, Cash(0.3)) 
        print(f"Precision Test: 0.1 + 0.2 = {result._d} (Correct)")

    def test_integration_with_market_math(self):
        """
        Simulate the exact math used in ContinuousMarketPrices
        """
        print("\n--- Market Integration Test ---")
        
        # 1. Simulate 'get_max_buyable' logic
        # Logic: q = (1/k) * math.log( (cash * k / p_spot) + 1 )
        cash = Cash(10000)
        k = 0.0035
        p_spot = 40.0
        
        # Testing operations: Cash * float / float + int
        term_inside_log = (cash * k / p_spot) + 1
        
        # Testing compatibility with math.log (Requires __float__)
        q = (1.0 / k) * math.log(term_inside_log)
        
        buyable = int(math.floor(q))
        print(f"Max Buyable Calculation: {buyable} units (Cash treated as number seamlessly)")
        self.assertTrue(buyable > 0)

        # 2. Simulate 'Conservation of Money' loop
        start_cash = Cash(100_000)
        wallet = start_cash
        
        # Simulate Cost Calculation (Integral math returns floats)
        # We assume the Market class now returns Cash or floats. 
        # Even if it returns floats, Cash needs to handle them.
        cost_float = 7184.32198 # Arbitrary precise cost
        
        # Operation: cash -= cost
        wallet -= cost_float
        print(f"After Buy: {wallet.to_currency_string()}")
        
        # Operation: cash += gain (same amount for conservation)
        gain_float = 7184.32198
        wallet += gain_float
        print(f"After Sell: {wallet.to_currency_string()}")
        
        # Check equality
        self.assertEqual(wallet, start_cash)
        print("Conservation Test: Passed")

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)