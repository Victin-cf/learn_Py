#  -- Variaveis
nomes = []
idades = []

# -- Seleção de quastos cadastros serão feitos
while True:
    try:
        pessoas = int(input("Quantas pessoas serão cadastradas: "))
        break
    except ValueError:
        print("Digite apenas números!")

# -- Cadastro NOMES e IDADES       
for i in range(pessoas):
    nome = input(f'\nNOME da {i+1}ª pessoa: ')
    nomes.append(nome)
    while True:
        try:
            idade = int(input(f'IDADE da {i+1}ª pessoa: '))
            idades.append(idade)
            break
        except ValueError:
            print("Para IDADE digite apenas números!")
            
# -- Mostrar cadastros
for j in range(pessoas):
    
    
