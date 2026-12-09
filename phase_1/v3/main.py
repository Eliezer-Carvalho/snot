import openpyxl
import json
from pathlib import Path
import argparse
import time


class Headers:

    def __init__ (self, dir_path: str):

        self.path = Path (dir_path)

        self.Checkpoints = [
            "Valores de tensão e corrente por circuito de alimentação AC",
            "Valores de tensão e corrente por circuito de alimentação DC",
            "Equipamentos de Monitorização e Medição utilizados"
        ]

        self.Headers = "Designação do quadro/armário de origem"
        
        self.LOG = {}
        self.LOG2 = {}

    #####


    def found_table (self):

        BEGIN = time.perf_counter ()

        for file in self.path.rglob ("*"):    
            if file.is_file () and file.suffix.lower() in (".xlsx", ".xlsm") and not file.name.startswith ("~$"):
                print (f"A entrar no ficheiro {file}..")
                        
                self.LOG [str(file)] = {} 
                self.LOG2 [str(file)] = {}

                found_sheet = False
                wb = openpyxl.load_workbook (file, read_only = True)
                for ws in wb.worksheets:
                    if ws.sheet_state == "visible" and ws.title.lower().startswith ("equip"):

                        found_sheet = True

                        self.LOG [str(file)][ws.title] = {
                            "QUADRO AC": {
                                "COORD_BEGIN": int,
                                "COORD_FIM": int,
                            },

                            "QUADRO DC": {
                                "COORD_BEGIN": int,
                                "COORD_FIM": int
                            }
                        }

                        self.LOG2 [str(file)][ws.title.rstrip().rstrip()] = {
                            "QUADRO_AC_HEADERS": [],
                            "QUADRO_DC_HEADERS": []
                        }
                                
                        for rows in ws.iter_rows ():
                            for cells in rows:
                                if str(cells.value) == self.Checkpoints [0]:
                                    self.LOG[str(file)][ws.title]["QUADRO AC"]["COORD_BEGIN"] = cells.row
                                    #print (cells.row)
                                if str(cells.value) == self.Checkpoints [1]:
                                    self.LOG[str(file)][ws.title]["QUADRO AC"]["COORD_FIM"] = cells.row - 1
                                    self.LOG[str(file)][ws.title]["QUADRO DC"]["COORD_BEGIN"] = cells.row
                                    #print (cells.row - 1)
                                    #print (cells.row)
                                if str(cells.value) == self.Checkpoints [2]:
                                    self.LOG[str(file)][ws.title]["QUADRO DC"]["COORD_FIM"] = cells.row - 1 

                        
                        for rows in ws.iter_rows (min_row = self.LOG[str(file)][ws.title]["QUADRO AC"]["COORD_BEGIN"], max_row = self.LOG[str(file)][ws.title]["QUADRO AC"]["COORD_FIM"]):
                            for cells in rows:
                                if str(cells.value).lstrip().rstrip().lower() == self.Headers.rstrip().lstrip().lower():
                                    for line in rows:
                                        if line.value is not None:
                                            self.LOG2[str(file)][ws.title.rstrip().rstrip()]["QUADRO_AC_HEADERS"].append (str(line.value).rstrip().lstrip().lower())
                                    break

                        for rows in ws.iter_rows (min_row = self.LOG[str(file)][ws.title]["QUADRO DC"]["COORD_BEGIN"], max_row = self.LOG[str(file)][ws.title]["QUADRO DC"]["COORD_FIM"]):
                            for cells in rows:
                                if str(cells.value).lstrip().rstrip().lower() == self.Headers.rstrip().lstrip().lower():
                                    for line in rows:
                                        if line.value is not None:
                                            self.LOG2[str(file)][ws.title.rstrip().rstrip()]["QUADRO_DC_HEADERS"].append (str(line.value).rstrip().lstrip().lower())
                                    break
                    
                if not found_sheet:
                    self.LOG2[str(file)]["NO_SHEETS"] = []
                    for ws in wb.worksheets:
                        if ws.sheet_state == "visible": 
                            self.LOG2[str(file)]["NO_SHEETS"].append (ws.title)

                wb.close ()

        self.END = time.perf_counter () - BEGIN                            
     #Seconds #7 seconds
        #print (self.LOG)

    #####

    def print_number_types_headers (self):

        HEADERS_AC_TYPES = set ()
        HEADERS_DC_TYPES = set ()

        """
        O código abaixo foi confirmado e dá a informação certa!
        """

        #Stats - Numero de Docs Processed
        docs = []
        for x in self.LOG2:
            docs.append (x)


        #Stats - Numero de Sheets Processed        
        sheets_energia = []
        sheets_erro = []

        for d, sh in self.LOG2.items ():
        #    print (d)
            if sh.get ( "NO_SHEETS" ):
                sheets_erro.append (1)

            sheets_energia.append (1)


        #print (len (docs))
        #print (len (sheets))

        for x in self.LOG2.values():
            
            if x.get( "NO_SHEETS" ):
                continue    
            
            for i in x.values():
                #print (f"{i}\n")
                #print (i)
                HEADERS_AC_TYPES.add (tuple (i["QUADRO_AC_HEADERS"]))
                HEADERS_DC_TYPES.add (tuple (i["QUADRO_DC_HEADERS"]))

        ### Print Final
        print ("---" * 60)
        print (f"Documentos Processados: {len(docs)} documentos")
        print (f"Sheets Processadas: {len(sheets_energia)} sheets")
        print (f"ATENÇÃO! Documentos sem Sheets correspondentes: {len(sheets_erro)} documentos")
        print (f"Tempo Processamento: {self.END} segundos")

        print ("---" * 60)
        print ("QUADROS ENERGIAS AC:")
        print (f"Quantos tipos de headers ? {len (HEADERS_AC_TYPES)}")
        print (f"Tipos: \n {HEADERS_AC_TYPES}\n\n")

        print ("QUADROS ENERGIAS DC:")
        print (f"Quantos tipos de headers ? {len (HEADERS_DC_TYPES)}")
        print (f"Tipos: \n {HEADERS_DC_TYPES}")

    ######

    def save_files (self, output_path: str):

        #with open ("log.json", "w", encoding = "utf-8") as file:
            #json.dump (self.LOG, file, indent = 4, ensure_ascii = False) 

        output_path_1 = Path (output_path) / "headers_log.json"
        with open (output_path_1, "w", encoding = "utf-8") as file:
            json.dump (self.LOG2, file, indent = 4, ensure_ascii = False)

        #output_path_2 = Path (output_path) / "docs_error_log.json"
        #with open (output_path_2, "w", encoding = "utf-8") as file:
            #json.dump (self.docs_sem_sheets, file, indent = 4, ensure_ascii = False)
 



