import asyncio
import random

from engine.world import World
from engine.graph_system import GraphSystem
from engine.mst import MSTManager
from engine.swarm import Swarm
from engine.resilience import ResilienceEngine
from engine.predator import Predator
from engine.events import EventSystem


class Simulation:

    def __init__(self):

        self.world = World()

        self.events = EventSystem()

        self.graph_system = GraphSystem()

        self.graph_system.create_nodes(
            count=50,
            world=self.world
        )

        self.graph_system.create_edges()

        self.graph = self.graph_system.graph

        self.mst_manager = MSTManager(
            self.graph
        )

        self.mst = self.mst_manager.generate()

        self.swarm = Swarm(
            self.mst,
            20
        )

        self.resilience = ResilienceEngine(
            self.graph
        )

        self.predator = Predator(
            self.graph
        )

    async def run(self):

        while True:

            self.swarm.update()

            if random.random() < 0.1:

                destroyed = self.resilience.destroy_random_edge()

                self.events.emit(
                    "edge_destroyed",
                    {"edge": destroyed}
                )

            self.mst = self.mst_manager.generate()

            await asyncio.sleep(0.05)