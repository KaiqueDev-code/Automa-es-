import PyPDF2
import os

# Essa variavel recebe o pdf
mesclar = PyPDF2.PdfMerger ()

lista_arquivos = os.listdir("arquivos")
lista_arquivos.sort()

print(lista_arquivos)

for i in lista_arquivos:
    if ".pdf" in lista_arquivos:
        mesclar.append(f"arquivos/{i}")

mesclar.write("PDF Final.pdf")