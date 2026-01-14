# pyright: strict

from interfaces.IWallet import IWallet


class Wallet(IWallet):
    def __init__(self, starting_cash: int=2000):
        self._cash = starting_cash

    @property
    def cash(self) -> int:
        return self._cash
        
    @cash.setter
    def cash(self, value: int):
        self._cash = value
    
