import random

from engine.agent import Agent


class Swarm:

    def __init__(self, graph, size):

        self.graph = graph

        self.agents = []

        nodes = list(graph.nodes())

        for _ in range(size):

            node = random.choice(nodes)

            agent = Agent(node)

            self.agents.append(agent)

    def update(self):

        for agent in self.agents:

            neighbors = list(
                self.graph.neighbors(
                    agent.current_node
                )
            )

            if neighbors:

                target = random.choice(neighbors)

                agent.assign_target(target)

                agent.move(self.graph)

    def serialize(self):

        return [
            agent.serialize()
            for agent in self.agents
        ]