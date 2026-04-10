import json
from urllib.request import urlopen
from urllib.error import URLError

API_URL = "https://economia.awesomeapi.com.br/json/last/USD-BRL,AUD-BRL,EUR-BRL,CLP-BRL"


def get_cotacoes():
    try:
        with urlopen(API_URL, timeout=15) as response:
            payload = response.read().decode("utf-8")
            return json.loads(payload)
    except URLError as e:
        raise Exception(f"Erro ao acessar API: {e}")