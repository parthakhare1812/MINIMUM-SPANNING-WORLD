import os
import json

from groq import Groq

from ai.prompts import SWARM_ANALYSIS_PROMPT


class GroqBrain:

    """
    High-speed AI strategic system.

    Responsible for:
    - Swarm macro strategy
    - Threat analysis
    - Infrastructure optimization
    - Dynamic rerouting decisions
    """

    def __init__(self):

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "llama3-70b-8192"

    def analyze(
        self,
        node_count,
        edge_count,
        mst_weight,
        destroyed_edges,
        damaged_nodes,
        swarm_health,
        predator_activity
    ):

        payload = f"""

        Current Simulation Status:

        Nodes: {node_count}
        Edges: {edge_count}
        MST Weight: {mst_weight}

        Destroyed Edges:
        {destroyed_edges}

        Damaged Nodes:
        {damaged_nodes}

        Average Swarm Health:
        {swarm_health}

        Predator Activity:
        {predator_activity}
        """

        try:

            completion = self.client.chat.completions.create(

                model=self.model,

                messages=[
                    {
                        "role": "system",
                        "content": SWARM_ANALYSIS_PROMPT
                    },
                    {
                        "role": "user",
                        "content": payload
                    }
                ],

                temperature=0.2,
                max_tokens=400
            )

            response = completion.choices[0].message.content

            return json.loads(response)

        except Exception as e:

            return {
                "priority": "LOW",
                "threat_level": "UNKNOWN",
                "recommendation": str(e),
                "reroute_required": False,
                "target_nodes": []
            }