class Cachorro:
    def __init__(self, nome, cor, acordado=True):
        self.nome = nome
        self.cor = cor
        self.acordado = acordado

    def __del__(self):
        print('Removendo a instância da classe.')

    def falar(self):
        print('auau')

def criar_cachorro():
    c2 = Cachorro('Dindo', 'Branco e Vermelho', False)
    print(c2.nome)
    c2.falar()
   
    
c = Cachorro('Farofa', 'Sujinho')
c.falar()
criar_cachorro()

