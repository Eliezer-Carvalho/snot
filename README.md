<h1> Snot </h1>

![21/10/2026](https://img.shields.io/badge/Data_In%C3%ADcio-21%2F10%2F2026-0078D4?style=plastic&labelColor=F54927&logoColor=white)
![openpyxl | pyinstaller](https://img.shields.io/badge/Libraries-openpyxl_%7C_pyinstaller-0078D4?style=plastic&labelColor=DAF527)


<h2> Overview </h2>

Extração, transformação e estruturação de dados provenientes de documentos não estruturados, com integração em bases de dados para posterior utilização. Típico problema de <b>ETL (Extract, Transform and Load)</b>.


<h2> Primeira Fase </h2>

<h4> Etapa 1 - <i> (phase_1\v1) </i> </h4>
Perguntas Respondidas:  <br>

- Dentro dos 17 documentos que sheets existem ? 
- Dentro dos 17 documentos quais são as sheets referentes aos sistemas de Energia ? 

<h4> Etapa 2 - <i> (phase_1\v2) </i> </h4>
Perguntas Respondidas:<br>

- Dentro dos 17 documentos há uma variação muito grande do conteúdo e da sua posição nos documentos ? Sendo um formulário o conteúdo pode variar mas a posição não é suposto.

<h4> Etapa 3 - <i> (phase_1\v3) </i> </h4>
 Perguntas Respondidas:  <br>

- Quantos tipos de tabelas de tensão e corrente AC e DC há em todos os documentos desde 2023 ?
- Será benéfico e produtivo extrair estes dados ? 

<h2> Segunda Fase </h2>

<h2> Estrutura do Projeto </h2>


```text
|
├── build
├── code 
├── dados 
├── dist 
├── phase_1
|   ├── v1
|   ├── v2
|   ├── v3
|
```