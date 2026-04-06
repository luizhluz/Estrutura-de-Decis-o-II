# Programa para validar e exibir uma string

texto = input("Digite uma string: ")

# Verifica se está vazio ou só com espaços
if texto.strip() == "":
    print("Dado inválido")
else:
    print(f"Você digitou: {texto}")