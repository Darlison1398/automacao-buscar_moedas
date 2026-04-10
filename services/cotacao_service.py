from datetime import datetime

MOEDAS = {
    "USDBRL": ("Dólar Americano", "🇺🇸"),
    "AUDBRL": ("Dólar Australiano", "🇦🇺"),
    "EURBRL": ("Euro", "🇪🇺"),
    "CLPBRL": ("Peso Chileno", "🇨🇱"),
}


def gerar_relatorio(dados: dict) -> str:
    agora = datetime.now()
    data = agora.strftime("%d/%m/%Y")
    hora = agora.strftime("%H:%M:%S")

    linhas = [
        "📊 *COTAÇÕES DO DIA*",
        "",
        f"📅 {data}",
        f"⏰ {hora}",
        "",
        "💰 *Moedas em relação ao Real (BRL)*",
        ""
    ]

    for codigo, (nome, emoji) in MOEDAS.items():
        item = dados.get(codigo)
        valor = item.get("bid") if item else "N/A"

        # Trocar ponto por vírgula (padrão BR)
        if valor != "N/A":
            valor = valor.replace(".", ",")

        linhas.append(f"{emoji} {nome}: *R$ {valor}*")

    linhas.append("")
    linhas.append("━━━━━━━━━━━━━━━━━━")
    linhas.append("🤖 Atualizado automaticamente")

    return "\n".join(linhas)