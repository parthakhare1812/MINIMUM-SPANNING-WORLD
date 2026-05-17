import { create } from "zustand"


export const useSimulationStore = create((set) => ({

    graph: {
        nodes: [],
        edges: []
    },

    mst: {
        edges: []
    },

    agents: [],

    events: [],

    setGraph: (graph) =>

        set({
            graph
        }),

    setMST: (mst) =>

        set({
            mst
        }),

    setAgents: (agents) =>

        set({
            agents
        }),

    setEvents: (events) =>

        set({
            events
        })
}))