# Stock Market Predictor 📈

Sistema automatizado de previsão de ações utilizando Inteligência Artificial (Facebook Prophet) e Engenharia de Dados. O projeto coleta dados em tempo real, processa séries temporais e notifica stakeholders via e-mail sobre tendências futuras.

## 🚀 Funcionalidades
- **Extração de Dados:** Coleta automática via API do Yahoo Finance (`yfinance`).
- **Machine Learning:** Modelo de série temporal aditivo (Prophet) para prever preços de fechamento.
- **Automação Backend:** Disparo de relatórios via protocolo SMTP, pronto para deploy em servidores Linux/Cloud.

## 🛠️ Tecnologias Utilizadas
- **Python 3.9+**
- **Facebook Prophet:** Para modelagem de séries temporais e sazonalidade.
- **Pandas:** Manipulação e limpeza de dados financeiros.
- **SMTP Library:** Automação de e-mails em backend.

## 📊 Como Executar

### Pré-requisitos
1. Clone o repositório:
   ```bash
   git clone [https://github.com/Dontryl/stock-market-predictor.git](https://github.com/Dontryl/stock-market-predictor.git)