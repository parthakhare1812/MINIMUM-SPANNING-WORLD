import Node from "./Node"
import Edge from "./Edge"
import Agent from "./Agent"
import Terrain from "./Terrain"

export default function GraphCanvas() {

    const nodes = [

        { id: 1, x: 180, y: 140, health: 100 },
        { id: 2, x: 500, y: 220, health: 100 },
        { id: 3, x: 900, y: 180, health: 100 },
        { id: 4, x: 700, y: 520, health: 100 },
        { id: 5, x: 320, y: 650, health: 100 },
        { id: 6, x: 1200, y: 320, health: 100 },
        { id: 7, x: 1450, y: 180, health: 100 },
    ]

    const edges = [

        { source: nodes[0], target: nodes[1] },
        { source: nodes[1], target: nodes[2] },
        { source: nodes[1], target: nodes[4] },
        { source: nodes[2], target: nodes[3] },
        { source: nodes[2], target: nodes[5] },
        { source: nodes[5], target: nodes[6] }
    ]

    return (

        <div className="relative w-screen h-screen overflow-hidden bg-black">

            <Terrain />

            {/* GRID */}

            <div className="absolute inset-0 opacity-20">

                <div className="grid-background" />

            </div>

            {/* EDGES */}

            <svg className="absolute inset-0 w-full h-full z-10">

                {
                    edges.map((edge, index) => (

                        <Edge

                            key={index}

                            sourceX={edge.source.x}
                            sourceY={edge.source.y}

                            targetX={edge.target.x}
                            targetY={edge.target.y}

                            active={true}
                        />
                    ))
                }

            </svg>

            {/* NODES */}

            {
                nodes.map(node => (

                    <Node
                        key={node.id}
                        node={node}
                    />
                ))
            }

            {/* AGENTS */}

            <Agent
                x={320}
                y={180}
                state="moving"
            />

            <Agent
                x={850}
                y={220}
                state="moving"
            />

            <Agent
                x={1180}
                y={300}
                state="moving"
            />

            {/* HUD */}

            <div className="absolute top-5 left-5 z-50">

                <div className="bg-black/40 border border-green-500 p-5 rounded-2xl backdrop-blur-md">

                    <h1 className="text-green-400 text-3xl font-bold tracking-widest">

                        MINIMUM SPANNING WORLD

                    </h1>

                    <div className="mt-4 space-y-2 text-sm">

                        <p className="text-green-300">
                            NETWORK STATUS:
                            <span className="ml-2 text-green-400">
                                STABLE
                            </span>
                        </p>

                        <p className="text-cyan-300">
                            ACTIVE AGENTS:
                            <span className="ml-2 text-cyan-400">
                                3
                            </span>
                        </p>

                        <p className="text-red-300">
                            PREDATOR THREAT:
                            <span className="ml-2 text-red-400">
                                LOW
                            </span>
                        </p>

                    </div>

                </div>

            </div>

            {/* RIGHT PANEL */}

            <div className="absolute top-5 right-5 z-50">

                <div className="bg-black/40 border border-cyan-500 p-5 rounded-2xl backdrop-blur-md w-80">

                    <h1 className="text-cyan-400 text-xl font-bold mb-4">

                        LIVE ANALYTICS

                    </h1>

                    <div className="space-y-3 text-sm">

                        <div>

                            <p className="text-neutral-400">
                                MST Integrity
                            </p>

                            <div className="w-full h-2 bg-neutral-800 rounded-full mt-1">

                                <div className="w-[92%] h-2 bg-green-400 rounded-full shadow-lg shadow-green-400/50" />

                            </div>

                        </div>

                        <div>

                            <p className="text-neutral-400">
                                Packet Throughput
                            </p>

                            <div className="w-full h-2 bg-neutral-800 rounded-full mt-1">

                                <div className="w-[74%] h-2 bg-cyan-400 rounded-full shadow-lg shadow-cyan-400/50" />

                            </div>

                        </div>

                        <div>

                            <p className="text-neutral-400">
                                Structural Stress
                            </p>

                            <div className="w-full h-2 bg-neutral-800 rounded-full mt-1">

                                <div className="w-[28%] h-2 bg-red-400 rounded-full shadow-lg shadow-red-400/50" />

                            </div>

                        </div>

                    </div>

                </div>

            </div>

        </div>
    )
}