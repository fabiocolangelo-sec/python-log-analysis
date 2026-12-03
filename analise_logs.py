
from collections import Counter

# Registros fictícios de acesso
logs = [
    "FALHA | 192.168.1.10 | financeiro",
    "FALHA | 192.168.1.10 | financeiro",
    "FALHA | 192.168.1.10 | financeiro",
    "SUCESSO | 192.168.1.20 | vendas",
    "FALHA | 192.168.1.30 | administrador",
    "FALHA | 192.168.1.30 | administrador",
    "SUCESSO | 192.168.1.10 | financeiro",
    "FALHA | 192.168.1.40 | suporte"
]

tentativas = Counter()
sucessos = Counter()

# Análise dos registros
for linha in logs:
    status, ip, conta = linha.split(" | ")

    if status == "FALHA":
        tentativas[ip] += 1

    elif status == "SUCESSO":
        sucessos[ip] += 1

# Relatório
print("RELATORIO DE SEGURANCA")
print("----------------------")

for ip, total in tentativas.items():
    print(
        ip,
        "- Falhas:", total,
        "- Sucessos:", sucessos[ip]
    )

# Identificação de IPs que merecem investigação
print("\nACESSOS QUE MERECEM ATENCAO")

for ip, total in tentativas.items():
    if total >= 3:
        print("Investigar:", ip)

print("\nANALISE CONCLUIDA")

