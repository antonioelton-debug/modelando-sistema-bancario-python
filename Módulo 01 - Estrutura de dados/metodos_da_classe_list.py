lista = []

print(lista)
# Append adiciona um objeto dentro da lista
lista.append(1)
lista.append('Python')
lista.append([40, 30, 20])
lista.append('Antonio')

print(lista)

# Clear limpa a lista
lista.clear()

print(lista)


# Copy - Fazendo uma cópia da lista
lista = [1, 'Python', [40, 30, 20]]

l2 = lista.copy()

print(lista)

print(l2)

print(id(lista), id(l2))

# Count usado para verificar quantas vezes um objeto aparece na lista

cores = ['vermelho', 'azul', 'verde', 'azul']

print(cores.count('vermelho'))
print(cores.count('azul'))
print(cores.count('verde'))

# Extend usado para juntar listas (não checa duplicados)
linguagens = ['Python', 'JS', 'C', 'Java']
print(linguagens)
linguagens.extend(['Java', 'CSharp'])
print(linguagens)

# Index Busca a primeira ocorrência do objeto buscado

linguagens = ['Python', 'JS', 'C', 'Java', 'Java', 'CSharp']

print(linguagens.index('Java'))
print(linguagens.index('Python'))

# POP tira sempre o último elemento da lista. Posso setar a posição do elemento que quero tirar da lista.
linguagens = ['Python', 'JS', 'C', 'Java', 'Java', 'CSharp']
print(linguagens.pop())
print(linguagens)
print(linguagens.pop(0))
print(linguagens)

# Remove é mais uma forma de retirar elementos da lista, mas nesse caso passamos o elemento em si e não a posição dele.
linguagens = ['Python', 'JS', 'C', 'Java', 'Java', 'CSharp']
print(linguagens)
linguagens.remove('JS')
print(linguagens)

# Reverse transpõe a lista, faz o espelhamento dela.
linguagens = ['Python', 'JS', 'C', 'Java', 'CSharp']
print(linguagens)
linguagens.reverse()
print(linguagens)

# Sort ordena a lista
linguagens = ['Python', 'Js', 'C', 'Java', 'Csharp']
linguagens.sort()
print(linguagens)

# Sort reverse ordena de forma inversa
linguagens = ['Python', 'Js', 'C', 'Java', 'Csharp']
linguagens.sort(reverse=True)
print(linguagens)

# Key (lambda é uma função anônima, sem nome)
linguagens = ['Python', 'Js', 'C', 'Java', 'Csharp']
linguagens.sort(key=lambda x: len(x))
print(linguagens)

linguagens = ['Python', 'Js', 'C', 'Java', 'Csharp']
linguagens.sort(key=lambda x: len(x), reverse=True)
print(linguagens)

# Len usado para ver o tamanho do elemento (string, lista...)
linguagens = ['Python', 'Js', 'C', 'Java', 'Csharp']

print(len(linguagens))

# Sorted função built-in também usada para ordenar
linguagens = ['Python', 'Js', 'C', 'Java', 'Csharp']

print(sorted(linguagens, key=lambda x: len(x)))
print(sorted(linguagens, key=lambda x: len(x), reverse=True))