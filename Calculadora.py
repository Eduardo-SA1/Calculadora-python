nome = input("Digite seu nome: ")
print(f"Olá, {nome}")
while True:
    print("=== Calculadora Simples ===")
    try:
        num1 = float(input("Digite o primeiro numero: "))
        num2 = float(input("Digite o segundo numero: "))
        operacao = input("Escolha (+, -, *, /):")
        
        soma = num1 + num2
        subtracao = num1 - num2
        multiplicacao = num1 * num2
        divisao = num1 / num2 if num2 != 0 else "Erro: Divisão por zero"

        print ("\nResultados:")

        if operacao == "+":
            print (f"soma: {soma}")
        elif operacao == "-":
            print (f"Subtracao: {subtracao}")
        elif operacao == "*":
            print (f"Multiplicacao: {multiplicacao}")
        elif operacao == "/":
            print (f"Divisao: {divisao}")
        else:
            print ("Operação inválida! Por favor, digite +, -, *, /")
            continue

        sair = input("Deseja fazer outro cálculo? (s/n):" ).lower()
        if sair == 'n':
            print ("Até logo!")
            break   
    except ValueError:
        print ("Erro: Por favor, digite apenas números")