if __name__ == "__main__":

    DEMO = Headers (dir_path = r"C:\Users\Admin\Desktop\Snot\Dados\Dados históricos de manutenções\2024")
    DEMO.found_table ()
    DEMO.print_number_types_headers ()
    DEMO.save_files (output_path = r"C:\Users\Admin\Desktop")



"""
if __name__ == "__main__":

    cli_args = argparse.ArgumentParser (description = None)

    cli_args.add_argument ("--input", type = str)
    cli_args.add_argument ("--output", type = str)

    args = cli_args.parse_args ()

    DEMO = Headers (dir_path = args.input)
    DEMO.found_table ()
    DEMO.print_number_types_headers ()
    DEMO.save_files (output_path = args.output)
"""


"""
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
Documentos Processados: 8781 documentos
Sheets Processadas: 8781 sheets
ATENÇÃO! Documentos sem Sheets correspondentes: 4745 documentos
Tempo Processamento: 3958.2996217 segundos
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
QUADROS ENERGIAS AC:
Quantos tipos de headers ? 11
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', '0', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'tensão (v)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac/estado (ligado/desligado)', 'tipo de equipamento', 'marca', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.')}


QUADROS ENERGIAS DC:
Quantos tipos de headers ? 11
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', '=if(and(g756<>"",h756<>"",i756<>""),if(abs(g756-h756)>i756,"nok","ok"),"")', '=if(c756<>"",c756,"")', '=if(e756<>"",e756,"")', '0.41', 'n/a', 'n/a', 'n/a'), ('designação do quadro/armário de origem', 'designação do circuito dc/estado (ligado/desligado)', 'tipo de equipamento', 'marca', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', '=if(and(g756<>"",h756<>"",i756<>""),if(abs(g756-h756)>i756,"nok","ok"),"")', '=if(c756<>"",c756,"")', '=if(e756<>"",e756,"")', 'corrente (a)', 'n/a', 'n/a', 'n/a'), ('designação do quadro/armário de origem', 'designação do circuito dc/estado (ligado/desligado)', 'tipo de equipamento', 'gerin', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac/estado (ligado/desligado)', 'tipo de equipamento', 'marca', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), (), ('designação do quadro/armário de origem', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.')}
"""


