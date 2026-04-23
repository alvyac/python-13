numero = -1

while numero < 0:
    numero = int(input("Digite um número positivo: "))
    if numero < 0:
        print("Número invalido! Digite um numero positivo.")

print(f"Número digitado: {numero}")
