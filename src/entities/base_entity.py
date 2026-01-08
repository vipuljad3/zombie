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
