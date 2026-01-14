# pyright: strict

from interfaces.IInventory import IInventory
from Resource import Resource

class Inventory(IInventory):
    def __init__(self):
        self.inventory = {
            Resource.POWER: 0,
            Resource.WATER: 0,
            Resource.FOOD: 0,
            Resource.OXYGEN: 0,
            Resource.FUEL: 0,
            Resource.ALUMINUM: 0,
            Resource.IRON: 0,
            Resource.STEEL: 0,
            Resource.CARBON: 0,
            Resource.SILICON: 0,
            Resource.CHEMICALS: 0,
            Resource.GLASS: 0,
            Resource.ELECTRONICS: 0
        }

    def get_quantity(self, resource: Resource) -> int:
        return self.inventory[resource]

    def set_quantity(self, resource: Resource, quantity: int):
        self.inventory[resource] = quantity