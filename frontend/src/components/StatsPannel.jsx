import { useSimulationStore } from "../store/useSimulationStore"

export default function StatsPanel() {

    const {

        graph,
        mst,
        agents

    } = useSimulationStore()

    return (

        <div className="absolute bottom-4 left-4 z-50">

            <div className="bg-black/60 border border-cyan-500 rounded-2xl p-5 w-80 backdrop-blur-md">

                <h1 className="text-cyan-400 font-bold mb-4">
                    NETWORK ANALYTICS
                </h1>

                <div className="space-y-2 text-sm">

                    <p className="text-neutral-300">
                        Total Nodes:
                        {" "}
                        {graph?.nodes?.length || 0}
                    </p>

                    <p className="text-neutral-300">
                        Total Edges:
                        {" "}
                        {graph?.edges?.length || 0}
                    </p>

                    <p className="text-neutral-300">
                        MST Edges:
                        {" "}
                        {mst?.edges?.length || 0}
                    </p>

                    <p className="text-neutral-300">
                        Active Agents:
                        {" "}
                        {agents?.length || 0}
                    </p>

                </div>

            </div>

        </div>
    )
}