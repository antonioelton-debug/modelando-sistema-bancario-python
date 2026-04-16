""" class Veiculo:
    def __init__(self, cor, placa, numero_rodas):
        self.cor = cor
        self.placa = placa
        self.numero_rodas = numero_rodas

    def ligar_motor(self):
        print("Ligando o motor")

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"


class Motocicleta(Veiculo):
    pass


class Carro(Veiculo):
    pass


class Caminhao(Veiculo):
    def __init__(self, cor, placa, numero_rodas, carregado):
        super().__init__(cor, placa, numero_rodas)
        self.carregado = carregado

    def esta_carregado(self):
        print(f"{'Sim' if self.carregado else 'Não'} estou carregado")


moto = Motocicleta("preta", "abc-1234", 2)
carro = Carro("branco", "xde-0098", 4)
caminhao = Caminhao("roxo", "gfd-8712", 8, True)

print(moto)
print(carro)
print(caminhao) """

class Veiculo:
    def __init__(self, cor, placa, numero_rodas):
        self.cor = cor
        self.placa = placa
        self.numero = numero_rodas

    def ligar_motor(self):
        print('Ligando motor')
        
    def __str__(self):
        return f'{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}'
        


class Motocicleta(Veiculo):
    pass


class Carro(Veiculo):
    pass

class Caminhao(Veiculo):
    def __init__(self, cor, placa, numero_rodas, carregado):
        super().__init__(cor, placa, numero_rodas)
        self.carregado = carregado
        

    def esta_carregado(self):
        print(f'Sim, estou carregado' if self.carregado else 'Não estou carregado')


moto = Motocicleta('preta', 'abc-1234', 2)
print('moto')
moto.ligar_motor()

carro = Carro('Branco', 'FHM-0229', 4)
print('Carro')
carro.ligar_motor()


caminhao = Caminhao('Roxo', 'gfd-8712', 18, False)
print('Caminhão')
caminhao.ligar_motor()
caminhao.esta_carregado()
print(caminhao.cor)

print('=' * 150)

print(moto)
print(carro)
print(caminhao)