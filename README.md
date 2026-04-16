# Sistema Bancário em Python

Este é um projeto simples de sistema bancário desenvolvido em Python, como parte do curso "Luizalabs - Back-end com Python 2". O sistema permite gerenciar clientes, contas correntes, depósitos, saques e extratos.

## Funcionalidades

- **Criar Cliente**: Cadastre novos clientes com nome, CPF, data de nascimento e endereço.
- **Criar Conta**: Abra contas correntes para clientes existentes.
- **Depositar**: Realize depósitos em contas existentes.
- **Sacar**: Efetue saques com limite de R$ 500,00 por saque e 3 saques por dia.
- **Extrato**: Visualize o histórico de transações e saldo atual.
- **Listar Contas**: Veja todas as contas cadastradas.

## Estrutura do Projeto

- `modelando-sistema-bancario_v1.py`: Versão inicial do sistema.
- `modelando-sistema-bancario_v2.py`: Versão aprimorada com classes e orientação a objetos.

## Como Executar

1. Certifique-se de ter Python 3.8+ instalado.
2. Clone ou baixe o repositório.
3. Navegue até a pasta do projeto.
4. Execute o arquivo principal:

```bash
python modelando-sistema-bancario_v2.py
```

## Menu de Opções

Ao executar o programa, você verá o seguinte menu:

```
================ MENU ================
[d]     Depositar
[s]     Sacar
[e]     Extrato
[nc]    Nova conta
[lc]    Listar contas
[nu]    Novo usuário
[q]     Sair
=>
```

Escolha a opção desejada digitando a letra correspondente.

## Regras de Negócio

- **CPF único**: Cada cliente deve ter um CPF único.
- **Limite de saque**: R$ 500,00 por saque.
- **Limite de saques diários**: Máximo 3 saques por dia.
- **Agência padrão**: Todas as contas são criadas na agência "0001".
- **Saldo inicial**: Contas são criadas com saldo zero.

## Classes Principais

- `Cliente`: Classe base para clientes.
- `PessoaFisica`: Cliente pessoa física.
- `Conta`: Classe base para contas.
- `ContaCorrente`: Conta corrente com limites de saque.
- `Historico`: Gerencia o histórico de transações.
- `Transacao`: Classe abstrata para transações.
- `Saque`: Transação de saque.
- `Deposito`: Transação de depósito.

## Tecnologias Utilizadas

- Python 3.8+
- Módulos padrão: `textwrap`, `datetime`, `abc`

## Contribuição

Este é um projeto educacional. Sinta-se à vontade para sugerir melhorias ou correções.

## Licença

Este projeto é distribuído sob a licença MIT.
