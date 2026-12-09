
# SmartPark - Sistema de controle de estacionamento

Projeto da Fase 1 - Sistemas de informação

O SmartPark é um sistema simples de controle de estacionamento desenvolvido para registrar entrada, saída de veículos e faturamento do estacionamento.

## Integrantes

- Gabriel Oliveira
- Heverton Ramos
- Pedro Lucas

## Funcionalidades

- Registrar entrada de veículo
- Registrar saída de veículo
- Consultar vagas disponíveis
- Consultar faturamento e taxa de ocupação
- Relatório de movimentações
- Consultar tabela de preços
- Encerrar sistema

## Configurações do estacionamento

- Capacidade máxima: 20 vagas
- Tarifa por hora: R$ 5,00
- Horário de funcionamento: 06h às 22h
- Permanência mínima cobrada: 1h

## Arquivos do projetos

- main.py: menu principal
- movimentacao.py: responsável pelos registros 
- faturamento.py: responsável pelos cálculos
- relatorios.py: consultas e relátorios
- config.py: Constantes

## Requisitos

- Python 3.10 ou superior

## Como executar

- Baixe ou clone o repositório
- Abrir projeto no PyCharm.
- Rodar o arquivo no main.py
- Usar menu com as opções de acordo com o desejado

## Banco de dados (MySQL)

O SmartPark guarda os veículos estacionados (modelo e placa) e o histórico de entradas e saídas no MySQL.

- Requisitos: MySQL Server e `pip install mysql-connector-python`
- Abrir o MySQL Workbench e rodar o arquivo `banco.sql` (cria o banco `db_smartpark` e as tabelas `tb_veiculos` e `movimentacoes`)
- No arquivo `banco.py`, trocar `"sua_senha"` pela senha do usuário root do MySQL
- `banco.py`: conexão com o banco
- `veiculos.py`: funções que inserem, buscam, listam, atualizam e deletam veículos e salvam as movimentações

Novas opções do menu:

- 1 - Entrada: pede modelo e placa e salva o veículo no banco
- 2 - Saída: pede a placa, calcula o valor e remove o veículo do banco
- 7 - Listar veículos estacionados
- 8 - Atualizar dados de um veículo