# pyright: strict

from typing import List
from interfaces.IBuyListener import IBuyListener
from interfaces.IBuySellEvents import IBuySellEvents
from interfaces.IBuySellSubscribable import IBuySellSubscribable
from interfaces.ISellListener import ISellListener
from Resource import Resource

class BuySellEventsBus(IBuySellEvents, IBuySellSubscribable):
    def __init__(self):
        self.buy_listeners: List[IBuyListener] = []
        self.sell_listeners: List[ISellListener] = []
    
    def subscribe_on_buy(self, buy_listener: IBuyListener):
        self.buy_listeners.append(buy_listener)

    def subscribe_on_sell(self, sell_listener: ISellListener):
        self.sell_listeners.append(sell_listener)
    
    def on_buy(self, resource: Resource, amount: int):
        for listener in self.buy_listeners:
            listener.on_buy(resource, amount)

    def on_sell(self, resource: Resource, amount: int):
        for listener in self.sell_listeners:
            listener.on_sell(resource, amount)

