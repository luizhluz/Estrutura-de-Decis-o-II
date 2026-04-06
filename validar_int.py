# Programa para validar e exibir um número inteiro

entrada = input("Digite um número inteiro: ")

# Verifica se está vazio ou só com espaços
if entrada.strip() == "":
    print("Dado inválido")
else:
    try:
        numero = int(entrada)
        print(f"Você digitou: {numero}")
    except ValueError:
        print("Dado inválido")