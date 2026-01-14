# pyright: strict

from abc import ABC, abstractmethod

from Cash import Cash

class IWallet(ABC):
    @property
    @abstractmethod
    def cash(self) -> Cash:
        pass

    @cash.setter
    @abstractmethod
    def cash(self, value: Cash):
        pass
    