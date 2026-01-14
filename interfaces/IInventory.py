# pyright: strict

from abc import ABC, abstractmethod

from Resource import Resource

class IInventory(ABC):
    @abstractmethod
    def get_quantity(self, resource: Resource) -> int:
        pass

    @abstractmethod
    def set_quantity(self, resource: Resource, quantity: int):
        pass