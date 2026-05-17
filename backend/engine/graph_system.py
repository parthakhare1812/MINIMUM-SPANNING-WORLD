import networkx as nx
import random
import math


class GraphSystem:

    def __init__(self):

        self.graph = nx.Graph()

    def create_nodes(self, count, world):

        for node_id in range(count):

            x, y = world.random_position()

            self.graph.add_node(
                node_id,
                x=x,
                y=y,
                health=100,
                active=True
            )

    def create_edges(self, connection_radius=250):

        nodes = list(self.graph.nodes(data=True))

        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):

                node_a = nodes[i]
                node_b = nodes[j]

                distance = self.calculate_distance(
                    node_a[1],
                    node_b[1]
                )

                if distance <= connection_radius:

                    self.graph.add_edge(
                        node_a[0],
                        node_b[0],
                        weight=distance,
                        integrity=100
                    )

    def calculate_distance(self, a, b):

        return math.sqrt(
            (a["x"] - b["x"]) ** 2 +
            (a["y"] - b["y"]) ** 2
        )

    def remove_edge(self, edge):

        if self.graph.has_edge(*edge):
            self.graph.remove_edge(*edge)

    def serialize(self):

        return {
            "nodes": [
                {
                    "id": n,
                    **data
                }
                for n, data in self.graph.nodes(data=True)
            ],

            "edges": [
                {
                    "source": u,
                    "target": v,
                    **data
                }
                for u, v, data in self.graph.edges(data=True)
            ]
        }