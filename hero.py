#Kent Tran, Matthew Trinh
#Group 16
#October 28, 2025
#Dungeons and Monsters

import random
from entity import Entity

class Hero(Entity):
  def __init__(self, name):
    """
    Initializes hero with a name and max hp using the super constructor. Sets the location to [0, 0].
    """
    super().__init__(name, 25)
    self._loc = [0, 0]

  @property
  def location(self):
    """
    Getters for the location attribute.
    """
    return self._loc

  def attack(self, entity):
    """
    Attacks the entity with a random amount of damage between 2 and 5. Call the take_damage method on the entity.
    Returns a string describing the attack.
    """
    damage = random.randint(2, 5)
    entity.take_damage(damage)
    return f"{self.name} attacks {entity.name} for {damage} damage!"

  def go_north(self, map_obj):
    """
    Moves the hero north by decrementing the row index of the location.
    If the new location is out of bounds, return 'o'.
    """
    new_row = self._loc[0] - 1
    if new_row >= 0:
      self._loc[0] = new_row
      return map_obj[self._loc[0]][self._loc[1]]
    return 'o'

  def go_south(self, map_obj):
    """
    Moves the hero south by incrementing the row index of the location.
    If the new location is out of bounds, return 'o'.
    """
    new_row = self._loc[0] + 1
    if new_row < len(map_obj):
      self._loc[0] = new_row
      return map_obj[self._loc[0]][self._loc[1]]
    return 'o'

  def go_west(self, map_obj):
    """
    Moves the hero west by decrementing the column index of the location.
    If the new location is out of bounds, return 'o'.
    """
    new_col = self._loc[1] - 1
    if new_col >= 0:
      self._loc[1] = new_col
      return map_obj[self._loc[0]][self._loc[1]]
    return 'o'

  def go_east(self, map_obj):
    """
    Moves the hero east by incrementing the column index of the location.
    If the new location is out of bounds, return 'o'.
    """
    new_col = self._loc[1] + 1
    if new_col < len(map_obj[self._loc[0]]):
      self._loc[1] = new_col
      return map_obj[self._loc[0]][self._loc[1]]
    return 'o'
    