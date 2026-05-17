export default function Edge({

    sourceX,
    sourceY,
    targetX,
    targetY

}) {

    return (

        <line

            x1={sourceX}
            y1={sourceY}

            x2={targetX}
            y2={targetY}

            stroke="#00ff88"

            strokeWidth="3"

            opacity="0.8"

            style={{
                filter:
                "drop-shadow(0 0 8px #00ff88)"
            }}
        />
    )
}