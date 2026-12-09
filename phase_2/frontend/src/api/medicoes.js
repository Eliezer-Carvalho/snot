
const API = "http://localhost:8000"

async function sendMedicoes ({dados_medicoes}) {
    
    try {
        const request = await fetch (
            `${API}/local/edificio/sala/quadro/dispositivo/medicoes`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify (dados_medicoes)
            }
        )

        if (!request.ok) {
            throw new Error (request.status)
        }

        const dados = await request.json ()
        return dados
    }

    catch (error) {
        console.error (error)
    }
}

export default sendMedicoes