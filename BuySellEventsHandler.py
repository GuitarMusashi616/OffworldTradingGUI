from IBuyListener import IBuyListener
from IBuySellEvents import IBuySellEvents
from IInventory import IInventory
from IMarketPrices import IMarketPrices
from ISellListener import ISellListener
from IWallet import IWallet
from Resource import Resource


class BuySellEventsHandler(IBuyListener, ISellListener):
    def __init__(self, event_bus: IBuySellEvents, inventory: IInventory, wallet: IWallet, market_prices: IMarketPrices):
        self.event_bus = event_bus
        self.inventory = inventory
        self.wallet = wallet
        self.market_prices = market_prices

    def on_buy(self, resource: Resource, amount: int):
        quantity = self.inventory.get_quantity(resource)
        price = self.market_prices.get_price(resource, 1)

        # how many can you buy
        # up to amount depending on cash

        max_buyable = self.wallet.cash // price
        amount = min(amount, max_buyable)

        if amount <= 0:
            print(f"Can't afford {resource.name}")
            return

        self.inventory.set_quantity(resource, quantity + amount)
        self.wallet.cash -= price * amount
        print(f"Buying {amount}x {resource.name}")

    def on_sell(self, resource: Resource, amount: int):
        quantity = self.inventory.get_quantity(resource)
        amount = min(quantity, amount)

        if amount <= 0:
            print(f"Not enough {resource.name} to sell")
            return 

        price = self.market_prices.get_price(resource, amount)
        self.inventory.set_quantity(resource, quantity - amount)
        self.wallet.cash += price
        print(f"Selling {amount}x {resource.name}")

    