<h1> Snot V1 </h1>

<p align = "center">  
    <img width = "725" height = "280" src = "imgs\Snot V1.png">  
</p>


| Etapa  | Descrição | Completed |
|-------|-----|:------------:|
| Análise Excel's | Para cada Excel perceber quantas e quais sheets existem  | ✅ |
| Análise das Sheets Específicas | Como temos definidas as sheets alvo, fomos procurar quais sheets realmente importam e que tipo de nomes existem  | ✅ |
| Parsing  | Retirar a informação para um ficheiro .txt  | ✅ |
| Definição Estrutural | Definir as secções do Excel com cores, aqui foi onde começou a surgir a ideia dos modelos a cores | ✅ |

<h3> Exemplo de Output da Primeira Etapa </h3>

```json
{
        "name": "path",
        "name_sheets": [
            "REGRAS SEGURAN\u00c7A",
            "SET E ARM\u00c1RIOS EXTERIORES",
            "TRANSMISS\u00c3O",
            "RSE",
            "REDE DE EXPLORA\u00c7\u00c3O_R\u00e1dio Manobr",
            "EQUIP. ENERGIA",
            "Sistemas AVAC",
            "VIDEOVIGILANCIA",
            "Supervis\u00e3o T\u00e9cnica"
        ],
        "tempo_processamento": 1.1786694526672363
    },

```

<h3> Exemplo de Output da Segunda Etapa </h3>

```json
['EQUIP. ENERGIA #1', 'EQUIP. ENERGIA', 'EQUIP. ENERGIA #2']
```

<h3> Exemplo de Output da Terceira Etapa </h3>

```txt
A1 = 06.02.02.
B1 = SISTEMAS DE ALIMENTAÇÃO DE ENERGIA
B8 = LOCAL:
C8 = Alfarelos Norte
K8 = PROGRAMAÇÃO DA SEMANA    
O8 = 38
Q8 = Data
```

<h3> Exemplo de Output da Quarta Etapa </h3>

<p align = "center">  
    <img width = "800" height = "400" src = "imgs\img.png">  
</p>

