# Programa para calcular desconto conforme forma de pagamento

print("Formas de pagamento:")
print("1 - À vista (em espécie) - 10%")
print("2 - Cartão de débito - 5%")
print("3 - Cartão de crédito - 3%")
print("4 - PIX - 7.5%")

valor = float(input("Digite o valor total da venda: R$ "))
opcao = input("Escolha a forma de pagamento (1 a 4): ")

# Aplicação dos descontos
if opcao == "1":
    desconto = 0.10
elif opcao == "2":
    desconto = 0.05
elif opcao == "3":
    desconto = 0.03
elif opcao == "4":
    desconto = 0.075
else:
    print("Opção inválida!")
    desconto = 0

valor_final = valor - (valor * desconto)

print(f"Valor final a pagar: R$ {valor_final:.2f}")