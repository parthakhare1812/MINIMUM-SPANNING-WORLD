import networkx as nx


class MSTManager:

    def __init__(self, graph):

        self.graph = graph

        self.current_mst = None

    def generate(self):

        self.current_mst = nx.minimum_spanning_tree(
            self.graph,
            algorithm="kruskal",
            weight="weight"
        )

        return self.current_mst

    def get_total_weight(self):

        if self.current_mst is None:
            return 0

        return sum(
            data["weight"]
            for _, _, data
            in self.current_mst.edges(data=True)
        )

    def serialize(self):

        if self.current_mst is None:
            return {}

        return {
            "edges": [
                {
                    "source": u,
                    "target": v,
                    **data
                }
                for u, v, data
                in self.current_mst.edges(data=True)
            ]
        }