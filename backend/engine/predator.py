import random
import networkx as nx


class Predator:

    """
    Adversarial swarm that attacks
    critical infrastructure nodes.
    """

    def __init__(self, graph):

        self.graph = graph

    def find_critical_nodes(self):

        return list(
            nx.articulation_points(self.graph)
        )

    def attack(self):

        critical_nodes = self.find_critical_nodes()

        if not critical_nodes:
            return None

        target = random.choice(critical_nodes)

        self.graph.remove_node(target)

        return target