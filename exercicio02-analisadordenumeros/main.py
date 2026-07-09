# Exercício 02 - Analisador de números
print("====== ANALISADOR DE NUMEROS ======")

continuar = True

while continuar:
    while True:
        try:
            numero = int(input("Digite um número: "))
            break
        except ValueError:
            print("Digite um número valido!")

    if numero % 2 == 0:
        print("O número é par")
    else:
        print("O número é impar")

    if numero == 0:
        print("O número é zero")
    elif numero > 0:
        print("O número é positivo")
    else:
        print("O número é negativo")

    while True:
        resposta = input("Deseja continuar? (S/N): ").upper()

        if resposta == "S":
            break
        elif resposta == "N":
            print("Programa encerrado. Até a próxima!")
            continuar = False
            break
        else:
            print("Opção Inválida!")
        