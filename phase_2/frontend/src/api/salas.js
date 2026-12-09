
const API = "http://localhost:8000"

async function getSalas ({setSalas, idEdificio}) {

    try {

        const request = await fetch (
            `${API}/local/edificio/${idEdificio}/salas`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            }
        )

        if (!request.ok) {
            throw new Error (request.status)
        }

        const dados_api = await request.json ()
        setSalas (dados_api)
    }

    catch (error) {
        console.error (error)
    }
}

export default getSalas