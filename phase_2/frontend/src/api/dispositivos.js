
const API = "http://localhost:8000"

async function getDispo ({setDispo, idQuadro}) {

    try {
        const request = await fetch (
            `${API}/local/edificio/sala/quadro/${idQuadro}/dispositivos`,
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
        setDispo (dados_api)

        //console.log (dados_api)
    }

    catch (error) {
        console.error (error)
    }
}

export default getDispo