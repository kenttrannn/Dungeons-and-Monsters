#Kent Tran, Matthew Trinh
#Group 16
#October 28, 2025
#Dungeons and Monsters

from abc import ABC, abstractmethod

class Entity(ABC):
  def __init__(self, name, max_hp):
    """
    Initializes an entity with a name and max hp.
    """
    self._name = name
    self._max_hp = max_hp
    self._hp = max_hp

  @property
  def name(self):
    """
    Getters for the name attribute.
    """
    return self._name

  @property
  def hp(self):
    """
    Getters for the hp attribute.
    """
    return self._hp
  
  def take_damage(self, damage):
    """
    Takes damage from an attack, if damage is greater than hp, then hp is set to 0.
    """
    self._hp -= damage
    if self._hp < 0:
      self._hp = 0

  def heal(self):
    """
    Heals the entity to full health.
    """
    self._hp = self._max_hp

  def __str__(self) -> str:
    return f"{self.name}\nHP: {self._hp}/{self._max_hp}"

  @abstractmethod
  def attack(self, entity) -> str:
    """
    Abstract method for the attack method.
    """
    pass