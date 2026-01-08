from abc import ABC


class Entity(ABC):
    # A base entity - Could be nothing, a creature, or a zombie. - further inherited by creature class.
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.entity_type = "x" # Will be used as marking in the matrix for display.
        self.entity_name = "Entity" #will be used to identify the type of entity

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
