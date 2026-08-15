import random

print("====== JOGO DA ADIVINHAÇÃO ======")

print("\nEscolha a dificuldade:")
print("1 - Fácil (15 tentativas)")
print("2 - Médio (10 tentativas)")
print("3 - Difícil (5 tentativas)")

# Validação da escolha da dificuldade
while True:
    dificuldade = input("\nOpção: ")

    if dificuldade in ["1", "2", "3"]:
        break

    print("Opção inválida! Tente novamente.")

if dificuldade == "1":
    max_tentativas = 15
elif dificuldade == "2":
    max_tentativas = 10
else:
    max_tentativas = 5

numero_secreto = random.randint(1, 100)
tentativas_usadas = 0
acertou = False

print("\nTente adivinhar o número entre 1 e 100.")

# Loop principal do jogo
while tentativas_usadas < max_tentativas:
    # Validação da entrada do palpite
    while True:
        try:
            palpite = int(input("\nDigite seu palpite: "))
            if 1 <= palpite <= 100:
                break
            print("Digite um número entre 1 e 100.")
        except ValueError:
            print("Digite um número válido.")

    tentativas_usadas += 1

    if palpite < numero_secreto:
        print("Muito baixo!")
    elif palpite > numero_secreto:
        print("Muito alto!")
    else:
        acertou = True
        print("\nParabéns! Você acertou!")
        print(f"Você precisou de {tentativas_usadas} tentativa(s).")
        break

    restantes = max_tentativas - tentativas_usadas
    if restantes > 0:
        print(f"Tentativas restantes: {restantes}")

if not acertou:
    print(f"\nQue pena, suas tentativas acabaram! O número secreto era {numero_secreto}.")