# 📊 Cotação de Moedas Automatizada

Aplicação em Python para consulta de cotações de moedas em tempo real e envio automático de relatórios via WhatsApp.

## 🚀 Funcionalidades

- 💱 Consulta de cotações atualizadas (USD, EUR, AUD, CLP) em relação ao Real (BRL)
- 📊 Geração de relatório formatado e amigável
- 📱 Envio automático via WhatsApp utilizando a API do CallMeBot
- ⏰ Execução manual ou agendada (diária)
- 🧩 Arquitetura modular com separação de responsabilidades

---

## 🧠 Tecnologias utilizadas

- Python 3
- urllib (requisições HTTP)
- JSON
- argparse (CLI)
- API pública de cotações (AwesomeAPI)
- CallMeBot (integração com WhatsApp)

---

## ⚙️ Como executar

### ▶️ Execução simples

```bash
python3 main.py
```

###  📱 Enviar para WhatsApp
```bash
pytho n3 main.py \
--send-whatsapp \
--whatsapp-phone +5511999999999 \
--whatsapp-apikey SUA_API_KEY
```


## Exemplo de saída:
📊 *COTAÇÕES DO DIA*

📅 10/04/2026
⏰ 10:37:54

💰 *Moedas em relação ao Real (BRL)*

🇺🇸 Dólar Americano: *R$ 5,0196*
🇦🇺 Dólar Australiano: *R$ 3,55307*
🇪🇺 Euro: *R$ 5,88235*
🇨🇱 Peso Chileno: *R$ 0,005661*

━━━━━━━━━━━━━━━━━━
🤖 Atualizado automaticamente