# Exercicio 2: Validar telefone
telefone = ""

while len(telefone) != 11 or not telefone.isdigit():
    telefone = input("Digite o telefone (11 digitos): ")
    if len(telefone) != 11:
        print("O telefone deve ter exatamente 11 digitos!")
    elif not telefone.isdigit():
        print("Digite apenas numeros!")

print(f"Telefone cadastrado: {telefone}")