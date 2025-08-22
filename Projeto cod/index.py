import os
import pandas as pd
import matplotlib.pyplot as plt
import smtplib 
import schedule
import time
from email.message import EmailMessage
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def executar_relatorio():
    print("Iniciando relatório...")

    # Carregar dados do Excel (usando a segunda linha como cabeçalho)
    try:
        arquivos = pd.read_excel("dados_vendas.xlsx", header=1)
        print("Dados carregados:")
        print(arquivos.head())
    except Exception as e:
        print("Erro ao carregar o arquivo Excel:", e)
        return

    # Processamento: total por produto e produtos com baixa saída
    try:
        total_produto = arquivos.groupby('Produto')['Quantidade'].sum().reset_index()
        print("Total por produto calculado:")
        print(total_produto)

        pouco_vendido = total_produto[total_produto["Quantidade"] < 10]
        print("Produtos com baixa saída:")
        print(pouco_vendido)
    except Exception as e:
        print("Erro ao processar os dados:", e)
        return

    # Gerar gráfico Pizza 
    try:
        plt.figure(figsize=(8, 8))
        plt.pie(total_produto['Quantidade'], labels=total_produto['Produto'], autopct='%1.1f%%')
        plt.title("Participação de Produtos em Vendas")
        plt.savefig('grafico_pizza.png', dpi=300)
        plt.close()
        print("Gráfico gerado.")
    except Exception as e:
        print("Erro ao gerar o gráfico:", e)
        return 
    
    # Gerer Grafico Torre
    try:
        plt.figure(figsize= (8, 8))
        plt.bar('Produto', 'Qantidade')
        plt.title('Outra visão de Grafico')
        plt.savefig('Grafico_barra.png', dpi=300)
        plt.close()
    except Exception as e:
        print('Erro ao Gerar grafico', e)
        return

    # Gerar relatório PDF
    try:
        c = canvas.Canvas('relatorio_vendas.pdf', pagesize=A4)
        c.setFont('Helvetica', 16)
        c.drawString(100, 800, "Relatório por Vendas por Produto")
        c.drawImage('grafico_pizza.png', 100, 400, width=400, height=400)
        c.save()
        print("PDF criado.")
    except Exception as e:
        print("Erro ao criar o PDF:", e)
        return

    # Enviar por Email 
    remetente = "kaiquesantanadealmeida580@gmail.com"
    destinatario = "tamiressilvabezerra05@gmail.com"
    senha = os.environ.get("EMAIL_SENHA")  # senha segura via variável de ambiente

    print("Senha:", senha)  # mostra se a variável foi lida corretamente

    if not senha:
        print("Erro: variável de ambiente EMAIL_SENHA não definida.")
        return

    try:
        msg = EmailMessage()
        msg["Subject"] = "Relatório de Vendas"
        msg["From"] = remetente
        msg["To"] = destinatario
        msg.set_content("Segue abaixo Relatório de Vendas")

        with open("relatorio_vendas.pdf", "rb") as f:
            pdf_data = f.read()
            msg.add_attachment(pdf_data, maintype="application", subtype="pdf", filename="relatorio_vendas.pdf")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(remetente, senha)
            smtp.send_message(msg)

        print("Relatório enviado com sucesso!")
    except Exception as e:
        print("Erro ao enviar o e-mail:", e)

# Executar imediatamente para teste
executar_relatorio()

# Agendar execução diária
schedule.every().day.at("19:16").do(executar_relatorio)

print("Agendamento iniciado. Aguardando execução...")
while True:
    schedule.run_pending()
    time.sleep(60)