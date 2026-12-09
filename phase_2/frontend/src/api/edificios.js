
const API = "http://localhost:8000"

async function getEdificios ({setEdificios, idLocal}) {

    try {

        const request = await fetch (
            `${API}/local/${idLocal}/edificios`,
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
        setEdificios (dados_api)
    }

    catch (error) {
        console.error (error)
    }
}

export default getEdificios