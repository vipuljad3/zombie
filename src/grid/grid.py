from abc import ABC
from src.entities.base_entity import Entity
from src.entities.creatures import Creature
from src.entities.zombies import Zombie


class Grid(ABC):
    ## Grid is the main frame for the zombies to move and creatures to exist, It handles movement and infection.
    def __init__(self, grid_size: int):
        self.grid_size = grid_size

        self.grid = [[Entity(w, h) for w in range(grid_size)] for h in range(grid_size)]
        self.zombie_end = []

    def add_entity(self, x: int, y: int, entity: Entity):
        ## Adds new zombie, Only one zombie can be added to a position.
        if isinstance(self.grid[y][x], Zombie):
            print(
                f"Can not re-assign object at ({x},{y}) as {entity(x, y).get_entity_name()} as This is already a {self.grid[y][x].get_entity_name()}"
            )
            return
        self.grid[y][x] = entity(x, y)

    def move_zombie_coordinates(self, move, zx: int, zy: int):
        # gets the next position that the zombie should be moving on to:
        if not isinstance(self.grid[zy][zx], Zombie): # Check if the position is a zombie class, Ignore if not.
            return
        x, y = zx, zy

        nx, ny = None, None
        ## Movement along the axis, 
        if move.upper() == "D":
            ny = y + 1
            nx = x
        elif move.upper() == "R":
            ny = y
            nx = x + 1
        elif move.upper() == "U":
            ny = y - 1
            nx = x
        elif move.upper() == "L":
            ny = y
            nx = x - 1
        # logic to handle wraping around the grid, if the size exceeds the limit set to zero and vice versa.
        if nx < 0:
            nx = self.grid_size - 1
        if nx > self.grid_size - 1:
            nx = 0
        if ny < 0:
            ny = self.grid_size - 1
        if ny > self.grid_size - 1:
            ny = 0
        print(
            f"Zombie {self.grid[zy][zx].id} will be moving {move} to position ({nx,ny})"
        )
        return nx, ny

    def infection(self, x, y):
        ## To detect if the new position of the zombie interfares with existing creature.
        if self.grid[y][x].get_entity_name() == "Creature":
            print("Zombie infects a creature")
            return True
        return False

    def display_grid(self):
        ## Function to display Grid as a matrix
        for row in self.grid:
            print(" ".join(str(r) for r in row))

    def move_sequence(self, move_sequence_list: list, x, y):
        ## Follows the provided move sequence. 
        # x, y = zombie.get_position()
        infected = []

        for index, move in enumerate(move_sequence_list):
            # gets the next move position
            nx, ny = self.move_zombie_coordinates(move, x, y)
            if self.infection(nx, ny):
                ## Check if any creature will be infected beforehand.
                infected.append((nx, ny))
            # change the zombie position in zombie class, as well as on the grid, (redundant)
            self.grid[y][x].move(nx, ny)
            self.grid[ny][nx] = self.grid[y][x]
            if (x, y) not in infected and (x, y) not in self.zombie_end:
                # if zombie infects a creature we do not want to re assign entity at that position as it will become another zombie.
                self.grid[y][x] = Entity(x, y)
            x, y = nx, ny
            ##
            self.display_grid()
            ##
            if index == len(move_sequence_list) - 1:
                ## Appends the final position of each zombie. 
                self.zombie_end.append((nx, ny))
        print(f"Creatures infected at position {infected}") if infected else ""
        print(f"Zombie End Location {self.zombie_end}") if self.zombie_end else ""
        for creatures in infected:
            ## New Infection logic, Assigns zombie class to the new infections and they go through their movement recusively -
            nix, niy = creatures
            self.grid[niy][nix] = Zombie(nix, niy)
            self.move_sequence(move_sequence_list, nix, niy)

    def get_creatures_position(self):
        ## Get all the left over creatures. 
        last_creatures = []
        for y in range(len(self.grid)):
            for x in range(len(self.grid[y])):
                if self.grid[y][x].get_entity_name() == "Creature":
                    last_creatures.append((x, y))
        return last_creatures

    def __repr__(self):
        ## print function override to print matrix and counts of zombie and creatures.
        self.display_grid()
        print_string = f"Zombie Position {self.zombie_end} \n Creature Positions {self.get_creatures_position()}"
        return print_string
