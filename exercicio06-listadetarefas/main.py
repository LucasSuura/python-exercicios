print("====== LISTA DE TAREFAS ======")

tarefas = []

opcao = ""

while opcao != "5":
    print("\nEscolha uma opção:")
    print("\n1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Remover tarefa")
    print("5 - Sair")

    while True:
        opcao = input("\nOpção: ")

        if opcao in ["1", "2", "3", "4", "5"]:
            break

        print("Opção inválida! Tente novamente.")

    if opcao == "1":
        while True:
            descricao = input("Digite a descrição da tarefa: ").strip()

            if descricao != "":
                break

            print("Digite uma descrição válida.")

        tarefa = {
            "descricao": descricao,
            "concluida": False
        }

        tarefas.append(tarefa)

        print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if not tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\n===== TAREFAS =====")

            for indice, tarefa in enumerate(tarefas, start=1):
                if tarefa["concluida"]:
                    status = "[X]"
                else:
                    status = "[ ]"

                print(f"{indice} - {status} {tarefa['descricao']}")

    elif opcao == "3":
        if not tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            while True:
                try:
                    numero = int(input("Qual tarefa deseja concluir? "))
                    break
                except ValueError:
                    print("Digite um número válido.")

            if numero < 1 or numero > len(tarefas):
                print("Tarefa inválida.")
            else:
                tarefa = tarefas[numero - 1]

                if tarefa["concluida"]:
                    print("Essa tarefa já foi concluída.")
                else:
                    tarefa["concluida"] = True
                    print("Tarefa concluída!")

    elif opcao == "4":
        if not tarefas:
            print("Nenhuma tarefa cadastrada.")
        else:
            while True:
                try:
                    numero = int(input("Qual tarefa deseja remover? "))
                    break
                except ValueError:
                    print("Digite um número válido.")

            if numero < 1 or numero > len(tarefas):
                print("Tarefa inválida.")
            else:
                removida = tarefas.pop(numero - 1)
                print(f"Tarefa '{removida['descricao']}' removida com sucesso!")

    elif opcao == "5":
        print("Programa encerrado.")