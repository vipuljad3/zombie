from src.entities.creatures import Creature


class Zombie(Creature):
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
        # Simple movement logic for demonstration
        self.x = nx
        self.y = ny

    def added_zombie_in_same_position(self):
        """Adds a single item to the end of the list."""
        self.count = self.count + 1
