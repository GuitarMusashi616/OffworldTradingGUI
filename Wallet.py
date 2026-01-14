# pyright: strict

from Cash import Cash
from interfaces.IWallet import IWallet


class Wallet(IWallet):
    def __init__(self, starting_cash: int=2000):
        self._cash = Cash(starting_cash)

    @property
    def cash(self) -> Cash:
        return self._cash
        
    @cash.setter
    def cash(self, value: Cash):
        self._cash = value
    
