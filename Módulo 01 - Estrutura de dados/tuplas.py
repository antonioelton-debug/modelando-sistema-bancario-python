matriz = (
    [1, 'a', 2],
    ['b', 3, 4],
    [6, 5, 'c']
)

print(matriz[0])
print(matriz[0][0])
print(matriz[0][-1])
print(matriz[-1][-1])

tupla = ('p', 'y', 't', 'h', 'o', 'n',)

print(tupla[2:])
print(tupla[:2])
print(tupla[1:3])
print(tupla[0:3:2])
print(tupla[::])
print(tupla[::-1])

tup = (1, 3,)
print(tup)

""" tup[0] = 2 # Vai gerar o erro "TypeError: 'tuple' object does not support item assignment" porque Tuplas não podem ser alteradas.
print(tup) """

# Por serem imutáveis as Tuplas têm menos métodos.

# Count

cores = ('vermelho', 'azul', 'verde', 'azul',)
print(cores.count('vermelho'))
print(cores.count('azul'))
print(cores.count('verde'))

# Index

linguagens = ('python', 'js', 'c', 'java', 'csharp',)

print(linguagens.index('java'))
print(linguagens.index('python'))

# Len - verifica o total de elementos na Tupla

print(len(linguagens))