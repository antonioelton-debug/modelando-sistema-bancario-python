#Old style %
nome = 'Antonio'
idade = 45
profissao = 'Quality Assurance'
linguagem = 'Python'

print('Olá, me chamo %s. Eu tenho %d anos de idade, trabalho como %s e estou matriculado no curso de %s.' % (nome, idade, profissao, linguagem))

# Método format

nome = 'Antonio'
idade = 45
profissao = 'Quality Assurance'
linguagem = 'Python'

print('Olá, me chamo {}. Eu tenho {} anos de idade, trabalho como {} e estou matriculado no curso de {}.' .format(nome, idade, profissao, linguagem))

print('Olá, me chamo {3}. Eu tenho {2} anos de idade, trabalho como {1} e estou matriculado no curso de {0}.' .format(linguagem, profissao, idade, nome)) # Usando índice para setar a posição das variáveis


print('Olá, me chamo {nome}. Eu tenho {idade} anos de idade, trabalho como {profissao} e estou matriculado no curso de {linguagem}.'.format(nome=nome, idade=idade, profissao=profissao, linguagem=linguagem)) # Usando identificador dentro das strings


pessoa = {'nome': 'Elton', 'idade': 45, 'profissao': 'QA/Tester', 'linguagem': 'JavaScript'}

print('Olá, me chamo {nome}. Eu tenho {idade} anos de idade, trabalho como {profissao} e estou matriculado no curso de {linguagem}.'.format(**pessoa)) # Usando um dicionário (pessoa)

# Método f-string

nome = 'Elton'
idade = 45
profissao = 'QA/Tester'
linguagem = 'JavaScript'

print(f'Olá, me chamo {nome}. Eu tenho {idade} anos de idade, trabalho como {profissao} e estou matriculado no curso de {linguagem}.')

PI = 3.14159

print(f'Valor de PI: {PI:.2f}')
print(f'Valor de PI: {PI:10.2f}')