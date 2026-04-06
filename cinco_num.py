# Programa para ler e exibir cinco números

numeros = []

for i in range(1, 6):
    num = float(input(f"Digite o {i}º número: "))
    numeros.append(num)

print("Números digitados:")
for n in numeros:
    print(n)