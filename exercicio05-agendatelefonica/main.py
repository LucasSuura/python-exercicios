print("====== AGENDA TELEFÔNICA ======")

agenda = {}

opcao = ""

while opcao != "5":
    print("\nEscolha uma opção:")
    print("\n1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Remover contato")
    print("5 - Sair")

    while True:
        opcao = input("\nOpção: ")

        if opcao in ["1", "2", "3", "4", "5"]:
            break

        print("Opção inválida! Tente novamente.")

    if opcao == "1":
        while True:
            nome = input("Digite o nome do contato: ").strip()

            if nome != "":
                break

            print("Digite um nome válido.")

        if nome.lower() in [contato.lower() for contato in agenda]:
            print(f"{nome} já está cadastrado.")
        else:
            while True:
                telefone = input("Digite o telefone: ").strip()

                if telefone == "":
                    print("Digite um telefone.")
                elif not telefone.isdigit():
                    print("Digite apenas números.")
                else:
                    break

            agenda[nome] = telefone
            print(f"{nome} foi cadastrado com sucesso!")

    elif opcao == "2":
        if not agenda:
            print("Nenhum contato cadastrado.")
        else:
            print("\n===== CONTATOS =====")
            for indice, (nome, telefone) in enumerate(agenda.items(), start=1):
                print(f"{indice} - {nome}: {telefone}")

    elif opcao == "3":
        nome = input("Digite o nome do contato: ").strip()

        for contato, telefone in agenda.items():
            if contato.lower() == nome.lower():
                print(f"Contato encontrado:")
                print(f"Nome: {contato}")
                print(f"Telefone: {telefone}")
                break
        else:
            print("Contato não encontrado.")

    elif opcao == "4":
        nome = input("Digite o nome do contato que deseja remover: ").strip()

        for contato in list(agenda.keys()):
            if contato.lower() == nome.lower():
                del agenda[contato]
                print(f"{contato} foi removido com sucesso!")
                break
        else:
            print("Contato não encontrado.")

    elif opcao == "5":
        print("Programa encerrado.")