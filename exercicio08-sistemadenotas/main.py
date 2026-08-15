print("====== SISTEMA DE NOTAS ======")

alunos = []
opcao = ""

while opcao != "5":
    print("\nEscolha uma opção:")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Ver situação do aluno")
    print("4 - Mostrar estatísticas")
    print("5 - Sair")

    while True:
        opcao = input("\nOpção: ")

        if opcao in ["1", "2", "3", "4", "5"]:
            break

        print("Opção inválida! Tente novamente.")

    if opcao == "1":
        # Validação do nome e verificação de duplicidade
        while True:
            nome = input("\nNome do aluno: ").strip()

            if nome == "":
                print("O nome não pode ficar vazio.")
                continue

            ja_existe = False
            for aluno in alunos:
                if aluno["nome"].lower() == nome.lower():
                    ja_existe = True
                    break

            if ja_existe:
                print("Este aluno já está cadastrado! Digite outro nome.")
            else:
                break

        # Leitura e validação das 3 notas
        notas = []
        for i in range(1, 4):
            while True:
                try:
                    nota = float(input(f"Nota {i}: "))
                    if 0 <= nota <= 10:
                        notas.append(nota)
                        break
                    print("A nota deve estar entre 0 e 10.")
                except ValueError:
                    print("Digite uma nota válida.")

        aluno = {
            "nome": nome,
            "notas": notas
        }

        alunos.append(aluno)
        print("Aluno cadastrado com sucesso!")

    elif opcao == "2":
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            print("\n===== ALUNOS =====")
            for indice, aluno in enumerate(alunos, start=1):
                print(f"{indice} - {aluno['nome']}")

    elif opcao == "3":
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            nome_busca = input("Digite o nome do aluno: ").strip()
            aluno_encontrado = None

            for aluno in alunos:
                if aluno["nome"].lower() == nome_busca.lower():
                    aluno_encontrado = aluno
                    break

            if aluno_encontrado is None:
                print("Aluno não encontrado.")
            else:
                media = sum(aluno_encontrado["notas"]) / len(aluno_encontrado["notas"])

                if media >= 7:
                    situacao = "Aprovado"
                elif media >= 5:
                    situacao = "Recuperação"
                else:
                    situacao = "Reprovado"

                print(f"\nMédia: {media:.1f}")
                print(f"Situação: {situacao}")

    elif opcao == "4":
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            total_alunos = len(alunos)
            aprovados = 0
            recuperacao = 0
            reprovados = 0
            soma_medias = 0

            for aluno in alunos:
                media = sum(aluno["notas"]) / len(aluno["notas"])
                soma_medias += media

                if media >= 7:
                    aprovados += 1
                elif media >= 5:
                    recuperacao += 1
                else:
                    reprovados += 1

            media_turma = soma_medias / total_alunos

            print("\n===== ESTATÍSTICAS =====")
            print(f"Total de alunos: {total_alunos}")
            print(f"Aprovados: {aprovados}")
            print(f"Recuperação: {recuperacao}")
            print(f"Reprovados: {reprovados}")
            print(f"Média da turma: {media_turma:.1f}")

    elif opcao == "5":
        print("Programa encerrado.")