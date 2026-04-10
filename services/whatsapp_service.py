from urllib.parse import urlencode
from urllib.request import urlopen


def enviar_mensagem(mensagem: str, phone: str, apikey: str) -> bool:
    query = urlencode({
        "phone": phone,
        "text": mensagem,
        "apikey": apikey
    })

    url = f"https://api.callmebot.com/whatsapp.php?{query}"

    try:
        with urlopen(url) as response:
            return response.getcode() == 200
    except Exception:
        return False