"""
2026

Documentos Processados: 1433 documentos
Sheets Processadas: 1433 sheets
ATENÇÃO! Documentos sem Sheets correspondentes: 834 documentos
Tempo Processamento: 752.5884894000046 segundos
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
QUADROS ENERGIAS AC:
Quantos tipos de headers ? 4
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito ac/estado (ligado/desligado)', 'tipo de equipamento', 'marca', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.')}


QUADROS ENERGIAS DC:
Quantos tipos de headers ? 4
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito ac/estado (ligado/desligado)', 'tipo de equipamento', 'marca', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc/estado (ligado/desligado)', 'tipo de equipamento', 'marca', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc/estado (ligado/desligado)', 'tipo de equipamento', 'gerin', 'calibre\n(a)', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'corrente (a)', 'refª', 'tolerância', 'conf.')}
"""


"""
2025

Documentos Processados: 2807 documentos
Sheets Processadas: 2807 sheets
ATENÇÃO! Documentos sem Sheets correspondentes: 1582 documentos
Tempo Processamento: 1176.1749181999912 segundos
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
QUADROS ENERGIAS AC:
Quantos tipos de headers ? 8
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', '0', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.')}


QUADROS ENERGIAS DC:
Quantos tipos de headers ? 6
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ()}
"""


"""
2024

Documentos Processados: 1988 documentos
Sheets Processadas: 1988 sheets
ATENÇÃO! Documentos sem Sheets correspondentes: 959 documentos
Tempo Processamento: 536.7293457000051 segundos
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
QUADROS ENERGIAS AC:
Quantos tipos de headers ? 7
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', '0', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'tensão (v)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.')}


QUADROS ENERGIAS DC:
Quantos tipos de headers ? 5
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ()}
"""



"""
2023

Documentos Processados: 2553 documentos
Sheets Processadas: 2553 sheets
ATENÇÃO! Documentos sem Sheets correspondentes: 1370 documentos
Tempo Processamento: 871.470956899997 segundos
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
QUADROS ENERGIAS AC:
Quantos tipos de headers ? 7
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'tensão (v)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', '0', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito ac', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito ac', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.')}


QUADROS ENERGIAS DC:
Quantos tipos de headers ? 6
Tipos: 
 {('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', '=if(and(g756<>"",h756<>"",i756<>""),if(abs(g756-h756)>i756,"nok","ok"),"")', '=if(c756<>"",c756,"")', '=if(e756<>"",e756,"")', '0.41', 'n/a', 'n/a', 'n/a'), ('designação do quadro/armário de origem', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'corrente (a)', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.'), ('designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'corrente (a)', 'refª', 'tolerância', 'conf.', 'designação do quadro/armário de origem', 'designação do circuito dc', 'tensão (v)', '=if(and(g756<>"",h756<>"",i756<>""),if(abs(g756-h756)>i756,"nok","ok"),"")', '=if(c756<>"",c756,"")', '=if(e756<>"",e756,"")', 'corrente (a)', 'n/a', 'n/a', 'n/a')}
"""

