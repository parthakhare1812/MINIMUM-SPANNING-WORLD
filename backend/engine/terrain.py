import random


class Terrain:

    """
    Hostile environmental system
    affecting network stability.
    """

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.zones = []

    def generate_zones(self, count=20):

        for _ in range(count):

            self.zones.append({

                "x": random.randint(0, self.width),

                "y": random.randint(0, self.height),

                "radius": random.randint(30, 120),

                "danger": random.uniform(0.1, 1.0)
            })

    def serialize(self):

        return self.zones