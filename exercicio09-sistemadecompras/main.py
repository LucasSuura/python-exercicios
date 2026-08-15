print("====== SISTEMA DE COMPRAS ======")

carrinho = []
opcao = ""

while opcao != "6":
    print("\nEscolha uma opção:")
    print("1 - Adicionar produto")
    print("2 - Listar carrinho")
    print("3 - Remover produto")
    print("4 - Ver total")
    print("5 - Finalizar compra")
    print("6 - Sair")

    while True:
        opcao = input("\nOpção: ")

        if opcao in ["1", "2", "3", "4", "5", "6"]:
            break

        print("Opção inválida! Tente novamente.")

    if opcao == "1":
        # Validação do nome
        while True:
            nome = input("\nNome do produto: ").strip()
            if nome != "":
                break
            print("O nome do produto não pode ficar vazio.")

        # Validação do preço
        while True:
            try:
                preco = float(input("Preço: R$ "))
                if preco > 0:
                    break
                print("O preço deve ser maior que zero.")
            except ValueError:
                print("Digite um valor numérico válido.")

        # Validação da quantidade
        while True:
            try:
                quantidade = int(input("Quantidade: "))
                if quantidade > 0:
                    break
                print("A quantidade deve ser maior que zero.")
            except ValueError:
                print("Digite um número inteiro válido.")

        produto = {
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade
        }

        carrinho.append(produto)
        print("Produto adicionado com sucesso!")

    elif opcao == "2":
        if not carrinho:
            print("Carrinho vazio.")
        else:
            print("\n===== CARRINHO =====")
            for indice, prod in enumerate(carrinho, start=1):
                print(f"{indice} - {prod['nome']} | R$ {prod['preco']:.2f} | Qtd: {prod['quantidade']}")

    elif opcao == "3":
        if not carrinho:
            print("Carrinho vazio.")
        else:
            print("\n===== CARRINHO =====")
            for indice, prod in enumerate(carrinho, start=1):
                print(f"{indice} - {prod['nome']}")

            while True:
                try:
                    numero = int(input("\nQual produto deseja remover? "))
                    break
                except ValueError:
                    print("Digite um número válido.")

            if numero < 1 or numero > len(carrinho):
                print("Produto inválido.")
            else:
                removido = carrinho.pop(numero - 1)
                print(f"Produto '{removido['nome']}' removido com sucesso!")

    elif opcao == "4":
        if not carrinho:
            print("Carrinho vazio.")
        else:
            total = sum(prod["preco"] * prod["quantidade"] for prod in carrinho)
            print(f"\nTotal: R$ {total:.2f}")

    elif opcao == "5":
        if not carrinho:
            print("Carrinho vazio.")
        else:
            total = sum(prod["preco"] * prod["quantidade"] for prod in carrinho)

            # Desafio extra: aplicação de desconto
            while True:
                try:
                    desconto_percent = float(input("\nDigite a porcentagem de desconto (0 se não houver): "))
                    if 0 <= desconto_percent <= 100:
                        break
                    print("O desconto deve ser entre 0 e 100%.")
                except ValueError:
                    print("Digite um valor válido.")

            valor_desconto = total * (desconto_percent / 100)
            total_final = total - valor_desconto

            print("\n===== RESUMO DA COMPRA =====")
            print(f"Total: R$ {total:.2f}")
            if valor_desconto > 0:
                print(f"Desconto de {desconto_percent:.0f}%: R$ {valor_desconto:.2f}")
            print(f"Total final: R$ {total_final:.2f}")

            carrinho.clear()
            print("\nCompra finalizada com sucesso!")

    elif opcao == "6":
        print("Programa encerrado.")