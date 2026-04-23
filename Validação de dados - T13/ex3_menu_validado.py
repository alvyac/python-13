# Exercicio 3: Menu com validacao
while True:
    print("\n=== MENU ===")
    print("1 - Falar Oi")
    print("2 - Falar Tchau")
    print("3 - Sair")
    
    opcao = None
    while opcao is None:
        try:
            opcao = int(input("Escolha: "))
            if opcao < 1 or opcao > 3:
                print("Opcao invalida! Digite 1, 2 ou 3.")
                opcao = None
        except ValueError:
            print("Digite um numero valido!")
    
    if opcao == 1:
        print("Oi! Tudo bem?")
    elif opcao == 2:
        print("Tchau! Volte sempre!")
    elif opcao == 3:
        print("Saindo...")
        break