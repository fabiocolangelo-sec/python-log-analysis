from collections import Counter, defaultdict
from pathlib import Path

ARQUIVO_LOGS = Path(__file__).with_name("logs.txt")
LIMITE_FALHAS = 3
LIMITE_CONTAS_POR_IP = 3
MAX_FALHAS_POR_CONTA_SPRAYING = 2


def analisar_logs(caminho):
    tentativas_por_ip = Counter()
    sucessos_por_ip = Counter()
    falhas_por_conta = Counter()
    contas_por_ip = defaultdict(set)
    falhas_por_ip_conta = defaultdict(Counter)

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

            if not status or not ip or not conta:
                print(f"Linha {numero_linha} ignorada: campo vazio.")
                continue

            if status == "FALHA":
                tentativas_por_ip[ip] += 1
                falhas_por_conta[conta] += 1
                # Guarda as contas diferentes e as falhas de cada IP por conta
                contas_por_ip[ip].add(conta)
                falhas_por_ip_conta[ip][conta] += 1
            elif status == "SUCESSO":
                sucessos_por_ip[ip] += 1
            else:
                print(f"Linha {numero_linha} ignorada: status desconhecido.")

    return (
        tentativas_por_ip,
        sucessos_por_ip,
        falhas_por_conta,
        contas_por_ip,
        falhas_por_ip_conta,
    )


def exibir_relatorio(
    tentativas_por_ip,
    sucessos_por_ip,
    falhas_por_conta,
    contas_por_ip,
    falhas_por_ip_conta,
):
    print("\nRELATÓRIO DE SEGURANÇA")
    print("----------------------")

    ips = sorted(set(tentativas_por_ip) | set(sucessos_por_ip))

    for ip in ips:
        print(
            f"{ip} - Falhas: {tentativas_por_ip[ip]} "
            f"- Sucessos: {sucessos_por_ip[ip]}"
        )

    print("\nALERTAS POR ENDEREÇO IP")
    alertas_ip = [
        (ip, total)
        for ip, total in tentativas_por_ip.items()
        if total >= LIMITE_FALHAS
    ]

    if alertas_ip:
        for ip, total in sorted(alertas_ip):
            print(f"ATENÇÃO: {ip} registrou {total} falhas.")
    else:
        print("Nenhum IP atingiu o limite definido.")

    print("\nALERTAS POR CONTA")
    alertas_conta = [
        (conta, total)
        for conta, total in falhas_por_conta.items()
        if total >= LIMITE_FALHAS
    ]

    if alertas_conta:
        for conta, total in sorted(alertas_conta):
            print(f"ATENÇÃO: a conta '{conta}' teve {total} falhas.")
    else:
        print("Nenhuma conta atingiu o limite definido.")

    print("\nALERTAS DE IPs QUE TENTARAM ACESSAR VÁRIAS CONTAS")
    alertas_varias_contas = [
        (ip, contas)
        for ip, contas in contas_por_ip.items()
        if len(contas) >= LIMITE_CONTAS_POR_IP
    ]

    if alertas_varias_contas:
        for ip, contas in sorted(alertas_varias_contas):
            lista_contas = ", ".join(sorted(contas))
            print(
                f"ATENÇÃO: {ip} teve falhas em {len(contas)} contas diferentes: "
                f"{lista_contas}."
            )
    else:
        print("Nenhum IP atingiu o limite de contas diferentes.")

    print("\nPOSSÍVEIS SINAIS DE PASSWORD SPRAYING")
    alertas_spraying = []
    for ip, falhas_contas in falhas_por_ip_conta.items():
        contas_com_falha = len(falhas_contas)
        poucas_falhas_por_conta = all(
            total <= MAX_FALHAS_POR_CONTA_SPRAYING
            for total in falhas_contas.values()
        )
        if contas_com_falha >= LIMITE_CONTAS_POR_IP and poucas_falhas_por_conta:
            alertas_spraying.append((ip, falhas_contas))

    if alertas_spraying:
        for ip, falhas_contas in sorted(alertas_spraying):
            print(
                f"ATENÇÃO: {ip} teve falhas em {len(falhas_contas)} contas, "
                "com poucas tentativas por conta."
            )
            for conta, total in sorted(falhas_contas.items()):
                print(f"  - {conta}: {total} falha(s)")
    else:
        print("Nenhum possível sinal de password spraying identificado.")

    print("\nANÁLISE CONCLUÍDA")


def main():
    if not ARQUIVO_LOGS.exists():
        print(f"Arquivo não encontrado: {ARQUIVO_LOGS.name}")
        return

    (
        tentativas_por_ip,
        sucessos_por_ip,
        falhas_por_conta,
        contas_por_ip,
        falhas_por_ip_conta,
    ) = analisar_logs(ARQUIVO_LOGS)

    exibir_relatorio(
        tentativas_por_ip,
        sucessos_por_ip,
        falhas_por_conta,
        contas_por_ip,
        falhas_por_ip_conta,
    )


if __name__ == "__main__":
    main()
