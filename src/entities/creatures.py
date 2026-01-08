from src.entities.base_entity import Entity


class Creature(Entity):
    def __init__(self, x: int, y: int):
        super().__init__(x, y)
        self.entity_type = "C"
        self.entity_name = "Creature"
