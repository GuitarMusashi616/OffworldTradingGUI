from abc import ABC, abstractmethod

from interfaces.IBuyListener import IBuyListener
from interfaces.ISellListener import ISellListener

class IBuySellSubscribable(ABC):
    @abstractmethod
    def subscribe_on_buy(self, buy_listener: IBuyListener):
        pass

    @abstractmethod
    def subscribe_on_sell(self, sell_listener: ISellListener):
        pass