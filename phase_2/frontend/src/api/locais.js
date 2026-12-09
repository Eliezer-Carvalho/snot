
const API = "http://localhost:8000"

async function getLocais ({setLocais}) {

    try {
        
        const request = await fetch (
            `${API}/locais`,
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
        setLocais (dados_api)
        
      }


    catch (error) {
        console.error (error)
    }

}

export default getLocais

