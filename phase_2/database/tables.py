from sqlalchemy import Column, String, ForeignKey, Enum as SQLEnum, Integer, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from .database import Database

"""
Aplicação de 'backref' permite criar relações para cima e para baixo, é interessante e importante.
"""


class Tabela_Linhas (Database.Base):

    __tablename__ = "linhas" 

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    linha = Column ("linha", String (100), nullable = False, unique = True)

    #Definir relações = Foreign Keys
    locais = relationship ("Tabela_Locais", backref = "linha_pai")


class Tabela_Locais (Database.Base):

    __tablename__ = "locais"

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    local = Column ("local", String (100), nullable = False, unique = True)

    #Definir relações = Foreign Keys
    linha_id = Column ("linha_id", UUID (as_uuid = True), ForeignKey ("linhas.id"), nullable = False)
    edificios = relationship ("Tabela_Edificios", backref = "local_pai") 
    

class Tabela_Edificios (Database.Base):

    __tablename__ = "edificios"

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    edificio = Column ("edificio", String (100), nullable = False, unique = True)

    #Definir Foreign Keys
    local_id = Column ("local_id", UUID (as_uuid = True), ForeignKey ("locais.id"), nullable = False)
    salas = relationship ("Tabela_Salas", backref = "edificio_pai")


class Tabela_Salas (Database.Base):

    __tablename__ = "salas"

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    sala = Column ("sala", String (100), nullable = False, unique = True)

    edificio_id = Column ("edificio_id", UUID (as_uuid = True), ForeignKey ("edificios.id"), nullable = False)
    quadros = relationship ("Tabela_Quadros", backref = "sala_pai")


class Tabela_Quadros (Database.Base):

    __tablename__ = "quadros"

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    quadro = Column ("quadro", String (100), nullable = False, unique = True)
    origem_energia = Column ("origem_energia", String (100), nullable = False)
    tipo_energia = Column ("tipo_energia", String (50), nullable = False)
    local_install = Column ("local_install", String (50), nullable = False)


    sala_id = Column ("sala_id", UUID (as_uuid = True), ForeignKey ("salas.id"), nullable = False)
    dispositivos = relationship ("Tabela_Dispositivos", backref = "quadro_pai")


class Tabela_Dispositivos (Database.Base):

    __tablename__ = "dispositivos"

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    dispositivo = Column ("dispositivo", String (100), nullable = False, unique = True)
    fila_dispositivo = Column ("fila_dispositivo", Integer, nullable = False)
    pos_dispositivo = Column ("pos_dispositivo", Integer, nullable = False)
    estado_dispositivo = Column ("estado_dispositivo", SQLEnum ("Ligado", "Desligado", name = "estado_dispositivo_enum", validate_strings = True), nullable = False)
    tipo_dispositivo = Column ("tipo_dispositivo", String (50), nullable = False)
    marca_dispositivo = Column ("marca_dispositivo", String (50), nullable = False)
    modelo = Column ("modelo", String (100), nullable = False)
    corrente_nominal = Column ("corrente_nominal", Integer, nullable = False)
    cliente = Column ("cliente", String (50), nullable = False)
    consumo_contratado = Column ("consumo_contratado", Integer, nullable = False)

    quadro_id = Column ("quadro_id", UUID (as_uuid = True), ForeignKey ("quadros.id"), nullable = False)
    medicoes = relationship ("Tabela_Medicoes", backref = "dispositivos_pai")


class Tabela_Medicoes (Database.Base):

    __tablename__ = "medicoes"

    id = Column ("id", UUID (as_uuid = True), primary_key = True, default = uuid.uuid4)
    voltagem = Column ("voltagem", Integer, nullable = False)
    corrente = Column ("corrente", Integer, nullable = False)
    data = Column ("data", DateTime (timezone = True), nullable = False, server_default = func.now ())
    
    dispositivo_id = Column ("dispositivo_id", UUID (as_uuid = True), ForeignKey ("dispositivos.id"), nullable = False)