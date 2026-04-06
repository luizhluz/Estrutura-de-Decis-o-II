# Programa para calcular valor a pagar no posto

litros = float(input("Digite a quantidade de litros: "))
tipo = input("Digite o tipo de combustível (A - Álcool / G - Gasolina): ").upper()

# Preços por litro
preco_alcool = 2.89
preco_gasolina = 4.95

if tipo == "A":
    preco = preco_alcool
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05

elif tipo == "G":
    preco = preco_gasolina
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06

else:
    print("Tipo de combustível inválido! ")
    preco = 0
    desconto = 0

# Cálculo
valor_bruto = litros * preco
valor_desconto = valor_bruto * desconto
valor_final = valor_bruto - valor_desconto

# Saída
if preco != 0:
    print(f"Valor bruto: R$ {valor_bruto:.2f} ")
    print(f"Desconto: R$ {valor_desconto:.2f} ")
    print(f"Valor a pagar: R$ {valor_final:.2f} ")