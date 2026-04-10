import time
from datetime import datetime, timedelta


def executar_diariamente(func, horario: str):
    while True:
        agora = datetime.now()
        hora, minuto = map(int, horario.split(":"))

        proxima = agora.replace(hour=hora, minute=minuto, second=0)

        if proxima <= agora:
            proxima += timedelta(days=1)

        delay = (proxima - agora).total_seconds()
        print(f"Aguardando {int(delay)} segundos...")

        time.sleep(delay)
        func()