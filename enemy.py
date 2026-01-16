#Kent Tran, Matthew Trinh
#Group 16
#October 28, 2025
#Dungeons and Monsters

import random
from entity import Entity

class Enemy(Entity):
  def __init__(self):
    """
    Initializes an enemy with a random name and max hp. 
    Uses the superclass constructor to set the name and max hp.
    """
    names = ["Goblin", "Ghoul", "Vampire", "Skeleton", "Zombie"]
    name = random.choice(names)
    max_hp = random.randint(4, 8)
    super().__init__(name, max_hp)

  def attack(self, entity):
    """
    Attacks the entity with a random amount of damage between 1 and 4. Calls the take_damage method on the entity.
    Returns a string describing the attack.
    """
    damage  = random.randint(1, 4)
    entity.take_damage(damage)
    return f"{self.name} attacks {entity.name} for {damage} damage!"