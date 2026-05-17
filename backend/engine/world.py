import random

from engine.terrain import Terrain


class World:

    def __init__(self):

        self.width = 1600
        self.height = 900

        self.terrain = Terrain(
            self.width,
            self.height
        )

        self.terrain.generate_zones()

    def random_position(self):

        return (
            random.randint(50, self.width - 50),
            random.randint(50, self.height - 50)
        )