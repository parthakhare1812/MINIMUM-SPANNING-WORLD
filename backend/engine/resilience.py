import random


class ResilienceEngine:

    def __init__(self, graph):

        self.graph = graph

    def destroy_random_edge(self):

        edges = list(self.graph.edges())

        if not edges:
            return None

        edge = random.choice(edges)

        self.graph.remove_edge(*edge)

        return edge

    def damage_random_node(self):

        nodes = list(self.graph.nodes(data=True))

        if not nodes:
            return None

        node_id, data = random.choice(nodes)

        data["health"] -= 25

        if data["health"] <= 0:
            self.graph.remove_node(node_id)

        return node_id