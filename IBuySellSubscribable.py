from abc import ABC, abstractmethod

from IBuyListener import IBuyListener
from ISellListener import ISellListener

class IBuySellSubscribable(ABC):
    @abstractmethod
    def subscribe_on_buy(self, buy_listener: IBuyListener):
        pass

    @abstractmethod
    def subscribe_on_sell(self, sell_listener: ISellListener):
        pass