import argparse
from clients.api_client import get_cotacoes
from services.cotacao_service import gerar_relatorio
from services.whatsapp_service import enviar_mensagem
from utils.formatter import print_relatorio


def executar(enviar_wpp=False, phone=None, apikey=None):
    dados = get_cotacoes()
    relatorio = gerar_relatorio(dados)

    print_relatorio(relatorio)

    if enviar_wpp:
        if not phone or not apikey:
            print("[ERRO] phone ou apikey não informados")
            return

        sucesso = enviar_mensagem(relatorio, phone, apikey)
        print("Enviado!" if sucesso else "Erro ao enviar")


def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--send-whatsapp", action="store_true")
    parser.add_argument("--whatsapp-phone", default=None)
    parser.add_argument("--whatsapp-apikey", default=None)

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    executar(
        enviar_wpp=args.send_whatsapp,
        phone=args.whatsapp_phone,
        apikey=args.whatsapp_apikey
    )