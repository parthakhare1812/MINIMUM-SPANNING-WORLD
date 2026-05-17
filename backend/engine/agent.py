import random
import math
from uuid import uuid4


class Agent:
    """
    Autonomous swarm worker responsible for:
    - Network traversal
    - Packet transport
    - Infrastructure monitoring
    - Dynamic rerouting
    """

    def __init__(self, start_node):

        self.id = str(uuid4())

        self.current_node = start_node
        self.target_node = None

        self.energy = 100
        self.health = 100

        self.speed = random.uniform(0.8, 1.5)

        self.carrying_packet = False

        self.state = "idle"

        self.path_history = []

    def assign_target(self, node):
        self.target_node = node
        self.state = "moving"

    def move(self, graph):

        if self.target_node is None:
            return

        neighbors = list(
            graph.neighbors(self.current_node)
        )

        if not neighbors:
            self.state = "trapped"
            return

        next_node = random.choice(neighbors)

        self.path_history.append(self.current_node)

        self.current_node = next_node

        self.energy -= 0.5

        if self.current_node == self.target_node:
            self.state = "arrived"

    def recharge(self):

        self.energy = min(100, self.energy + 5)

    def take_damage(self, amount):

        self.health -= amount

        if self.health <= 0:
            self.state = "destroyed"

    def serialize(self):

        return {
            "id": self.id,
            "node": self.current_node,
            "energy": self.energy,
            "health": self.health,
            "state": self.state
        }