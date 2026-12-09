import openpyxl
import pandas as pd
import json
from pathlib import Path


class Snot:

    def __init__ (self, path_modelo: str, path_xl: str):

        try:
            self.path_modelo = Path (path_modelo)
            self.path_xl = Path (path_xl)
        except Exception as e:
            print (e)

        if self.path_modelo.suffix.lower () not in {".xlsx", ".xlsm"}:
            raise ValueError (f"Primeiro argumento inválido! Não foi identificado um ficheiro .xlsx ou .xlsm!")
        if self.path_xl.suffix.lower () not in {".xlsx", ".xlsm"}:
            raise ValueError (f"Segundo argumento inválido! Não foi identificado um ficheiro .xlsx ou .xlsm!")

        self.Paleta = {
            "Verde": "FF00B050", #Títulos
            "Amarelo Torrado": "FFFFC000", #Subtítulos
            "Azul Escuro": "FF0070C0", #Headers
            "Amarelo": "FFFFFF00", #Conteúdo
            "Verde Gasto": "FF92D050", #Conteúdo Opcional
        }

        self.Sheets = {
            "EQUIP. ENERGIA",
            "EQUIP. ENERGIA #1",
            "EQUIP. ENERGIA #2"
        }



    def load_openpyxl (self):

        self.excel_modelo_wb = openpyxl.load_workbook (self.path_modelo, data_only = True, read_only = False)
        self.excel_modelo_ws = self.excel_modelo_wb.sheetnames #Isto não é o ideal
        
        self.excel_wb = openpyxl.load_workbook (self.path_xl, data_only = True, read_only = False)
        self.excel_ws = self.excel_wb.sheetnames


    def auditoria (self):

        self.Log = []
        self.Csv = []

        #print (f"Sheets do Excel Modelo: {self.excel_modelo_ws}\n")
        #print (f"Sheets do Excel: {self.excel_ws}")

        titles = {}
        subtitles = {}
        headers = {}
        content = {}
        content_opcional = {}

        

        for i in self.excel_modelo_ws:
            if i == 'EQUIP. ENERGIA #1':
                worksheet = self.excel_modelo_wb [i]

                
                for linhas in worksheet.iter_rows ():
                    for cell in linhas:
                        cor = cell.fill.fgColor.rgb

                        if cor == self.Paleta["Verde"]:
                            #print (cell.value)
                            titles [str (cell.value)] = {
                                "Cooordenadas": cell.coordinate,
                                "Cor": cor
                            }

                            for j in self.excel_ws:
                                if j in self.Sheets:
                                    worksheet_xl = self.excel_wb [j]

                                    for lines in worksheet_xl.iter_rows ():
                                        for cells in lines:

                                            if cells.coordinate == cell.coordinate:

                                                teste = {
                                                    "Ficheiro": str (self.path_xl),
                                                    "Sheet": j,
                                                    "Tipo": "Títulos",
                                                    "Coordenada Modelo": cell.coordinate,
                                                    "Valor Modelo": str (cell.value),
                                                    "Coordenada Ficheiro": cells.coordinate,
                                                    "Valor Ficheiro": str (cells.value),
                                                    "Descrição": (
                                                        "Sem erros" if cells.value == cell.value
                                                        else "Erro" 
                                                    )
                                                }
                                                self.Csv.append (teste)



                        if cor == self.Paleta["Amarelo Torrado"]:
                            #print (cell.value)
                            subtitles [str (cell.value)] = {
                                "Cooordenadas": cell.coordinate,
                                "Cor": cor
                            }

                            for j in self.excel_ws:
                                if j in self.Sheets:
                                    worksheet_xl = self.excel_wb [j]

                                    for lines in worksheet_xl.iter_rows ():
                                        for cells in lines:

                                            if cells.coordinate == cell.coordinate:

                                                teste = {
                                                    "Ficheiro": str (self.path_xl),
                                                    "Sheet": j,
                                                    "Tipo": "Subtítulos",
                                                    "Coordenada Modelo": cell.coordinate,
                                                    "Valor Modelo": str (cell.value),
                                                    "Coordenada Ficheiro": cells.coordinate,
                                                    "Valor Ficheiro": str (cells.value),
                                                    "Descrição": (
                                                        "Sem erros" if cells.value == cell.value
                                                        else "Erro"
                                                    )
                                                }
                                                self.Csv.append (teste)


                        if cor == self.Paleta["Azul Escuro"]:
                            #print (cell.value)
                            headers [str (cell.value)] = {
                                "Cooordenadas": cell.coordinate,
                                "Cor": cor
                            }

                            for j in self.excel_ws:
                                if j in self.Sheets:
                                    worksheet_xl = self.excel_wb [j]

                                    for lines in worksheet_xl.iter_rows ():
                                        for cells in lines:

                                            if cells.coordinate == cell.coordinate:

                                                teste = {
                                                    "Ficheiro": str (self.path_xl),
                                                    "Sheet": j,
                                                    "Tipo": "Headers",
                                                    "Coordenada Modelo": cell.coordinate,
                                                    "Valor Modelo": str (cell.value),
                                                    "Coordenada Ficheiro": cells.coordinate,
                                                    "Valor Ficheiro": str (cells.value),
                                                    "Descrição": (
                                                        "Sem erros" if cells.value == cell.value
                                                        else "Erro"
                                                    )
                                                }
                                                self.Csv.append (teste)




                        if cor == self.Paleta["Amarelo"]:
                            #print (cell.value)
                            content [str (cell.value)] = {
                                "Cooordenadas": cell.coordinate,
                                "Cor": cor
                            }

                            for j in self.excel_ws:
                                if j in self.Sheets:
                                    worksheet_xl = self.excel_wb [j]

                                    for lines in worksheet_xl.iter_rows ():
                                        for cells in lines:

                                            if cells.coordinate == cell.coordinate:

                                                teste = {
                                                    "Ficheiro": str (self.path_xl),
                                                    "Sheet": j,
                                                    "Tipo": "Conteúdo",
                                                    "Coordenada Modelo": cell.coordinate,
                                                    "Valor Modelo": str (cell.value),
                                                    "Coordenada Ficheiro": cells.coordinate,
                                                    "Valor Ficheiro": str (cells.value),
                                                    "Descrição": (
                                                        "Sem erros" if cells.value == cell.value
                                                        else "Erro" 
                                                    )
                                                }
                                                self.Csv.append (teste)


                        if cor == self.Paleta["Verde Gasto"]:
                            #print (cell.value)
                            content_opcional [str (cell.value)] = {
                                "Cooordenadas": cell.coordinate,
                                "Cor": cor
                            }

                            for j in self.excel_ws:
                                if j in self.Sheets:
                                    worksheet_xl = self.excel_wb [j]

                                    for lines in worksheet_xl.iter_rows ():
                                        for cells in lines:

                                            if cells.coordinate == cell.coordinate:

                                                teste = {
                                                    "Ficheiro": str (self.path_xl),
                                                    "Sheet": j,
                                                    "Tipo": "Conteúdo Opcional",
                                                    "Coordenada Modelo": cell.coordinate,
                                                    "Valor Modelo": str (cell.value),
                                                    "Coordenada Ficheiro": cells.coordinate,
                                                    "Valor Ficheiro": str (cells.value),
                                                    "Descrição": (
                                                        "Valores Iguais - Valores Opcionais" if cells.value == cell.value
                                                        else "Valores Diferentes - Valores Opcionais" 
                                                    )
                                                }
                                                self.Csv.append (teste)


                        
                if titles:
                    self.Log.append ({"Títulos": titles})
                if subtitles:
                    self.Log.append ({"Subtítulos": subtitles})
                if headers:
                    self.Log.append ({"Headers": headers})
                if content:
                    self.Log.append ({"Conteúdo": content})
                if content_opcional:
                    self.Log.append ({"Conteúdo Opcional": content_opcional})



    def save_files (self):

        with open ("demo-001.json", "w", encoding = "utf-8") as file:
            json.dump (self.Log, file, indent = 4, ensure_ascii = False)
    
        df = pd.DataFrame (self.Csv, columns = ["Ficheiro", "Sheet", "Tipo", "Coordenada Modelo", "Valor Modelo", "Coordenada Ficheiro", "Valor Ficheiro", "Descrição"])
        df.to_csv ("demo-002.csv", index = False)



if __name__ == "__main__":

    DEMO = Snot (path_modelo = r"C:\Users\Admin\Desktop\Snot\v2\modelo.xlsm", path_xl = r"C:\Users\Admin\Desktop\Snot\EXEMPLOS\2026 SEM 3 - SETUBAL-MAR.xlsm")
    DEMO.load_openpyxl ()
    DEMO.auditoria ()
    DEMO.save_files ()