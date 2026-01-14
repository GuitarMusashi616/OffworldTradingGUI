from Cash import Cash
from interfaces.IBuyListener import IBuyListener
from interfaces.IBuySellEvents import IBuySellEvents
from interfaces.IInventory import IInventory
from interfaces.IDynamicMarketPrices import IDynamicMarketPrices
from interfaces.ISellListener import ISellListener
from interfaces.IWallet import IWallet
from Resource import Resource


class BuySellEventsHandler(IBuyListener, ISellListener):
    def __init__(self, event_bus: IBuySellEvents, inventory: IInventory, wallet: IWallet, market_prices: IDynamicMarketPrices):
        self.event_bus = event_bus
        self.inventory = inventory
        self.wallet = wallet
        self.market_prices = market_prices

    def on_buy(self, resource: Resource, amount: int):
        quantity = self.inventory.get_quantity(resource)

        max_buyable = self.market_prices.get_max_buyable(resource, self.wallet.cash)

        amount = min(amount, max_buyable)

        if amount <= 0:
            print(f"Can't afford {resource.name}")
            return

        self.inventory.set_quantity(resource, quantity + amount)
        total_cost = self.market_prices.get_price(resource, amount)
        self.wallet.cash -= total_cost
        print(f"Buying {amount}x {resource.name} for {total_cost.to_currency_string()}")
        self.market_prices.on_confirmed_buy(resource, amount)

    def on_sell(self, resource: Resource, amount: int):
        quantity = self.inventory.get_quantity(resource)
        amount = min(quantity, amount)

        if amount <= 0:
            print(f"Not enough {resource.name}")
            return 

        total_cost = self.market_prices.get_price(resource, -amount)
        self.inventory.set_quantity(resource, quantity - amount)
        self.wallet.cash += total_cost
        print(f"Selling {amount}x {resource.name} to sell for {total_cost.to_currency_string()}")
        self.market_prices.on_confirmed_sell(resource, amount)

    