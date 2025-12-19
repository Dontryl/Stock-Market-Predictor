import yfinance as yf
from prophet import Prophet
import pandas as pd
import smtplib
from email.message import EmailMessage
from datetime import datetime
import os
from dotenv import load_dotenv
from pathlib import Path
# Carregar variáveis de ambiente do arquivo .env
caminho_projeto = Path(__file__).parent
caminho_env = caminho_projeto / ".env"
load_dotenv(caminho_env, override=True)
# CONFIGURAÇÕES (Usando variáveis de ambiente para senhas)
EMAIL_ORIGEM1 = os.getenv("EMAIL_ORIGEM") or os.getenv("email_origem")
SENHA_APP1 = os.getenv("SENHA_APP") or os.getenv("senha_app")
EMAIL_DESTINO1 = os.getenv("EMAIL_DESTINO") or os.getenv("email_destino")
TICKER = "PETR4.SA"

def coletar_dados(ticker):
    """
    Coleta dados históricos e trata o novo formato MultiIndex do yfinance.
    """
    print(f"Coletando dados para {ticker}...")
    
    dados = yf.download(ticker, period="2y", auto_adjust=True)
    
    # Verifica se as colunas têm dois níveis (Ex: Price, Ticker)
    # Se tiver, remove o nível do nome do ticker para ficar só 'Close', 'Open', etc.
    if isinstance(dados.columns, pd.MultiIndex):
        dados.columns = dados.columns.droplevel(1)

    # Reseta o índice para ter a data como coluna
    dados = dados.reset_index()
    
    # Preparar dados para o Prophet
    dados_prophet = dados[['Date', 'Close']].rename(columns={'Date': 'ds', 'Close': 'y'})
    
    return dados_prophet

def gerar_previsao(df_treino):
    """
    Treina o modelo Prophet e prevê o futuro.
    Lógica: O Prophet decompõe a série em tendência, sazonalidade anual e semanal.
    """
    print("Treinando modelo de IA...")
    modelo = Prophet()
    modelo.fit(df_treino)
    
    # Criar datas futuras (próximos 30 dias)
    futuro = modelo.make_future_dataframe(periods=30)
    previsao = modelo.predict(futuro)
    return previsao.tail(30)

def enviar_relatorio_email(ticker, previsao_media):
    """
    Envia o e-mail usando o protocolo SMTP nativo do Python.
    Lógica: Conecta direto no servidor do Gmail (porta 465 SSL) sem precisar abrir navegador.
    """
    print("Enviando e-mail...")
    msg = EmailMessage()
    msg['Subject'] = f'Relatório Diário de IA: {ticker}'
    msg['From'] = EMAIL_ORIGEM1
    msg['To'] = EMAIL_DESTINO1
    
    corpo_email = f"""
    Olá,
    
    O sistema de previsão finalizou a análise para {ticker}.
    
    Previsão média para os próximos 30 dias: R$ {previsao_media:.2f}
    
    *Este e-mail foi enviado automaticamente por um script Python em servidor.*
    """
    msg.set_content(corpo_email)

    # Conexão segura com o servidor
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(EMAIL_ORIGEM1, SENHA_APP1)
        smtp.send_message(msg)
    print("E-mail enviado com sucesso!")

if __name__ == "__main__":
    try:
        dados = coletar_dados(TICKER)
        resultado = gerar_previsao(dados)
        
        # Pegando a última previsão (apenas exemplo)
        preco_previsto = resultado['yhat'].iloc[-1]
        
        enviar_relatorio_email(TICKER, preco_previsto)
        
    except Exception as e:
        print(f"Erro na execução: {e}")