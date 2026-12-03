Análise de Logs com Python — Blue Team

Sobre o projeto

Este projeto foi desenvolvido como exercício prático de aprendizado em Cibersegurança, com foco em atividades relacionadas ao Blue Team e à rotina de um analista SOC N1.

O objetivo é analisar registros fictícios de autenticação utilizando Python, identificando tentativas de login malsucedidas e acessos que merecem atenção.

Objetivos

Contabilizar tentativas de login malsucedidas.

Identificar acessos bem-sucedidos.

Agrupar eventos por endereço IP.

Sinalizar comportamentos que merecem investigação.

Tecnologias utilizadas

Python 3

Biblioteca collections

GitHub

⚙️ Como funciona

O programa analisa registros fictícios de acesso e contabiliza as falhas e os sucessos de autenticação de cada endereço IP.

Quando um IP apresenta três ou mais tentativas malsucedidas, ele é sinalizado para investigação.

Como executar

Tenha o Python 3 instalado.

Baixe o arquivo analise_logs.py.

Abra o terminal na pasta do arquivo.

Execute:

python3 analise_logs.py

Resultado esperado

O programa identifica o endereço IP 192.168.1.10 com três tentativas malsucedidas e um acesso bem-sucedido.

Esse comportamento merece investigação, mas não comprova, por si só, uma invasão.

Aprendizados

Com este exercício, pratiquei:

Lógica de programação com Python.

Contagem e organização de eventos.

Análise básica de logs.

Identificação de comportamentos suspeitos.

Fundamentos de monitoramento de segurança.

Observação

Os registros utilizados são fictícios e foram criados exclusivamente para fins educacionais.

Este projeto faz parte dos meus estudos e da minha transição de carreira para Cibersegurança.

Autor: Fabio Colangelo

Área de estudo: Cybersecurity | Blue Team | SOC N1
