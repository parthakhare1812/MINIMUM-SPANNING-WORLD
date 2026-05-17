export default function Node({ node }) {

    return (

        <div

            style={{

                position: "absolute",

                left: `${node.x}px`,
                top: `${node.y}px`,

                width: "16px",
                height: "16px",

                borderRadius: "50%",

                background: "#00ff88",

                boxShadow:
                    `
                    0 0 10px #00ff88,
                    0 0 20px #00ff88,
                    0 0 40px #00ff88
                    `,

                zIndex: 20
            }}
        />
    )
}