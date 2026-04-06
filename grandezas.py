# Programa para cálculo de grandezas elétricas

while True:
   
    print("CÁLCULO DE GRANDEZAS ELÉTRICAS")
    print("1. Tensão (em Volt)")
    print("2. Resistência (em Ohm)")
    print("3. Corrente (em Ampére)")
    print("4. Sair do programa")
  

    opcao = input("Qual grandeza deseja calcular? ")

    if opcao == "1":
                # Cálculo da Tensão
        r = float(input("Informe a Resistência (Ohm): "))
        i = float(input("Informe a Corrente (Ampére): "))
        u = r * i
        print(f"Tensão (U) = {u:.2f} V")

    elif opcao == "2":
                 # Cálculo da Resistência
        u = float(input("Informe a Tensão (Volt): "))
        i = float(input("Informe a Corrente (Ampére): "))
        if i != 0:
            r = u / i
            print(f"Resistência (R) = {r:.2f} Ω")
        else:
            print("Erro: Corrente não pode ser zero!")

    elif opcao == "3":
                  # Cálculo da Corrente
        u = float(input("Informe a Tensão (Volt): "))
        r = float(input("Informe a Resistência (Ohm): "))
        if r != 0:
            i = u / r
            print(f"Corrente (I) = {i:.2f} A")
        else:
            print("Erro: Resistência não pode ser zero!")

    elif opcao == "4":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida!")

    print()
      # linha em branco para separar execuções