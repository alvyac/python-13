# Validando idade (apenas numeros positivos)
idade = -1

while idade < 0:
    idade = int(input("Digite sua idade: "))
    if idade < 0:
        print("Idade invalida! Digite um numero positivo.")

print(f"Idade cadastrada: {idade}")