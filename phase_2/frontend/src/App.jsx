import { useState, useEffect} from 'react'

import getLocais from './api/locais'
import getEdificios from './api/edificios'
import getSalas from './api/salas'
import getQuadros from './api/quadros'
import getDispo from './api/dispositivos'
import sendMedicoes from './api/medicoes'

import getBrowser from './utils/browser'
import getGeolocation from './utils/geolocation'

import './App.css'



function Snot () {

    const [locais, setLocais] = useState ([])
    const [local_selected, setLocal_Selected] = useState ("")

    const [edificios, setEdificios] = useState ([])
    const [edificio_selected, setEdificio_Selected] = useState ("")

    const [salas, setSalas] = useState ([])
    const [sala_selected, setSala_Selected] = useState ("")
    
    const [quadros, setQuadros] = useState ([])
    const [quadro_selected, setQuadro_Selected] = useState ("")

    const [dispo, setDispo] = useState ([])
    
    const [medicoes, setMedicoes] = useState ({})

    useEffect (() => {getLocais ({setLocais})}, []) //Permite correr logo

    /*
    O código abaixo é equivalente a isto em Python
    for i in locais:
        if i == local_selected #Atenção que local_selected é um e.target.value
        linha_atual = i
    */
    const linha_atual = locais.find (
        local => local.id === local_selected
    )

    // ################
    // APÓS CLICAR EM LOCAIS - APARECE EDIFICIOS
    async function Edificios (event) {
        
        // EVENT.TARGET.VALUE TRANSPORTA O ESTADO ATUAL DA PÁGINA
        const idLocal = event.target.value 
        
        // AQUI ESTAMOS A DEFINIR QUAL LOCAL É SELECIONADO PELO UTILIZADOR
        setLocal_Selected (idLocal) 
    
        // AQUI REINICIAMOS PORQUE QUANDO MUDAMOS DE LOCAL, OS EDIFICIOS, SALAS E QUADROS VÃO SER TODOS DIFERNTES
        setEdificios ([]) 
        setEdificio_Selected ("") 
        setSalas ([])
        setSala_Selected ("")
        setQuadros ([])
        setQuadro_Selected ("")

        // SE FOR UM VALOR VAZIO NÃO HÁ CHAMADA A API
        if (!idLocal) {
            return 
        }    
        
        try {
            await getEdificios ({setEdificios, idLocal})
        }
        catch (error) {
            console.error (error)
        }
    }

    // ############################
    // APÓS CLICAR EM EDIFICIO - APARECE SALAS
    async function Salas (event) {

        const idEdificio = event.target.value

        setEdificio_Selected (idEdificio)

        // AQUI REINICIAMOS AS CONSTANTES ABAIXO DE SALAS PORQUE SE ALTERAR A SALA SELECIONADA, TAMBÉM ALTERO OS QUADROS DISPONÍVEIS
        setSalas ([])
        setSala_Selected ("")
        setQuadros ([])
        setQuadro_Selected ("")

        if (!idEdificio) {
            return
        }

        try {
            await getSalas ({setSalas, idEdificio})
        }
        catch (error) {
            console.error (error)
        }
    }

    // #########################
    // APÓS CLICAR EM SALAS - APARECE QUADROS
    async function Quadros (event) {
        
        const idSala = event.target.value

        setSala_Selected (idSala)

        if (!idSala) {
            return
        }

        try {
            await getQuadros ({setQuadros, idSala})
        }

        catch (error) {
            console.log (error)
        }
    }

    // ##############################
    // APÓS CLICAR EM QUADROS - APARECE DISPOSITIVOS em tabela
    async function Dispo (event) {
        
        const idQuadro = event.target.value

        setQuadro_Selected (idQuadro)
        
        setDispo ([]) 

        if (!idQuadro) {
            return
        }

        try {
            await getDispo ({setDispo, idQuadro})
        }

        catch (error) {
            console.log (error)
        }
    }

    // #####################################
    // AO ESCREVER OS VALORES DE CORRENTE E TENSÃO É PRECISO GUARDAR OS MESMOS
    async function dispo_values (dispo_id, campo, valor) {
        
        setMedicoes (prev => ({
            ...prev, //Mantém o estado anterior, se não a cada input o dict reiniciava prev = previous
            
            [dispo_id]: { //[dispo_id] vai buscar o valor 
                ...prev [dispo_id],
                [campo]: valor
            }
        })) //console.log (medicoes)
    }
    // ENVIAR OS DADOS PARA O BACKEND AO CLICAR NO BOTÃO GUARDAR
    async function Send_Medicoes () {
        
        const lista = []

        //.map é para arrays - não funciona em objetos (useState é um objeto)
        for (const [id_dispo, dados] of Object.entries (medicoes)) { //Object.values (medicoes) -> retorna apenas os valores, tem de ser -> for (const dados)
            
            //console.log (id_dispo) // 917e284b-5e8f-4abb-af99-004e9bee93ba
            //console.log (dados.voltagem) // 34
            //console.log (dados.corrente) // 56

            // Confirmação básica dos valores
            if (dados.voltagem === "" || dados.voltagem === undefined || dados.corrente === "" || dados.corrente === undefined) {
                alert ('Existem medições em falta!')
                return
            }

            lista.push ({
                voltagem: Number (dados.voltagem),
                corrente: Number (dados.corrente),
                id_dispositivo: id_dispo,
            })
        }

        //console.log (lista)
        try {
            const success = await sendMedicoes ({ dados_medicoes : lista })
            
            if (success) {
                alert (success.message)
            }
        }

        catch (error) {
            console.error (error)
        }
    } 



/*
    const [browser, setBrowser] = useState (null)
    const [geolocation, setGeolocation] = useState (null)
    const {geoError, setGeoError} = useState (null)

    useEffect (() => {getGeolocation ({setGeolocation, setGeoError})}, [])
    useEffect (() => {setBrowser (getBrowser ()), []})
*/

    return (

        <div className = 'Main'>
            {/*
            <pre> {JSON.stringify (browser, null, 4)} </pre>
            <pre> {JSON.stringify (geolocation, null, 4)} </pre>
            */}

            <div className = "Linha-Container">
                {linha_atual && (<h1 className = "Linha" key = {local_selected}> {linha_atual.linha} </h1>)}  {/* IF linha_atual..*/}
            </div>
        
            
            <div className = 'Select-Container'>
                <div className = 'Select-Header'>

                    <label> 1.  Local </label>
                    <span className = 'Select-Count'> {locais.length} disponíveis </span>
                
                </div>


                {/* Sempre que o utilizador altera o local selecionado: */}
                <select className = "Select-Locais" value = {local_selected} onChange = {Edificios}> 
                
                    <option value = "">
                        Selecione um local
                    </option>

                    {
                    locais.map (local => (
                        <option key = {local.id} value = {local.id}> {/* key - valor interno do React | value -> valor associado à opção */}
                            {local.local}
                        </option>
                    ))
                    }
                </select>
            </div>

            {/* 
            <pre> {JSON.stringify (local_selected, null, 4)} </pre>
            <pre> {JSON.stringify (locais, null, 4)} </pre>
            */}

            {local_selected && (

                <div className = 'Select-Container'> 
                    <div className = 'Select-Header'>

                        <label> 2.  Edifício </label>
                        <span className = 'Select-Count'> {edificios.length} disponíveis </span>

                    </div>

                    <select className = 'Select-Edificios' value = {edificio_selected} onChange = {Salas}>

                        <option value = "">
                            Selecione um edificío
                        </option>

                        {
                        edificios.map (edificio => (
                            <option key = {edificio.id} value = {edificio.id}>
                                {edificio.edificio}
                            </option>
                        ))
                        }

                    </select>
                </div>
            )}



            {local_selected && edificio_selected && (

                <div className = 'Select-Container'>
                    <div className = 'Select-Header'>

                        <label> 3.  Sala </label>
                        <span className = 'Select-Count'> {salas.length} disponíveis </span>
                    
                    </div> 

                    <select className = 'Select-Salas' value = {sala_selected} onChange = {Quadros}>
                        <option value = "">
                            Selecione uma sala
                        </option>

                        {
                            salas.map (sala => (
                                <option key = {sala.id} value = {sala.id}>
                                    {sala.sala}
                                </option>
                            ))
                        }

                    </select>
                </div>
            )}



            
                

            {local_selected && edificio_selected && sala_selected && (

                <div className = 'Select-Container'> 
                    <div className = 'Select-Header'>

                        <label> 3. Quadros </label>
                        <span className = 'Select-Count'> {quadros.length} disponíveis </span>

                    </div>

                    <select className = "Select-Quadros" value = {quadro_selected} onChange = {Dispo}>

                        <option value = "">
                            Selecione um quadro
                        </option>

                        {
                        quadros.map (quadro => (
                            <option key = {quadro.id} value = {quadro.id}>
                                {quadro.quadro}
                            </option>
                        ))
                        }
                    </select>
                </div>
            )}




            {local_selected && edificio_selected && sala_selected && quadro_selected && (

                <div className = 'Table-Container'>
                    
                    <div className = 'Table-Header'>
                        <label> 4. Dispositivos </label>
                        <span className = 'Table-Count'> {dispo.length} disponíveis </span>
                    </div>

                    {dispo.length > 0 && (
                        <>
                            <table className = 'Dispositivos-Tabela'>
                                <thead>
                                    <tr>
                                        <th> Dispositivo </th>
                                        <th> Fila </th>
                                        <th> Posição </th>
                                        <th> Estado </th>
                                        <th> Tipo </th>
                                        <th> Marca </th>
                                        <th> Modelo </th>
                                        <th> Corrente Nominal </th>
                                        <th> Cliente </th>
                                        <th> Consumo Contratado </th>
                                        <th> Voltagem </th>
                                        <th> Corrente </th>
                                    </tr>
                                </thead>

                                <tbody>
                                    {dispo.map (dispositivo => (
                                        <tr key = {dispositivo.id}>
                                            
                                            <td> {dispositivo.dispositivo} </td>
                                            <td> {dispositivo.fila_dispositivo} </td>
                                            <td> {dispositivo.pos_dispositivo} </td>
                                            <td> {dispositivo.estado_dispositivo} </td>
                                            <td> {dispositivo.tipo_dispositivo} </td>
                                            <td> {dispositivo.marca_dispositivo} </td>
                                            <td> {dispositivo.modelo} </td>
                                            <td> {dispositivo.corrente_nominal} </td>
                                            <td> {dispositivo.cliente} </td>
                                            <td> {dispositivo.consumo_contratado} </td>

                                            <td>
                                                <input type = "number" onChange = {(e) => dispo_values (dispositivo.id, "voltagem", e.target.value)}/> 
                                            </td>

                                            <td>
                                                <input type = "number" onChange = {(e) => dispo_values (dispositivo.id, "corrente", e.target.value)}/>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>

                            <button type = "button" onClick = {Send_Medicoes}>
                                Guardar Todos
                            </button>
                        </>
                    )}
                
                </div>
            )}
        </div>
    )

}


export default Snot

