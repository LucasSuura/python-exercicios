# Exercício 04 - Cadastro de alunos
print("====== CADASTRO DE ALUNOS ======")

alunos = []

opcao = ""

while opcao != "4":
    print("\nEscolha uma opção:")
    print("\n1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Buscar aluno")
    print("4 - Sair")

    while True:
        opcao = input("\nOpção: ")

        if opcao in ["1", "2", "3", "4"]:
            break

        print("Opção inválida! Tente novamente.")

    if opcao == "1":
        while True:
            nome = input("Digite o nome do aluno: ").strip()

            if nome != "":
                break

            print("Digite um nome válido.")

        if nome.lower() in [aluno.lower() for aluno in alunos]:
            print("Esse aluno já está cadastrado.")
        else:
            alunos.append(nome)
            print(f"{nome} foi cadastrado com sucesso!")
    elif opcao == "2":
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            for indice, aluno in enumerate(alunos, start=1):
                print(f"{indice} - {aluno}")
    elif opcao == "3":
        nome = input("Digite o nome do aluno: ").strip()
        for aluno in alunos:
            if aluno.lower() == nome.lower():
                print(f"Aluno encontrado: {aluno}")
                break
        else:
            print("Aluno não encontrado")
    elif opcao == "4":
        print("Programa encerrado.")
