# Análise de Logs com Python | Blue Team

Projeto prático de aprendizado em **Cibersegurança**, com foco em conceitos de **Blue Team** e atividades iniciais de um **Analista SOC N1**.

O script utiliza registros fictícios de autenticação para contar falhas e sucessos por endereço IP e destacar padrões que merecem investigação.

> **Objetivo educacional:** praticar análise básica de eventos de autenticação. Um alerta indica algo que merece verificação; não comprova, sozinho, uma invasão.

## O que o projeto faz

- Conta tentativas de login malsucedidas por endereço IP.
- Conta autenticações bem-sucedidas por endereço IP.
- Apresenta um pequeno relatório com falhas e sucessos.
- Sinaliza para investigação os IPs com **três ou mais falhas**.

## Tecnologias utilizadas

- Python 3
- `collections.Counter`
- GitHub

## Estrutura

```text
python-log-analysis/
└── analise_logs.py
```

## Como executar

1. Instale o Python 3.
2. Faça o download ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
python3 analise_logs.py
```

## Exemplo do comportamento

Os dados de demonstração são fictícios. No conjunto atual, o endereço `192.168.1.10` aparece com **três falhas** e **um acesso bem-sucedido**. Por atingir o limite definido no script, ele é listado para investigação.

O resultado não determina se houve comprometimento. Em um ambiente real, seria necessário correlacionar outros eventos e contexto antes de concluir.

## O que pratiquei

- Leitura e separação de registros de eventos.
- Uso de contadores com Python.
- Agrupamento de eventos por endereço IP.
- Definição de um critério simples para destacar eventos.
- Comunicação de um alerta sem tratá-lo como prova de incidente.

## Limitações atuais

- Os registros são estáticos e fictícios, definidos diretamente no código.
- O limite de três falhas está fixo no script.
- O programa não consulta SIEM, rede ou sistemas reais.
- Não realiza bloqueio de IP nem confirma incidentes.

## Próximas melhorias planejadas

- Ler registros a partir de um arquivo externo.
- Permitir configurar o limite de falhas.
- Gerar relatório em CSV.
- Adicionar testes automatizados e exemplos de saída.

## Autor

**Fabio Colangelo**  
Estudos em Cybersecurity | Blue Team | SOC N1

[GitHub](https://github.com/fabiocolangelo-sec)
