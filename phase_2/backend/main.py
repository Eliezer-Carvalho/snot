from phase_2.database.database import Database
from phase_2.database.tables import Tabela_Locais, Tabela_Edificios, Tabela_Salas, Tabela_Quadros, Tabela_Dispositivos, Tabela_Medicoes

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException, status

from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError

from pydantic import BaseModel, ConfigDict
from uuid import UUID

from phase_2.backend.mail.gmail import send_email



Snot = FastAPI (title = "Snot API")
Snot.add_middleware (
    CORSMiddleware,
    allow_origins = ["http://localhost:5173"], #["http://localhost:5173"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)




"""
Quando o utilizador entra na app, tem de selecionar um local.
Antes de selecionar têm que estar disponíveis todos os locais inseridos na base de dados.
"""
class API_Locais (BaseModel):
    id: UUID
    local: str
    linha: str
    model_config = ConfigDict (from_attributes = True) #Vai buscar logo os valores

#CURL http://127.0.0.1:8000/locais
@Snot.get ("/locais", response_model = list [API_Locais])
def all_locais (Database: Session = Depends (Database.Database_Engine)):

    try:
        locais = Database.query (Tabela_Locais).options (joinedload (Tabela_Locais.linha_pai)).all ()

        if not locais:
            raise HTTPException (
                status_code = status.HTTP_204_NO_CONTENT, 
                detail = "query à database para extrair os locais retornou None"
                )

        return [
            {
                "id": i.id,
                "local": i.local,
                "linha": i.linha_pai.linha
            }
            for i in locais
        ]

    except SQLAlchemyError:
        raise HTTPException (
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail = "api '/locais' error"
            )

#########################
#########################

"""
Quando o utilizador selecionar um local, fazer uma query à base de dados para retornar todos os edificios referente a esse local.
"""
class API_Edificios (BaseModel):
    id: UUID
    edificio: str
    local_id: UUID
    model_config = ConfigDict (from_attributes = True)

#CURL http://127.0.0.1:8000/local/888e5794-d8e6-489d-8270-e4d0208e476f/edificios
@Snot.get ("/local/{idLocal}/edificios", response_model = list [API_Edificios])
def all_edificios (idLocal: UUID, Database: Session = Depends (Database.Database_Engine)):
    #print (idLocal) #88d632a9-ef80-491e-b774-abcf2db41aa5

    try:
        edificios = Database.query (Tabela_Edificios).filter (Tabela_Edificios.local_id == idLocal).all ()
    
        if not edificios:
            raise HTTPException (status_code = status.HTTP_204_NO_CONTENT, detail = "query à database para extrair as salas retornou None")

        return edificios

    except SQLAlchemyError:
        raise HTTPException (status_code = status.HTTP_500_INTERNAL_SERVER_ERROR, detail = f"api '/local/{idLocal}/salas' error")

#########################
#########################

"""
"""
class API_Salas (BaseModel):
    id: UUID
    sala: str
    edificio_id: UUID
    model_config = ConfigDict (from_attributes = True)

#CURL http://127.0.0.1:8000/local/edificio/2de4a481-765b-4eab-ae38-98b508c91706/sala
@Snot.get ("/local/edificio/{idEdificio}/salas", response_model = list [API_Salas])
def all_salas (idEdificio: UUID, Database: Session = Depends (Database.Database_Engine)):

    try:
        salas = Database.query (Tabela_Salas).filter (Tabela_Salas.edificio_id == idEdificio).all ()
        
        if not salas:
            raise HTTPException (status_code = status.HTTP_204_NO_CONTENT, detail = "query à database para extrair as salas retornou None")
        
        return salas

    except SQLAlchemyError:
        raise HTTPException (status_code = status.HTTP_500_INTERNAL_SERVER_ERROR, detail = "api '/quadros' error")

#########################
#########################

"""
"""
class API_Quadros (BaseModel):
    id: UUID
    quadro: str
    origem_energia: str
    tipo_energia: str
    local_install: str
    sala_id: UUID
    model_config = ConfigDict (from_attributes = True)

#CURL http://127.0.0.1:8000/local/edificio/sala/9055a0d9-0d5f-41d8-9b04-c85008e0dcb9/quadros
@Snot.get ("/local/edificio/sala/{idSala}/quadros", response_model = list [API_Quadros])
def all_quadros (idSala: UUID, Database: Session = Depends (Database.Database_Engine)):

    try:
        quadros = Database.query (Tabela_Quadros).filter (Tabela_Quadros.sala_id == idSala).all ()
        
        if not quadros:
            raise HTTPException (status_code = status.HTTP_204_NO_CONTENT, detail = "query à database para extrair as salas retornou None")
        
        return quadros

    except SQLAlchemyError:
        raise HTTPException (status_code = status.HTTP_500_INTERNAL_SERVER_ERROR, detail = "api '/dispo' error")

#######################
#######################

"""
Quando o utilizador selecionar um quadro, quero retornar todos os dispositivos e os campos disponíveis para utilizador preencher. 
"""
class API_Dispositivos (BaseModel):
    id: UUID
    dispositivo: str
    fila_dispositivo: int
    pos_dispositivo: int 
    estado_dispositivo: str
    tipo_dispositivo: str
    marca_dispositivo: str
    modelo: str
    corrente_nominal: int
    cliente: str
    consumo_contratado: int
    quadro_id: UUID


@Snot.get ("/local/edificio/sala/quadro/{idQuadro}/dispositivos", response_model = list [API_Dispositivos])
def all_dispositivos (idQuadro: UUID, Database: Session = Depends (Database.Database_Engine)):

    try:
        dispositivos = Database.query (Tabela_Dispositivos).filter (Tabela_Dispositivos.quadro_id == idQuadro).all ()

        if not dispositivos:
            raise HTTPException (status_code = status.HTTP_204_NO_CONTENT, detail = "query à")

        return dispositivos

    except SQLAlchemyError:
        raise HTTPException (status_code = status.HTTP_500_INTERNAL_SERVER_ERROR, detail = "api error")

#######################
#######################

"""
Quando o utilizador guarda os dados e os mesmos estão de acordo com os parâmetros, entra na base de dados
"""
class API_Medicoes (BaseModel):
    voltagem: int
    corrente: int
    id_dispositivo: UUID

@Snot.post ("/local/edificio/sala/quadro/dispositivo/medicoes")
async def insert_medicoes (dados_medicoes: list [API_Medicoes], Database: Session = Depends (Database.Database_Engine)):
    #print (dados_medicoes)

    try:
        for data in dados_medicoes:

            a_nominal = Database.query (Tabela_Dispositivos.consumo_contratado).filter (Tabela_Dispositivos.id == data.id_dispositivo).scalar ()
            print (a_nominal)
            #Aqui tem de existir uma otimização
            if data.corrente > a_nominal + 20:
                await send_email (recipients = ["eliezer.carvalho@infraestruturasdeportugal.pt"], 
                                  subject = "URGENTE!",
                                  body = "Existe um dispositivo com corrente superior ao previsto."
                                  )
            

            if type (data.voltagem) and type (data.corrente) is int:
        
                New_Medicao = Tabela_Medicoes (
                    voltagem = data.voltagem,
                    corrente = data.corrente,
                    dispositivo_id = data.id_dispositivo
                )
                Database.add (New_Medicao)

            else:
                return {
                    "success": False,
                    "message": "ERRO! Existem valores que não correspondem a números inteiros!"
                }
        Database.commit ()

        return {
            "success": True,
            "message": "Sucesso"
        }

    except SQLAlchemyError as e:
        print (e)
        raise HTTPException (status_code = status.HTTP_500_INTERNAL_SERVER_ERROR, detail = "api error")

