def buscar_conta(contas, mensagem="\nNome da conta: "):
    nome_busca = input(mensagem).strip()
    for conta in contas:
        if conta["nome"].lower() == nome_busca.lower():
            return conta
    return None


print("====== SISTEMA BANCÁRIO ======")

contas = []
opcao = ""

while opcao != "7":
    print("\nEscolha uma opção:")
    print("1 - Criar conta")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Consultar saldo")
    print("5 - Extrato")
    print("6 - Transferência")
    print("7 - Sair")

    while True:
        opcao = input("\nOpção: ")

        if opcao in ["1", "2", "3", "4", "5", "6", "7"]:
            break

        print("Opção inválida! Tente novamente.")

    if opcao == "1":
        # Validação do nome e prevenção de duplicidade
        while True:
            nome = input("\nNome do titular: ").strip()

            if nome == "":
                print("O nome não pode ficar vazio.")
                continue

            ja_existe = False
            for conta in contas:
                if conta["nome"].lower() == nome.lower():
                    ja_existe = True
                    break

            if ja_existe:
                print("Já existe uma conta com esse nome. Digite outro nome.")
            else:
                break

        conta = {
            "nome": nome,
            "saldo": 0.0,
            "extrato": []
        }

        contas.append(conta)
        print("Conta criada com sucesso!")

    elif opcao == "2":
        if not contas:
            print("Nenhuma conta cadastrada.")
        else:
            conta_encontrada = buscar_conta(contas)

            if conta_encontrada is None:
                print("Conta não encontrada.")
            else:
                while True:
                    try:
                        valor = float(input("Valor do depósito: R$ "))
                        if valor > 0:
                            break
                        print("O valor do depósito deve ser maior que zero.")
                    except ValueError:
                        print("Digite um valor numérico válido.")

                conta_encontrada["saldo"] += valor
                conta_encontrada["extrato"].append(f"Depósito: + R$ {valor:.2f}")
                print("\nDepósito realizado!")
                print(f"Saldo: R$ {conta_encontrada['saldo']:.2f}")

    elif opcao == "3":
        if not contas:
            print("Nenhuma conta cadastrada.")
        else:
            conta_encontrada = buscar_conta(contas)

            if conta_encontrada is None:
                print("Conta não encontrada.")
            else:
                while True:
                    try:
                        valor = float(input("Valor do saque: R$ "))
                        if valor > 0:
                            break
                        print("O valor do saque deve ser maior que zero.")
                    except ValueError:
                        print("Digite um valor numérico válido.")

                if valor > conta_encontrada["saldo"]:
                    print("Saldo insuficiente.")
                else:
                    conta_encontrada["saldo"] -= valor
                    conta_encontrada["extrato"].append(f"Saque: - R$ {valor:.2f}")
                    print("\nSaque realizado!")
                    print(f"Saldo: R$ {conta_encontrada['saldo']:.2f}")

    elif opcao == "4":
        if not contas:
            print("Nenhuma conta cadastrada.")
        else:
            conta_encontrada = buscar_conta(contas)

            if conta_encontrada is None:
                print("Conta não encontrada.")
            else:
                print(f"\nSaldo atual de {conta_encontrada['nome']}: R$ {conta_encontrada['saldo']:.2f}")

    elif opcao == "5":
        if not contas:
            print("Nenhuma conta cadastrada.")
        else:
            conta_encontrada = buscar_conta(contas)

            if conta_encontrada is None:
                print("Conta não encontrada.")
            else:
                print("\n===== EXTRATO =====")
                if not conta_encontrada["extrato"]:
                    print("Nenhuma movimentação realizada.")
                else:
                    for item in conta_encontrada["extrato"]:
                        print(item)

                print(f"\nSaldo atual: R$ {conta_encontrada['saldo']:.2f}")

    elif opcao == "6":
        if len(contas) < 2:
            print("É necessário ter pelo menos 2 contas para realizar transferências.")
        else:
            conta_origem = buscar_conta(contas, "\nConta de origem: ")

            if conta_origem is None:
                print("Conta de origem não encontrada.")
            else:
                conta_destino = buscar_conta(contas, "Conta de destino: ")

                if conta_destino is None:
                    print("Conta de destino não encontrada.")
                elif conta_origem == conta_destino:
                    print("Não é possível transferir para a mesma conta.")
                else:
                    while True:
                        try:
                            valor = float(input("Valor da transferência: R$ "))
                            if valor > 0:
                                break
                            print("O valor deve ser maior que zero.")
                        except ValueError:
                            print("Digite um valor numérico válido.")

                    if valor > conta_origem["saldo"]:
                        print("Saldo insuficiente na conta de origem.")
                    else:
                        conta_origem["saldo"] -= valor
                        conta_destino["saldo"] += valor

                        conta_origem["extrato"].append(f"Transferência enviada ({conta_destino['nome']}): - R$ {valor:.2f}")
                        conta_destino["extrato"].append(f"Transferência recebida ({conta_origem['nome']}): + R$ {valor:.2f}")

                        print("\nTransferência realizada com sucesso!")

    elif opcao == "7":
        print("Programa encerrado.")