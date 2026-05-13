def obter_numeros():
    while True:
        try:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            return num1, num2
        except ValueError:
            print("Entrada inválida. Por favor, digite números válidos.")

while True:
    print("\n--- CALCULADORA --- ")
    print("1: Soma")
    print("2: Subtração")
    print("3: Multiplicação")
    print("4: Divisão")
    print("0: Sair")
    
    opcao = input("Escolha uma opção (0-4): ")
    
    if opcao == '0':
        print("Saindo da calculadora. Até mais!")
        break
    elif opcao == '1':
        n1, n2 = obter_numeros()
        print(f"Resultado: {n1} + {n2} = {n1 + n2}")
    elif opcao == '2':
        n1, n2 = obter_numeros()
        print(f"Resultado: {n1} - {n2} = {n1 - n2}")
    elif opcao == '3':
        n1, n2 = obter_numeros()
        print(f"Resultado: {n1} * {n2} = {n1 * n2}")
    elif opcao == '4':
        n1, n2 = obter_numeros()
        if n2 == 0:
            print("Erro: Não é possível dividir por zero!")
        else:
            print(f"Resultado: {n1} / {n2} = {n1 / n2}")
    else:
        print("Opção inválida. Por favor, escolha uma opção entre 0 e 4.")