# Programa para calcular o preço da passagem

distancia = float(input("Digite a distancia da viajem em Km: "))
if distancia <= 200:

    preco = distancia * 0.50
else:
    preco = distancia * 0.45

print(f"Distância: {distancia} km")
print(f"Valor da passagem: R$ {preco:.2f}")