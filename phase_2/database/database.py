from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

class PostGre_SqlAlchemy_Conn:

    def __init__ (self):
        
        self.database = (
            "postgresql+psycopg://"
            "postgres:IP2026@localhost:5432/Snot"
        )

        # É a base a partir da qual vamos reconhecer as nossas tabelas.
        self.Base = declarative_base ()

        # É o componente que gere a comunicação entre Python e a base de dados.
        self.Engine = create_engine (self.database)

        # É através da sessão que vamos inserir, consultar, atualizar e eliminar dados.
        self.Local_Session = sessionmaker (bind = self.Engine, autocommit = False, autoflush = False) 


    def Database_Engine (self):

        yield self.Local_Session () #yield para usar Dependes com FastAPI



Database = PostGre_SqlAlchemy_Conn ()