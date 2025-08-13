import os
from tkinter.filedialog import askdirectory

# Abre um PopUp para selecionar a pasta, "askdirectory"
caminho = askdirectory(title="Selecione uma Pasta")

lista_arquivos = os.listdir(caminho)

locais = {

    "imagens": ["PNG", "JPG", ".jpg", ".png", "JPEG", ".jpeg"],
    "planilhas": [".xlsx", ".csv", ".xlsm"],
    "Pdfs": [".pdf", ".pptx"],
    "Documentos": [".doc", ".docx", ".txt"],
    "Arquivos Zip": [".zip", "ZIP", "Zip"],
    "Videos": [".mp4"]
    
}

for arquivos in lista_arquivos:
    nome, extensao = os.path.splitext(f"{caminho}/{arquivos}")
    for pasta in locais:
        if extensao in locais[pasta]:
            if not os.path.exists(f"{caminho}/{pasta}"):
                os.mkdir(f"{caminho}/{pasta}")
            os.rename(f"{caminho}/{arquivos}", f"{caminho}/{pasta}/{arquivos}")