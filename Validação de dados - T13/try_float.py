# Validando entrada de numero decimal
preco = None

while preco is None:
    try:
        preco = float(input("Digite o preco do produto: R$ "))
        if preco < 0:
            print("O preco nao pode ser negativo!")
            preco = None
    except ValueError:
        print("Erro! Digite um numero valido (use ponto para decimais).")

print(f"Preco cadastrado: R$ {preco:.2f}")