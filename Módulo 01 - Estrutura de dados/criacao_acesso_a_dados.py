contatos = {
    'guilherme@gmail.com': {'nome': 'Guilherme', 'telefone': '3333-2221'},
    'micheleluna@gmail.com': {'nome': 'Michele', 'telefone': '7777-7777'},
    'antonio@gmail.com': {'nome': 'Antonio', 'telefone': '5555-5555'},
    'krid3r@outlook.com': {'nome': 'Krid3r', 'telefone': '2222-2222'},
}

for chave in contatos:
    print(chave, contatos[chave])

print('=' * 100)

for chave, valor in contatos.items():
    print(chave, valor)

