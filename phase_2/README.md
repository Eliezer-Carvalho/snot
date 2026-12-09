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



<h2> backend </h2>
<h4> Estrutura da Pasta </h4>

```txt
|
├── mail -> Código que permite estabelecer comunicação com o e-mail.
├── main.py -> Implementação das API's.    
|       
```

<h4> API's </h4>

| API  | Descrição | 
|-------|-----|
| /locais | Retornar os <b>Locais</b> existentes na base de dados e as respetivas <b>Linhas</b> |
| /local/{idLocal}/edificios | Consoante o <b>Local</b> enviado pelo frontend, retorna os <b>Edifícios</b> existentes naquele <b>Local</b>|
|  






<h3> Estrutura Base de Dados </h3>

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

Perceber se salas pode ser <b>UNIQUE</b> porque podem haver salas com o mesmo nome em diferentes locais.





/locais

{
"id":"888e5794-d8e6-489d-8270-e4d0208e476f",
    "local":"Agualva-Cacém",
    "linha":"Linha do Sul"}



/local/888e5794-d8e6-489d-8270-e4d0208e476f/edificios

{
"id":"2de4a481-765b-4eab-ae38-98b508c91706",
"edificio":"Edificio A","local_id":"888e5794-d8e6-489d-8270-e4d0208e476f"}


/local/edificio/2de4a481-765b-4eab-ae38-98b508c91706/sala

{
"id":"9055a0d9-0d5f-41d8-9b04-c85008e0dcb9","sala":"Sala de Energia","edificio_id":"2de4a481-765b-4eab-ae38-98b508c91706"}



/local/edificio/sala/9055a0d9-0d5f-41d8-9b04-c85008e0dcb9/quadros


[{"id":"f5436f64-47ea-4d2b-a9d1-26b34799709e","quadro":"Quadro de Energia F","origem_energia":"Empresa 1","tipo_energia":"AC","local_install":"Parede","sala_id":"9055a0d9-0d5f-41d8-9b04-c85008e0dcb9"}]




<h1> Coisas a fazer </h1>

- Descrição de erros nas API's
- Descrição das API's
- Diagrama de blocos do funcionamento
- Database Data Diagrama
- Comentários Frontend

