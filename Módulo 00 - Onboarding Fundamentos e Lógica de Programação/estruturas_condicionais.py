MAIOR_IDADE = 18
IDADE_ESPECIAL = 17
idade = int(input('Digite sua idade: '))

if idade < MAIOR_IDADE:
    print('Não apto a tirar a habilitação.')
else: 
    print('Você está apto a tirar a habilitação.')


if idade >= MAIOR_IDADE:
    print('Você está apto a tirar a habilitação.')
elif idade == IDADE_ESPECIAL:
    print('Pode fazer aulas teóricas, mas não pode fazer aulas práticas.')
else:
    print('Não apto a tirar a habilitação.')