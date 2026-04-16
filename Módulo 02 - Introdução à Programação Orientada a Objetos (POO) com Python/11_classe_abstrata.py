from abc import ABC, abstractmethod

class ControleRemoto(ABC):
    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass

    @property
    @abstractmethod
    def marca(self):
        pass

class ControleTV(ControleRemoto):
    def ligar(self):
        print('Ligando a TV...')
        print('Ligada!')

    def desligar(self):
        print('Desligando a TV...')
        print('Desligada!')

    @property
    def marca(self):
        return 'LG'

class ControleArCondicionado(ControleRemoto):
    def ligar(self):
        print('Ligando Ar Condicionado...')
        print('Ar Condicionado ligado!')

    def desligar(self):
        print('Desligando Ar Condicionado...')
        print('Ar Condicionado desligado!')

    @property
    def marca(self):
        return 'Samsung'

controle = ControleTV()
controle.ligar()
controle.desligar()
print(controle.marca)
print('=' * 150)
controleAr = ControleArCondicionado()
controleAr.ligar()
controleAr.desligar()
print(controleAr.marca)
