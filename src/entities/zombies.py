from src.entities.creatures import Creature


class Zombie(Creature):
    # inherited by creature class. A counter function added for tracking zombie numbers. 
    count = 0

    def __init__(self, x: int, y: int, is_infected=False):
        super().__init__(x, y)
        self.entity_type = "Z"
        self.entity_name = "Zombie"
        self.is_infected = is_infected
        self.id = Zombie.count
        Zombie.count += 1
        print(f"New Zombie {self.id} created")

    @classmethod
    def move(self, nx, ny):
        # updates the position.
        self.x = nx
        self.y = ny

