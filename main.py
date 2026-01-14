from BuySellEventsHandler import BuySellEventsHandler
from FixedMarketPrices import FixedMarketPrices
from Gui import Gui
from ContinuousMarketPrices import ContinuousMarketPrices
from BuySellEventsBus import BuySellEventsBus
from Resource import Resource
from TestRunner import TestRunner
from Wallet import Wallet
from Inventory import Inventory
import tkinter as tk



def main():
    root = tk.Tk()
    market_prices = ContinuousMarketPrices()
    wallet = Wallet(100000)
    inventory = Inventory()
    event_bus = BuySellEventsBus()
    event_handler = BuySellEventsHandler(event_bus, inventory, wallet, market_prices)
    event_bus.subscribe_on_buy(event_handler)
    event_bus.subscribe_on_sell(event_handler)
    Gui(root, market_prices, event_bus, wallet, inventory).root.mainloop()

if __name__ == "__main__":

    # test_case()
    # main()
    TestRunner().run()


