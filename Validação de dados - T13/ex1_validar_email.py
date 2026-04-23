# Exercicio 1: Validar email
email = ""

while "@" not in email or "." not in email:
    email = input("Digite seu email: ")
    if "@" not in email or "." not in email:
        print("Email invalido! O email deve conter @ e .")

print(f"Email cadastrado: {email}")