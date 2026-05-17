from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import WebSocket
from fastapi import WebSocketDisconnect

from config import *

from engine.simulation import Simulation

from websocket.broadcaster import (
    SimulationBroadcaster
)

from utils.logger import logger

import asyncio


app = FastAPI(
    title=APP_NAME,
    version=API_VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

simulation = Simulation()

broadcaster = SimulationBroadcaster(
    simulation
)


@app.on_event("startup")
async def startup():

    logger.info(
        "Starting simulation..."
    )

    asyncio.create_task(
        simulation.run()
    )

    asyncio.create_task(
        broadcaster.stream_loop()
    )


@app.get("/")
async def root():

    return {
        "project": APP_NAME,
        "status": "running"
    }


@app.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket
):

    await broadcaster.manager.connect(
        websocket
    )

    logger.info(
        "Client connected."
    )

    try:

        while True:

            await websocket.receive_text()

    except WebSocketDisconnect:

        broadcaster.manager.disconnect(
            websocket
        )

        logger.warning(
            "Client disconnected."
        )