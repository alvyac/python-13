# Validando opcao de menu (1 a 4)
opcao = 0

while opcao < 1 or opcao > 4:
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Buscar")
    print("4 - Sair")
    opcao = int(input("Escolha uma opcao (1 a 4): "))
    
    if opcao < 1 or opcao > 4:
        print("Opcao invalida! Tente novamente.")

print(f"Opcao escolhida: {opcao}")