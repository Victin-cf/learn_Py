#  -- Variaveis
cadastro = []

# -- Seleção de quastos cadastros serão feitos
while True:
    try:
        pessoas = int(input("Quantas pessoas serão cadastradas: "))
        break
    except ValueError:
        print("Digite apenas números!")

# -- Cadastro       
for i in range(pessoas):
    nome = input(f'\nNOME da {i+1}ª pessoa: ')

    while True:
        try:
            idade = int(input(f'IDADE da {i+1}ª pessoa: '))
            break
        except ValueError:
            print("Para IDADE digite apenas números!")

cadastro.append({"nomes": nome,  "idades": idade})
            
# -- Mostrar cadastros
print("\n--- CADASTROS ---")
for pessoa in cadastro:
    print(f"NOME: {pessoa['nomes']}\nIDADE: {pessoa['idades']}\n")

# -- Calculando Idade média
media = sum([p['idades'] for p in cadastro]) / len(['idades'])
print(f'A media da idade do grupo é {media:.2f}')

# -- Quais são mairoes ou menores de idade
for k in range(pessoas):
    if idade < 18:
        print(f'{nome[k]} é menor de idade')
    else:
        print(f'{nome[k]} é maior de idade')

# -- Mais velho e mais novo
for p in cadastro:
    if p['idades'] < 18:
        print(f"{p['nomes']} é menor de idade")
    else:
        print(f"{p['nomes']} é maior de idade")
