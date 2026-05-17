import asyncio

from websocket.manager import ConnectionManager


class SimulationBroadcaster:

    """
    Continuously streams simulation
    updates to frontend clients.
    """

    def __init__(
        self,
        simulation
    ):

        self.simulation = simulation

        self.manager = ConnectionManager()

    async def stream_loop(self):

        while True:

            payload = {

                "graph": self.simulation.graph_system.serialize(),

                "mst": self.simulation.mst_manager.serialize(),

                "agents": self.simulation.swarm.serialize(),

                "events": self.simulation.events.get_recent_events()
            }

            await self.manager.broadcast(
                payload
            )

            await asyncio.sleep(0.03)