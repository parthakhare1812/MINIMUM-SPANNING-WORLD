import networkx as nx


class RoutingEngine:

    def __init__(self, graph):

        self.graph = graph

    def shortest_path(self, source, destination):

        try:

            path = nx.shortest_path(
                self.graph,
                source=source,
                target=destination,
                weight="weight"
            )

            return path

        except nx.NetworkXNoPath:

            return []

    def reroute(self, packet):

        return self.shortest_path(
            packet.current_node,
            packet.destination
        )