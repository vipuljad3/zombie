from abc import ABC


class Entity(ABC):
    
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.entity_type = "x"
        self.entity_name = "Entity"
        

    def position(self):
        self.position = (self.x, self.y)

    def __repr__(self):
        return f"({self.x}, {self.y}) {self.entity_type}"

    def __str__(self):
        return self.entity_type

    def get_entity_name(self):
        return self.entity_name

    def get_position(self):
        return (self.x, self.y)


class Creature(Entity):
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.entity_type = "C"
        self.entity_name = "Creature"

class Zombie(Creature):
    count = 0
    def __init__(self, x: int, y: int, is_infected=False):
        super().__init__(x, y)
        self.entity_type = "Z"
        self.entity_name = "Zombie"
        self.is_infected = is_infected
        self.id = Zombie.count
        Zombie.count += 1
        print(f'New Zombie {self.id} created')
    @classmethod
    def move(self, nx, ny):
        # Simple movement logic for demonstration
        self.x = nx
        self.y = ny

    def added_zombie_in_same_position(self):
        """Adds a single item to the end of the list."""
        self.count = self.count + 1


class Grid(ABC):
    def __init__(self, grid_size: int):
        self.grid_size = grid_size

        self.grid = [[Entity(w, h) for w in range(grid_size)] for h in range(grid_size)]
        # print(self.grid)
        self.zombie_end = []
    def add_entity(self, x: int, y: int, entity: Entity):
        if isinstance(self.grid[y][x], Zombie):
            print(
                f"Can not re-assign object at ({x},{y}) as {entity(x, y).get_entity_name()} as This is already a {self.grid[y][x].get_entity_name()}"
            )
            return
        self.grid[y][x] = entity(x, y)

    def move_zombie_coordinates(self, move, zx: int, zy: int):
        if not isinstance(self.grid[zy][zx], Zombie):
            return
        x, y = zx, zy

        nx, ny = None, None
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

        if nx < 0:
            nx = self.grid_size - 1
        if nx > self.grid_size - 1:
            nx = 0
        if ny < 0:
            ny = self.grid_size - 1
        if ny > self.grid_size - 1:
            ny = 0
        print(f"Zombie {self.grid[zy][zx].id} will be moving {move} to position ({nx,ny})")
        return nx, ny

    def infection(self, x, y):
        if self.grid[y][x].get_entity_name() == "Creature":
            print("Zombie infects a creature")
            return True
        return False
    
    def display_grid(self):
        for row in self.grid:
                print(" ".join(str(r) for r in row))

    def move_sequence(self, move_sequence_list: list, x, y):
        
        #x, y = zombie.get_position()
        infected = []
        
        for index, move in enumerate(move_sequence_list):
            nx, ny = self.move_zombie_coordinates(move, x, y)
            if self.infection(nx, ny):
                infected.append((nx, ny))
            self.grid[y][x].move(nx, ny)
            self.grid[ny][nx] = self.grid[y][x]
            if (x,y) not in infected and (x,y) not in self.zombie_end:
                #if zombie infects a creature we do not want to re assign entity at that position as it will become another zombie.
                self.grid[y][x] = Entity(x, y)
            x, y = nx, ny
            ##
            self.display_grid()
            ##
            if index == len(move_sequence_list)-1:
                self.zombie_end . append((nx, ny))
        print(f'Creatures infected at position {infected}') if infected else ''
        print(f'Zombie End Location {self.zombie_end}') if self.zombie_end else ''
        for creatures in infected:
            nix, niy = creatures
            self.grid[niy][nix] = Zombie(nix, niy)
            self.move_sequence(move_sequence_list, nix, niy)
    def get_creatures_position(self):
        last_creatures = []
        for y in range (len(self.grid)):
            for x in range (len(self.grid[y])):
                if self.grid[y][x].get_entity_name() == "Creature":
                    last_creatures.append((x,y))
        return last_creatures

    def __repr__(self):
        self.display_grid()
        print_string = f'Zombie Position {self.zombie_end} \n Creature Positions {self.get_creatures_position()}'
        return print_string


# list = [Zombie(1,1),Zombie(1,2),Zombie(1,3)]
# print(list)
grid_size = int(input('Enter grid size:\n'))
grid = Grid(grid_size)
initial_zombie_coordinates = tuple(map(int,input('Enter zombie position :\n').strip().split(','))) # 3,1
print(initial_zombie_coordinates)
grid.add_entity(*initial_zombie_coordinates, Zombie)
#grid.add_entity(2, 2, Creature)
grid.add_entity(0, 1, Creature)
grid.add_entity(1, 2, Creature)
grid.add_entity(1, 1, Creature)
print(grid)
# grid.move_zombie("D", 0, 0)
# print(grid)
# grid.move_zombie("R", 0, 0)
# print(grid)
zombie_move_sequence = ["R","D","R","U"]
grid.move_sequence(zombie_move_sequence, *initial_zombie_coordinates)
print(grid)
