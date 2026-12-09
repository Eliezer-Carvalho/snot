<h2> database </h2>
<h4> Estrutura da Pasta </h4>

```txt
|
├── database.py -> Código que estabelece comunicação com a Database PostgreSQL.
├── tables.py -> Código que define as tabelas e colunas existentes na Database.    
├── src
|   ├── SQL_Create_Database.sql -> Código SQL usado para criar a base de dados.
|   ├── SQL_Insert_Database.sql -> Código SQL usado para inserir dados na base de dados.
|       
```

<h4> Dependências </h4>

```json
[
    sqlalchemy>=2.1.8
]
```

<h4> Estrutura Base de Dados </h3>

```txt

|
├── Linhas
|   ├── Locais
|       ├── Edificios
|           ├── Salas
|               ├── Quadros
|                   ├── Dispositivos
|                       ├── Medições
|
```





<h2> backend </h2>
<h4> Estrutura da Pasta </h4>

```txt
|
├── mail -> Código que permite estabelecer comunicação com o e-mail.
├── main.py -> Implementação das API's.    
|       
```

<h4> API's </h4>

| API  | Descrição | Método
|-------|-----|-----|
| /locais | Retornar os <b>Locais</b> existentes na base de dados e as respetivas <b>Linhas</b> | GET |
| /local/{idLocal}/edificios | Consoante o <b>Local</b> enviado pelo frontend, retorna os <b>Edifícios</b> existentes nesse <b>Local</b>| GET |
| /local/edificio/{idEdificio}/salas | Consoante o <b>Edifício</b> enviado pelo frontend, retorna as <b>Salas</b> existentes nesse <b>Edifício</b> | GET |
| /local/edificio/sala/{idSala}/quadros | Consoante a <b>Sala</b> enviada pelo frontend, retorna os <b>Quadros</b> existentes nessa <b>Sala</b> | GET |
| /local/edificio/sala/quadro/{idQuadro}/dispositivos | Consoante o <b>Quadro</b> enviado pelo frontend, retorna os <b>Dispositivos</b> existentes nesse <b>Quadro</b> | GET |
| /local/edificio/sala/quadro/dispositivo/medicoes | Quando o utilizador insere os dados de medições, envia para a tabela <b>Medições</b>| POST |   

<h4> Dependências </h4>

```json
[
    "fastapi>=0.165.0",
    "fastapi-mail>=1.6.8",
    "psycopg[binary]>=3.3.9",
    "python-dotenv>=1.2.4",
    "python-multipart>=0.0.34",
    "uvicorn>=0.55.0",
]
```


<h2> frontend </h2>
<h4> Estrutura da Pasta </h4>

```txt
|
├── src/
|   ├── api/ -> Código para consumir a API's.
|       ├── locais.js
|       ├── edificios.js
|       ├── salas.js
|       ├── quadros.js
|       ├── dispositivo.js
|       ├── medicoes.js
|
|   ├── utils/
|   ├── App.css
|   ├── App.jsx
|   ├── main.jsx
|       
```

<h4> Dependências </h4>

```json
[
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
]
```





