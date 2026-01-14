from BuySellEventsHandler import BuySellEventsHandler
from FixedMarketPrices import FixedMarketPrices
from Gui import Gui
from DynamicMarketPrices import DynamicMarketPrices
from BuySellEventsBus import BuySellEventsBus
from Wallet import Wallet
from Inventory import Inventory
import tkinter as tk


if __name__ == "__main__":
    root = tk.Tk()
    market_prices = DynamicMarketPrices()
    wallet = Wallet()
    inventory = Inventory()
    event_bus = BuySellEventsBus()
    event_handler = BuySellEventsHandler(event_bus, inventory, wallet, market_prices)
    event_bus.subscribe_on_buy(market_prices)
    event_bus.subscribe_on_sell(market_prices)
    event_bus.subscribe_on_buy(event_handler)
    event_bus.subscribe_on_sell(event_handler)

    Gui(root, market_prices, event_bus, wallet, inventory).root.mainloop()