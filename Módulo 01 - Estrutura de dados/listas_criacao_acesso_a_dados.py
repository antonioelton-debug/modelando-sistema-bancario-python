frutas = ['laranja', 'maçã', 'uva']
print(frutas)

fruta = []
print(fruta)

letras = list('python') # aqui cada letra da string é tratada como um elemento da lista.
print(letras)

numeros = list(range(10)) # aqui retorma valores de 0 a 9.
print(numeros)

carro = ['Ferrari', 'F8', 420000, 2020, 'São Paulo', True] # retorna dados do carro.
print(carro)

matriz = [
    [1, 'a', 2],
    ['b', 3, 4],
    [6, 5, 'c']
]

print(matriz[0])
print(matriz[0][0])
print(matriz[0][-1])
print(matriz[-1][-1])

print(letras[2:])
print(letras[:2])
print(letras[1:3])
print(letras[0:3:2])
print(letras[::])
print(letras[::-1])

carros = ['gol', 'celta', 'J3']
          
for carro in carros:
    print(carro)


# Usando enumerate

for indice, carro in enumerate(carros):
    print(f'{indice}: {carro}')
        

# FILTRO
# Usando APPEND

numeros = [1, 30, 21, 2, 9,65, 34]
pares = []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)

print(pares)

# FILTRO V2
numeros = [1, 30, 21, 2, 9,65, 34]
pares = [numero for numero in numeros if numero % 2 == 0]
print(pares)

# Modificando valores
numeros = [1, 30, 21, 2, 9, 65, 34]
quadrado = []

for numero in numeros:
    quadrado.append(numero ** 2) # Armazenando todos os valores da lista ao quadrado.
    print(quadrado)
    print(numeros[2])

# Modificando valores V2
numeros = [1, 30, 21, 2, 9,65, 34]
quadrado = [numero ** 2 for numero in numeros]
print(quadrado)
