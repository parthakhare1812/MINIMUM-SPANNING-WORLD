import { useEffect } from "react"

import socket from "../services/socket"

import { useSimulationStore } from "../store/useSimulationStore"


export default function useSocket() {

    const {

        setGraph,
        setMST,
        setAgents,
        setEvents

    } = useSimulationStore()

    useEffect(() => {

        socket.on("connect", () => {

            console.log(
                "Connected to simulation server"
            )
        })

        socket.on("simulation_update", (data) => {

            if(data.graph){

                setGraph(data.graph)
            }

            if(data.mst){

                setMST(data.mst)
            }

            if(data.agents){

                setAgents(data.agents)
            }

            if(data.events){

                setEvents(data.events)
            }
        })

        socket.on("disconnect", () => {

            console.log(
                "Disconnected from server"
            )
        })

        return () => {

            socket.off("simulation_update")

            socket.off("connect")

            socket.off("disconnect")
        }

    }, [])
}