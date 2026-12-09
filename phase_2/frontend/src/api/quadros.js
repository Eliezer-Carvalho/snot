
const API = "http://localhost:8000"

async function getQuadros ({setQuadros, idSala}) {

    try {

        const request = await fetch (
            `${API}/local/edificio/sala/${idSala}/quadros`,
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
        setQuadros (dados_api)
    }

    catch (error) {
        console.error (error)
    }
}

export default getQuadros