import { useSimulationStore } from "../store/useSimulationStore"

export default function HUD() {

    const {

        graph,
        agents

    } = useSimulationStore()

    return (

        <div className="absolute top-4 left-4 z-50">

            <div className="bg-black/50 border border-green-500 rounded-2xl p-5 backdrop-blur-md">

                <h1 className="text-green-400 text-xl font-bold mb-4">
                    MINIMUM SPANNING WORLD
                </h1>

                <div className="space-y-2 text-sm">

                    <p className="text-neutral-300">
                        Nodes: {graph?.nodes?.length || 0}
                    </p>

                    <p className="text-neutral-300">
                        Agents: {agents?.length || 0}
                    </p>

                    <p className="text-neutral-300">
                        Status: ONLINE
                    </p>

                </div>

            </div>

        </div>
    )
}