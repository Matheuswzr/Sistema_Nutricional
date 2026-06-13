from funcoes import carregar_csv

lista_alimentos = carregar_csv()

while True:
    print("\n--- MENU ---")
    print("1. Ver os Alimentos cadastrados")
    print("2. Montar Cardápio diário")
    print("3. Pesquisar Alimento por nome")
    print("4. Compare dois Alimentos")
    print("5. Filtrar Alimentos por restrição")
    print("6. Calcule o Seu IMC")
    print("7. Sair")
    
    opcao = input("Escolha uma opção (1-7): ")
    
    if opcao == '1':
        print("Você escolheu Ver os Alimentos cadastrados!")
        
        print(f"\n{'Nome':<18} | {'Categoria':<10} | {'Calorias':>8} | {'Prot.':>6} | {'Carb.':>6} | {'Gord.':>6} | {'Lactose':<7} | {'Vegano':<6}")
        print("---------" * 10)
        
        for alimento in lista_alimentos:
            
            nome = alimento[0]
            categoria = alimento[1]
            calorias = f"{alimento[2]}kcal"
            proteinas = f"{alimento[3]}g"
            carboidratos = f"{alimento[4]}g"
            gorduras = f"{alimento[5]}g"
            lactose = alimento[6]
            vegano = alimento[7]
            
            print(f"{nome:<18} | {categoria:<10} | {calorias:>8} | {proteinas:>6} | {carboidratos:>6} | {gorduras:>6} | {lactose:<7} | {vegano:<6}")
            
        print("----------" * 10)

        
    if opcao == '2':
        print("Você escolheu Montar o Cardápio diário")

    if opcao == '3':
        print("Voce Escolheu Pesquisar Alimento por nome!")

    if opcao == '4':
        print("Voce Escolheu Comparar dois alimentos!")

    if opcao == '5':
        print("Voce Escolheu Filtrar Alimentos por restrição!")

    if opcao == '6':
        print("Voce Escolheu Calcular o seu IMC!")
        print("")

        a = float(input("Qual a sua altura? "))
        p = float(input("Qual o seu Peso? "))

        imc = p / (a * a)

        print(f"Seu IMC foi de: {imc:.2f}")
        print("")

    if opcao == '7':
        print("Voce Escolheu Sair!")
        print("Obrigado por Usar Nosso Cardápio!")
        print("")
        print("Você Saiu!")
        break

