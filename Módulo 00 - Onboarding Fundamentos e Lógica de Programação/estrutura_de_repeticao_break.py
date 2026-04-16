

while True:
    numero = int(input('Informe um número: '))

    if numero == 10:
        print(numero)
        break

    print(numero)

""" for numero in range(100):
    if numero == 10:
            continue # Exibe a sequência de 0 a 100, sem exibir o número 10. PULA A EXECUÇÂO!
    print(numero, end='') """

for numero in range(100):
    if numero == 10:
            break

    print(numero, end='')