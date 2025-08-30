import pandas as pd
import requests
import time

# === CONFIGURAÇÕES ===
TOKEN = "8334430751:AAFrjOxBbwWl4RY7C1Rr4QxSP09WndHDXHo"
CHAT_ID = "-1001851725157"
CSV_FILE = "links.csv"

# === FUNÇÃO PARA ENVIAR MENSAGEM COM FOTO ---
def send_photo_safe(chat_id, image_url, caption=""):
    url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
    payload = {
        "chat_id": chat_id,
        "photo": image_url,
        "caption": caption,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, data=payload)
        if response.status_code != 200:
            # Se falhar, envia só o link como mensagem
            print(f"❌ Erro enviando foto: {response.text}. Enviando mensagem sem foto...")
            send_message_only(chat_id, caption)
    except Exception as e:
        print(f"❌ Exceção ao enviar foto: {e}. Enviando mensagem sem foto...")
        send_message_only(chat_id, caption)

def send_message_only(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"❌ Erro enviando mensagem: {e}")

# === LÊ O CSV ===
df = pd.read_csv(CSV_FILE)

# === LOOP INFINITO: envia 1 produto a cada 5 minutos ---
while True:
    for index, row in df.iterrows():
        try:
            nome = row.get("Item Name", "Sem nome")
            preco = row.get("Price", "0")
            loja = row.get("Shop Name", "Desconhecida")
            vendas = row.get("Sales", "0")
            link = row.get("Offer Link", "#")

            mensagem = f"""🛒 <b>{nome}</b>
🏬 Loja: {loja}
💰 Preço: R$ {preco}
📦 Vendas: {vendas}
👉 <a href='{link}'>Ver produto</a>"""

            # Tenta enviar foto; se der erro, envia só a mensagem
            send_photo_safe(CHAT_ID, link, mensagem)
            print(f"✅ Enviado: {nome}")

        except Exception as e:
            print(f"❌ Erro geral no produto {row.get('Item Name', 'Sem nome')}: {e}")

        # Espera 5 minutos antes de enviar o próximo produto
        time.sleep(900)