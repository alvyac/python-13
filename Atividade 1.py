numero = None

while numero is None:
    try:
        numero = int(input("Digite um numero inteiro: "))
    except ValueError:
        print("Erro! Você deve digitar apenas numeros inteiros.")

print(f"Numero digitado: {numero}")
