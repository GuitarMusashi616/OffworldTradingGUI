# pyright: strict

from abc import ABC, abstractmethod

class IWallet(ABC):
    @property
    @abstractmethod
    def cash(self) -> int:
        pass

    @cash.setter
    @abstractmethod
    def cash(self, value: int):
        pass
    