# Exercício 01 - Calculadora Simples
print("====== CALCULADORA ======")

while True:
    try:
        numero1 = float(input("Digite o primeiro número: "))
        break
    except ValueError:
        print("Digite um número válido!")

while True:
    try:
        numero2 = float(input("Digite o segundo número: "))
        break
    except ValueError:
        print("Digite um número válido!")

print("\nEscolha a operação:")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

while True:
    opcao = input("\nOpção: ")

    if opcao in ["1", "2", "3", "4"]:
        break

    print("Opção inválida! Tente novamente.")

if opcao == "1":
    resultado = numero1 + numero2
    print(f"\nResultado: {resultado}")
elif opcao == "2":
    resultado = numero1 - numero2
    print(f"\nResultado: {resultado}")
elif opcao == "3":
    resultado = numero1 * numero2
    print(f"\nResultado: {resultado}")
elif opcao == "4":
    if numero2 != 0:
        resultado = numero1 / numero2
        print(f"\nResultado: {resultado}")
    else:
        print("Não é possível fazer divisão por zero.") 
else:
    print("Digite um número válido")
