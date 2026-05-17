import { motion } from "framer-motion"

export default function Agent({ x, y }) {

    return (

        <motion.div

            animate={{
                y: [y, y - 15, y]
            }}

            transition={{
                repeat: Infinity,
                duration: 2
            }}

            style={{

                position: "absolute",

                left: `${x}px`,
                top: `${y}px`,

                width: "22px",
                height: "22px",

                borderRadius: "50%",

                background: "#00ccff",

                boxShadow:
                    `
                    0 0 20px #00ccff,
                    0 0 40px #00ccff,
                    0 0 60px #00ccff
                    `,

                zIndex: 40
            }}
        />
    )
}