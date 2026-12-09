import openpyxl
import pandas as pd
import json
from pathlib import Path
from dataclasses import dataclass, field
import uuid



@dataclass
class Sections:
    Titulos: dict [str, str] = field (default_factory = dict) #Para poder fornecer valores sem ter de declarar tudo
    Subtitulos: dict [str, str] = field (default_factory = dict)
    Headers: dict [str, str] = field (default_factory = dict)
    Conteudo: dict [str, str] = field (default_factory = dict)
    Conteudo_Opcional: dict [str, str] = field (default_factory = dict)



class Snot:

    def __init__ (self, path_modelo: str, path_dir: str):

        self.docs = []

        try:
            self.path_modelo = Path (path_modelo)            
            self.path = Path (path_dir)
        except Exception as e:
            print (e)

        if self.path_modelo.suffix.lower () not in {".xlsx", ".xlsm"}:
            raise ValueError (f"Primeiro argumento inválido! Não foi identificado um ficheiro .xlsx ou .xlsm!")


        if self.path.is_dir () is False:
            raise ValueError (f"Segundo argumento não corresponde a uma pasta!")
        
        for i in self.path.iterdir ():
            if i.suffix.lower () not in {".xlsx", ".xlsm"}:
                raise ValueError (f"Dentro da pasta não foram identificados ficheiros .xlsx ou .xlsm!")
            self.docs.append (i)
        
        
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

        self.Log = []
        self.sections = Sections ()
        self.Modelo = []

        """
        Testes de dia 10/11
        
        #for i in self.path.iterdir ():
            #t = openpyxl.load_workbook (i, data_only = True, read_only = False)

            #for x in t.worksheets:
                #print (f"{x.title} : {x.sheet_state}")  
                #OUTPUT -> Tabelas auxiliares Lote 3 : hidden | Resumo das Sheets : visible | REGRAS SEGURANÇA : visible
        """

    def load_model (self):

        WorkBook = openpyxl.load_workbook (self.path_modelo, data_only = True, read_only = False)
        WorkSheet = WorkBook.sheetnames 
        
        for i in WorkSheet:
            if i == 'EQUIP. ENERGIA #1':
                Model = WorkBook[i]

        for linhas in Model:
            for cells in linhas:
                cor = cells.fill.fgColor.rgb

                if cor == self.Paleta ["Verde"]:
                    self.Modelo.append ({
                        "Valor": cells.value,
                        "Coordenada": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    })                   
                    self.sections.Titulos [str (cells.value)] = {
                        "Coordenadas": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    }


                if cor == self.Paleta ["Amarelo Torrado"]:
                    self.Modelo.append ({
                        "Valor": cells.value,
                        "Coordenada": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    })                   
                    self.sections.Subtitulos [str (cells.value)] = {
                        "Coordenadas": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    }


                if cor == self.Paleta ["Azul Escuro"]:
                    self.Modelo.append ({
                        "Valor": cells.value,
                        "Coordenada": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    })                   
                    self.sections.Headers [str (cells.value)] = {
                        "Coordenadas": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    }


                if cor == self.Paleta ["Amarelo"]:
                    self.Modelo.append ({
                        "Valor": cells.value,
                        "Coordenada": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    })                   
                    self.sections.Conteudo [str (cells.value)] = {
                        "Coordenadas": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    }


                if cor == self.Paleta ["Verde Gasto"]:
                    self.Modelo.append ({
                        "Valor": cells.value,
                        "Coordenada": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    })                   
                    self.sections.Conteudo_Opcional [str (cells.value)] = {
                        "Coordenadas": cells.coordinate,
                        "Cor": cor,
                        "Type": cells.data_type
                    }

        self.Log.append ({
            "Títulos": self.sections.Titulos,
            "Subtítulos": self.sections.Subtitulos,
            "Headers": self.sections.Headers,
            "Conteúdo": self.sections.Conteudo,
            "Conteúdo Opcional": self.sections.Conteudo_Opcional
        })


    
    def report (self):

    
        self.new_dir = Path (uuid.uuid4 ().hex)
        self.new_dir.mkdir (exist_ok = True)

        for path in self.docs:
            WorkBook = openpyxl.load_workbook (path, data_only = True, read_only = False)
            for Worksheet in WorkBook.worksheets:
                if Worksheet.sheet_state == "visible" and Worksheet.title in self.Sheets:
                    Target = WorkBook [Worksheet.title]
                    CSV = []

                    for dados in self.Modelo:

                        V = dados ["Valor"]
                        C = dados ["Coordenada"]
                        Cor = dados ["Cor"]

                        cell_target = Target [C]
                        V_target = cell_target.value
                        C_target = cell_target.coordinate
                    
                        if Cor == self.Paleta ["Verde"]:

                            CSV.append ({
                                "Ficheiro": str (path),
                                "Sheet": str (Worksheet.title),
                                "Secção": "Títulos",
                                "Coordenada Modelo": C,
                                "Valor Modelo": str (V),
                                "Coordenada Target": C_target,
                                "Valor Target": str (V_target),
                                "Descrição": (
                                    "Sem erros" if V_target == V
                                    else "Erro"
                                    )
                                })

                        if Cor == self.Paleta ["Amarelo Torrado"]:

                            CSV.append ({
                                "Ficheiro": str (path),
                                "Sheet": str (Worksheet.title),
                                "Secção": "Subtítulos",
                                "Coordenada Modelo": C,
                                "Valor Modelo": str (V),
                                "Coordenada Target": C_target,
                                "Valor Target": str (V_target),
                                "Descrição": (
                                    "Sem erros" if V_target == V
                                    else "Erro"
                                )
                            })


                        if Cor == self.Paleta ["Azul Escuro"]:

                            CSV.append ({
                                "Ficheiro": str (path),
                                "Sheet": str (Worksheet.title),
                                "Secção": "Headers",
                                "Coordenada Modelo": C,
                                "Valor Modelo": str (V),
                                "Coordenada Target": C_target,
                                "Valor Target": str (V_target),
                                "Descrição": (
                                    "Sem erros" if V_target == V
                                    else "Erro"
                                )
                            })


                        if Cor == self.Paleta ["Amarelo"]:

                            CSV.append ({
                                "Ficheiro": str (path),
                                "Sheet": str (Worksheet.title),
                                "Secção": "Conteúdo",
                                "Coordenada Modelo": C,
                                "Valor Modelo": str (V),
                                "Coordenada Target": C_target,
                                "Valor Target": str (V_target),
                                "Descrição": (
                                    "Sem erros" if V_target == V
                                    else "Erro"
                                )
                            })


                        if Cor == self.Paleta ["Verde Gasto"]:

                            CSV.append ({
                                "Ficheiro": str (path),
                                "Sheet": str (Worksheet.title),
                                "Secção": "Conteúdo Opcional",
                                "Coordenada Modelo": C,
                                "Valor Modelo": str (V),
                                "Coordenada Target": C_target,
                                "Valor Target": str (V_target),
                                "Descrição": (
                                    "Valores Iguais - Valores Opcionais" if V_target == V
                                    else "Valores Diferentes - Valores Opcionais"
                                )
                            })


                        
                    df = pd.DataFrame (CSV, columns = ["Ficheiro", "Sheet", "Secção", "Coordenada Modelo", "Valor Modelo", "Coordenada Target", "Valor Target", "Descrição"])

                    file_name = self.new_dir / f"{path.stem}_{Worksheet.title}.csv" #.stem remove o suffixo
                    df.to_csv (file_name, index = False, encoding = "utf-8-sig") #utf-8-sig para o xl reconhecer acentos


               
    def save_files (self):

        file_name = self.new_dir / "Report_Modelo.json"
        with open (file_name, "w", encoding = "utf-8") as file:
            json.dump (self.Log, file, indent = 4, ensure_ascii = False)
    
        


if __name__ == "__main__":

    DEMO = Snot (path_modelo = r"C:\Users\Admin\Desktop\Snot\v2\modelo.xlsm", path_dir = r"C:\Users\Admin\Desktop\Snot\dados")
    DEMO.load_model ()
    DEMO.report ()
    #DEMO.save_files ()