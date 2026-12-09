
<h1> Snot V2 </h1>

<p align = "center">  
    <img width = "750" height = "300" src = "imgs\Snot V2.png">  
</p>


| Etapa  | Descrição | Completed |
|-------|-----|:------------:|
| Ficheiro Modelo | Definição de um ficheiro modelo com cores  | ✅ |
| Log Ficheiro Modelo | Gerar um log do ficheiro modelo para o utilizador perceber o que o ficheiro está a marcar como relevante  | ✅ |
| Report  | A partir do ficheiro modelo, comparar o mesmo com as sheets do/s ficheiro/s enviado/s pelo utilizador  | ✅ |
| Output | Log em formato .json do ficheiro modelo e um report em .csv sobre as sheets do/s ficheiro/s enviados pelo utilizador | ✅ |


<h3> Ficheiro Modelo </h3>

O ficheiro modelo assenta-se nas seguintes cores:

<p align = "center">  
    <img width = "400" height = "90" src = "imgs\Paleta.png">  
</p>

<p align = "center">

| <b>Cores</b>  | <b>Secção</b> |
|:-------:|:-----:|
| Verde | Títulos | 
| Amarelo Torrado | Subtítulos |
| Azul Escuro | Headers |
| Amarelo | Conteúdo |
| Verde Gasto | Conteúdo Opcional

</p>


<h3> Log Ficheiro Modelo </h3>

```json
 "Títulos": {
            "PROGRAMAÇÃO DA SEMANA     ": {
                "Cooordenadas": "D8",
                "Cor": "FF00B050"
            },
 "Subtítulos": {
            "Configuração do sistema de alimentação (CIB)": {
                "Cooordenadas": "D13",
                "Cor": "FFFFC000"
            },
```

<h3> Output </h3>


| Ficheiro | Sheet | Tipo | Coordenada Modelo | Valor Modelo | Coordenada Ficheiro | Valor Ficheiro | Descrição
|-------|-----|-----|-----|----|-------|-----|-----|
| C:\Users\Admin\Desktop\Snot\EXEMPLOS\2026 SEM 3 - SETUBAL-MAR.xlsm | EQUIP. ENERGIA #1 | Títulos | D8 | PROGRAMAÇÃO DA SEMANA | D8 | PROGRAMAÇÃO DA SEMANA | Sem erros
| C:\Users\Admin\Desktop\Snot\EXEMPLOS\2026 SEM 3 - SETUBAL-MAR.xlsm | EQUIP. ENERGIA #2 | Títulos | D8 | PROGRAMAÇÃO DA SEMANA | D8 | PROGRAMAÇÃO DA SEMANA | Sem erros
| C:\Users\Admin\Desktop\Snot\EXEMPLOS\2026 SEM 3 - SETUBAL-MAR.xlsm | EQUIP. ENERGIA #1 | Títulos | H8 | 21 | D8 | 3 | Erro |



<h3> 10/11/2026 </h3>

Adicionado código para não realizar análise de sheets ocultas. Supostamente são sheets que não importam.

```python
for path in self.docs:
            WorkBook = openpyxl.load_workbook (path, data_only = True, read_only = False)
            for Worksheet in WorkBook.worksheets:
                if Worksheet.sheet_state == "visible" and Worksheet.title in self.Sheets:

#output -> C:\Users\Admin\Desktop\Snot\v2\v2.2\output\07358f60ac824c588a090ac45eaba685
```

Análise realizada:

```json
 {
        "Path": "C:\\Users\\Admin\\Desktop\\Snot\\v2\\v2.2\\output\\07358f60ac824c588a090ac45eaba685\\2025_S38_LN_Alfarelos Norte_EQUIP. ENERGIA.csv",
        "Original": "C:\\Users\\Admin\\Desktop\\Snot\\dados\\2025_S38_LN_Alfarelos Norte.xlsx",
        "Columns": 4032,
        "Erro": {
            "Total": 3484,
            "Percentagem": 86.40873015873017
        },
        "Sem Erro": {
            "Total": 194,
            "Percentagem": 4.811507936507937
        },
        "Valores Iguais - Valores Opcionais": {
            "Total": 189,
            "Percentagem": 4.6875
        },
        "Valores Diferentes - Valores Opcionais": {
            "Total": 165,
            "Percentagem": 4.092261904761905
        }
    },
    {
        "Path": "C:\\Users\\Admin\\Desktop\\Snot\\v2\\v2.2\\output\\07358f60ac824c588a090ac45eaba685\\2026 SEM 13 - PINHAL NOVO_EQUIP. ENERGIA #1.csv",
        "Original": "C:\\Users\\Admin\\Desktop\\Snot\\dados\\2026 SEM 13 - PINHAL NOVO.xlsm",
        "Columns": 4032,
        "Erro": {
            "Total": 1428,
            "Percentagem": 35.41666666666667
        },
        "Sem Erro": {
            "Total": 2250,
            "Percentagem": 55.80357142857143
        },
        "Valores Iguais - Valores Opcionais": {
            "Total": 345,
            "Percentagem": 8.556547619047619
        },
        "Valores Diferentes - Valores Opcionais": {
            "Total": 9,
            "Percentagem": 0.2232142857142857
        }
    },
```