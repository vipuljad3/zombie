from src.utils.utils import parse_user_input
import ast
from src.entities.creatures import Creature
from src.entities.zombies import Zombie
from src.grid.grid import Grid

# Read user input. 
input_ = parse_user_input("user_input.txt")
grid_size = int(input_["grid_size"])
# convert the text input to tuple for easier agrument parsing.
initial_zombie_coordinates = ast.literal_eval(input_["zombie_initial_position"])
print(initial_zombie_coordinates)
creature_positions = input_["creature_positions"].replace(" ", "")
creature_positions = ast.literal_eval(f'[{creature_positions.replace(")(", "), (")}]')
print(creature_positions)

zombie_move_sequence = list(input_["zombie_move_sequence"])
print(zombie_move_sequence)

# Initialise grid.
grid = Grid(grid_size)
## add first zombie.
grid.add_entity(*initial_zombie_coordinates, Zombie)
# for all creatures initialise creatures on the grid.
for position in creature_positions:
    grid.add_entity(*position, Creature)
print(grid)
## run move sequence. 
grid.move_sequence(zombie_move_sequence, *initial_zombie_coordinates)
print(grid)
