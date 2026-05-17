export default function Terrain() {

    return (

        <div className="absolute inset-0 overflow-hidden">

            <div
                className="absolute w-[700px] h-[700px] rounded-full blur-[180px]"
                style={{
                    background: "#001a11",
                    left: "-10%",
                    top: "-10%"
                }}
            />

            <div
                className="absolute w-[500px] h-[500px] rounded-full blur-[160px]"
                style={{
                    background: "#001133",
                    right: "10%",
                    top: "20%"
                }}
            />

            <div
                className="absolute w-[500px] h-[500px] rounded-full blur-[160px]"
                style={{
                    background: "#220000",
                    left: "40%",
                    bottom: "-20%"
                }}
            />

        </div>
    )
}