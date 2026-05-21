from abc import ABC, abstractmethod
from datetime import datetime


class Cliente:
    def __init__(self, endereco):
        self._endereco = endereco
        self._contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self._contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(self, cpf, nome, data_nascimento, endereco):
        super().__init__(endereco)
        self._cpf = cpf
        self._nome = nome
        self._data_nascimento = data_nascimento

    @property
    def nome(self):
        return self._nome


class Conta:
    def __init__(self, numero, cliente):
        self._saldo = 0
        self._numero = numero
        self._agencia = '0001'
        self._cliente = cliente
        self._historico = Historico()

    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)

    @property
    def saldo(self):
        return self._saldo

    @property
    def numero(self):
        return self._numero

    @property
    def agencia(self):
        return self._agencia

    @property
    def cliente(self):
        return self._cliente

    @property
    def historico(self):
        return self._historico

    def sacar(self, valor):
        if valor <= 0:
            print('\n@@@ Operação falhou! O valor informado é inválido. @@@')
            return False

        if valor > self._saldo:
            print('\n@@@ Operação falhou! Você não tem saldo suficiente. @@@')
            return False

        self._saldo -= valor
        print('\n=== Saque realizado com sucesso! ===')
        return True

    def depositar(self, valor):
        if valor <= 0:
            print('\n@@@ Operação falhou! O valor informado é inválido. @@@')
            return False

        self._saldo += valor
        print('\n=== Depósito realizado com sucesso! ===')
        return True


class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=500, limite_saques=3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques

    def sacar(self, valor):
        numero_saques = len(
            [t for t in self._historico.transacoes if t['tipo'] == Saque.__name__]
        )

        excedeu_limite = valor > self.limite
        excedeu_saques = numero_saques >= self.limite_saques

        if excedeu_limite:
            print('\n@@@ Operação falhou! O valor do saque excede o limite. @@@')
            return False

        if excedeu_saques:
            print('\n@@@ Operação falhou! Número máximo de saques excedido. @@@')
            return False

        return super().sacar(valor)

    def __str__(self):
        return f"Agência:\t{self._agencia}\nC/C:\t\t{self._numero}\nTitular:\t{self.cliente.nome}"


class Historico:
    def __init__(self):
        self._transacoes = []

    @property
    def transacoes(self):
        return self._transacoes

    def adicionar_transacao(self, transacao):
        self._transacoes.append(
            {
                'tipo': transacao.__class__.__name__,
                'valor': transacao.valor,
                'data': datetime.now().strftime('%d-%m-%Y %H:%M:%S'),
            }
        )


class Transacao(ABC):

    @property
    @abstractmethod
    def valor(self):
        pass

    @abstractmethod
    def registrar(self, conta):
        pass


class Deposito(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):
        sucesso_transacao = conta.depositar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)


class Saque(Transacao):
    def __init__(self, valor):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta):
        sucesso_transacao = conta.sacar(self.valor)

        if sucesso_transacao:
            conta.historico.adicionar_transacao(self)


if __name__ == '__main__':
    # Teste simples para validar depósito e saque
    cli = PessoaFisica('123.456.789-00', 'João', '01-01-1990', 'Rua A')
    conta = ContaCorrente.nova_conta(cli, '0001-01')
    cli.adicionar_conta(conta)

    print('Saldo inicial:', conta.saldo)

    d = Deposito(200)
    cli.realizar_transacao(conta, d)
    print('Saldo após depósito de 200:', conta.saldo)

    s = Saque(50)
    cli.realizar_transacao(conta, s)
    print('Saldo após saque de 50:', conta.saldo)

    # tentativa de saque com valor inválido
    cli.realizar_transacao(conta, Saque(-10))

    # tentativa de saque acima do saldo
    cli.realizar_transacao(conta, Saque(1000))

    print('\nHistórico:')
    for t in conta.historico.transacoes:
        print(t)