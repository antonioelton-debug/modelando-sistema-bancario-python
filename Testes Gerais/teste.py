""" entrada = input().strip().split()
#preco_str, codigo_promocao = entrada.split()


preco = float(entrada[0])
codigo_promocao = entrada[1].upper()


if codigo_promocao == "S":
  preco_final = preco * 0.90
else:
  preco_final = preco

print(f"{preco_final:.2f}") """

print('=' * 150)

produtos = input().strip().split()

mais_frequente = None
maior_contagem = -1

for produto in produtos:
    contagem_atual = produtos.count(produto)

    if contagem_atual > maior_contagem:
        maior_contagem = contagem_atual
        mais_frequente = produto

print(mais_frequente)