export default function Alerts({ events }) {

    return (

        <div className="absolute top-4 right-4 w-80 z-50">

            <div className="bg-black/60 border border-red-500 rounded-xl p-4 backdrop-blur-md">

                <h1 className="text-red-400 font-bold mb-3">
                    SYSTEM EVENTS
                </h1>

                <div className="space-y-2 max-h-[400px] overflow-y-auto">

                    {
                        events?.slice(-10).reverse().map((event, index) => (

                            <div
                                key={index}
                                className="text-xs border-b border-neutral-700 pb-2"
                            >

                                <div className="text-red-300">
                                    {event.type}
                                </div>

                                <div className="text-neutral-400">
                                    {JSON.stringify(event.payload)}
                                </div>

                            </div>
                        ))
                    }

                </div>

            </div>

        </div>
    )
}