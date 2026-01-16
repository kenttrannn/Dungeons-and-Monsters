#Kent Tran, Matthew Trinh
#Group 16
#October 28, 2025
#Dungeons and Monsters

class Map:
  _instance = None
  _initialized = False

  def __new__(cls):
    """
    If map has not been constructed, then construct it and store it in the instance variable.
    If map has been constructed, then return the instance variable.
    """
    if cls._instance is None:
      cls._instance = object.__new__(cls)
    return cls._instance

  def __init__(self):
    """
    If the map has not been initialized, then create and fill the 2D map list from the map.txt file.
    Create and fill the 2D revealed map with false values.
    """
    if not Map._initialized:
      self._map = [] 
      with open("map.txt", "r") as file:
        for line in file:
          row = list(line.strip())
          self._map.append(row)

      self._revealed = []
      for i in range(len(self._map)):
        self._revealed.append([False] * len(self._map[i]))
      Map._initialized = True

  def __getitem__(self, row):
    """
    Overloaded operator to return the specified row of the map.
    """
    return self._map[row]

  def __len__(self):
    """
    Return the number of rows in the map list.
    """
    return len(self._map)

  def show_map(self, loc):
    """
    Return the map as a string in the format of a 5x5 matrix of characters where revealed locations are the
    characters from the map, unrevealed locations are 'x's, and the hero location is a '*'.
    """
    map_str = ""
    for row in range(len(self._map)):
      for col in range(len(self._map[row])):
        if loc[0] == row and loc[1] == col:
          map_str += "*"
        elif self._revealed[row][col]:
          map_str += self._map[row][col]
        else:
          map_str += "x"
      map_str += "\n"
    return map_str.strip()

  def reveal(self, loc):
    """
    Set the value in the revealed map at the specified location to true.
    """
    self._revealed[loc[0]][loc[1]] = True

  def remove_at_loc(self, loc):
    """
    Overwrites the character at the specified location with an 'n'.
    """
    self._map[loc[0]][loc[1]] = 'n'
