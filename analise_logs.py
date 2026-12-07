from collections import Counter
from pathlib import Path

ARQUIVO_LOGS = Path(__file__).with_name("logs.txt")
LIMITE_FALHAS = 3


def analisar_logs(caminho):
    tentativas = Counter()
    sucessos = Counter()

    with caminho.open("r", encoding="utf-8") as arquivo:
        for numero_linha, linha in enumerate(arquivo, start=1):
            linha = linha.strip()

            # Ignora linhas vazias e comentários
            if not linha or linha.startswith("#"):
                continue

            partes = [parte.strip() for parte in linha.split("|")]

            if len(partes) != 3:
                print(f"Linha {numero_linha} ignorada: formato inválido.")
                continue

            status, ip, conta = partes

            if status == "FALHA":
                tentativas[ip] += 1
            elif status == "SUCESSO":
                sucessos[ip] += 1
            else:
                print(f"Linha {numero_linha} ignorada: status desconhecido.")

    return tentativas, sucessos


def exibir_relatorio(tentativas, sucessos):
    print("\nRELATÓRIO DE SEGURANÇA")
    print("----------------------")

    ips = sorted(set(tentativas) | set(sucessos))

    for ip in ips:
        print(
            f"{ip} - Falhas: {tentativas[ip]} "
            f"- Sucessos: {sucessos[ip]}"
        )

    print("\nACESSOS QUE MERECEM ATENÇÃO")
    sinalizados = [
        ip for ip, total in tentativas.items()
        if total >= LIMITE_FALHAS
    ]

    if sinalizados:
        for ip in sorted(sinalizados):
            print(f"Investigar: {ip} ({tentativas[ip]} falhas)")
    else:
        print("Nenhum IP atingiu o limite definido.")

    print("\nANÁLISE CONCLUÍDA")


def main():
    if not ARQUIVO_LOGS.exists():
        print(f"Arquivo não encontrado: {ARQUIVO_LOGS.name}")
        return

    tentativas, sucessos = analisar_logs(ARQUIVO_LOGS)
    exibir_relatorio(tentativas, sucessos)


if __name__ == "__main__":
    main()
