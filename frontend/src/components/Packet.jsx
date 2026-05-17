import { motion } from "framer-motion"

export default function Packet({

    x,
    y

}) {

    return (

        <motion.div

            animate={{
                x,
                y
            }}

            transition={{
                duration: 0.15
            }}

            className="absolute z-20"
        >

            <div
                className="w-2 h-2 rounded-full bg-cyan-400"
                style={{
                    boxShadow:
                    "0 0 12px #00ffff"
                }}
            />

        </motion.div>
    )
}