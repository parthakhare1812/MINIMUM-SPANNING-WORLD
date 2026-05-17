from ai.groq_brain import GroqBrain


class Strategist:

    """
    Central strategic coordinator
    between AI decisions and simulation.
    """

    def __init__(self):

        self.brain = GroqBrain()

        self.last_decision = None

    def evaluate(
        self,
        graph,
        mst_manager,
        swarm,
        destroyed_edges,
        damaged_nodes,
        predator_activity
    ):

        node_count = graph.number_of_nodes()

        edge_count = graph.number_of_edges()

        mst_weight = mst_manager.get_total_weight()

        swarm_health = self.calculate_swarm_health(
            swarm
        )

        decision = self.brain.analyze(
            node_count=node_count,
            edge_count=edge_count,
            mst_weight=mst_weight,
            destroyed_edges=destroyed_edges,
            damaged_nodes=damaged_nodes,
            swarm_health=swarm_health,
            predator_activity=predator_activity
        )

        self.last_decision = decision

        return decision

    def calculate_swarm_health(self, swarm):

        if not swarm.agents:
            return 0

        total = sum(
            agent.health
            for agent in swarm.agents
        )

        return total / len(swarm.agents)

    def get_last_decision(self):

        return self.last_decision