nome = 'Antonio Elton Rios Lima'

print(nome[0]) # Pegando a primeira letra da string
print(nome[-1]) # Pegando a última letra da string (possível controlar usando números negativos. Ex: -2 para a penúltima e assim por diante)
print(nome[:9]) # Pegando até a nona letra (incluindo espaço) sem setar o início
print(nome[10:]) # Marcando o início e deixando o fim sem setar (décima em diante)
print(nome[10:11]) # Escolhendo o intervalo ente a déciam e décia primeira letra (retorna somente a décima no teste feito)
print(nome[8:13:2]) # Setando o intervalo de início e fim, e pegando sempre a próxima segunda letra (8,10,12...).  
print(nome[:]) # Retornando a string completa, deixado o início e fim vazios
print(nome[::-1]) # Retornando a string espelhada (modo inverso)