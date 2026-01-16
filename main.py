#Kent Tran, Matthew Trinh
#Group 16
#October 28, 2025
#Dungeons and Monsters

import random
import check_input
from enemy import Enemy
from hero import Hero
from map import Map

def main():
  name = input("What is your name, traveler? ")
  hero = Hero(name)
  
  dungeon_map = Map()
  dungeon_map.reveal(hero.location)

  game_over = False
  while not game_over and hero.hp > 0:
    print(hero)
    print(dungeon_map.show_map(hero.location))

    print("1. Go North")
    print("2. Go South")
    print("3. Go East")
    print("4. Go West")
    print("5. Quit")

    choice = check_input.get_int_range("Enter your choice: ", 1, 5)

    if choice == 1:
      result = hero.go_north(dungeon_map)
    elif  choice == 2:
      result = hero.go_south(dungeon_map)
    elif choice == 3:
      result = hero.go_east(dungeon_map)
    elif choice == 4:
      result = hero.go_west(dungeon_map)
    else:
      print("Game Over")
      return

    if result != 'o':
      dungeon_map.reveal(hero.location)

    if result == 'o':
      print("You cannot go that way.")
    elif result == 'n':
      print("There is nothing here.")
    elif result == 's':
      print("You wound up back at the start of the dungeon.")
    elif result == 'i':
      print("You found a health potion! You drink it to restore your health.")
      hero.heal()
      dungeon_map.remove_at_loc(hero.location)
    elif result == 'm':
      enemy = Enemy()
      print(f"You have encountered a {enemy.name}!")
      print(enemy)
      
      while enemy.hp > 0 and hero.hp > 0:
        print(f"1. Attack {enemy.name}")
        print("2. Run Away")
        combat_choice = check_input.get_int_range("Enter your choice: ", 1, 2)
        
        if combat_choice == 1:
          print(hero.attack(enemy))
          if enemy.hp > 0:
            print(enemy.attack(hero))
          else:
            print(f"You have slain a {enemy.name}!")
            dungeon_map.remove_at_loc(hero.location)
        else:
          print("You ran away!")
          directions = [hero.go_north, hero.go_south, hero.go_east, hero.go_west]
          run_result = 'o'
          while run_result == 'o':
            run_direction = random.choice(directions)
            run_result = run_direction(dungeon_map)
          dungeon_map.reveal(hero.location)
          break
    elif result == 'f':
      print("Congratulations! You have found the exit!")
      game_over = True

  if hero.hp <= 0:
    print("You have been slain...")

main()