""" class Bicicleta: # criando a classe bicicleta e deixando vazia
    pass # fecha aqui """

class Bicicleta:
    def __init__(self, cor, modelo, ano, valor):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        #self.aro = 18

    def buzinar(self):
        print('Plim plim...')

    def parar(self):
        print('Parando bicicleta...')
        print('Bicicleta parada!')

    def correr(self):
        print('Vrummmm...')
        

    """ def __str__(self):
        return f'Bicicleta: cor={self.cor}, modelo={self.modelo}, ano={self.ano}, valor={self.valor}' """
    
    def __str__(self):
        return f'{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}' #Bicicleta: cor=Azul, modelo=Ceci, ano=1995, valor=900 usando o join
    
""" b1 = Bicicleta('vermelha', 'Caloi_10', 1993, 1200)
b1.buzinar()
b1.correr()
b1.parar()
print(b1.cor, b1.modelo, b1.ano, b1.valor) """

b2 = Bicicleta('Azul', 'Ceci', 1995, 900)
print(b2)