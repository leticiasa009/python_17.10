compras = []

while True:
    print("\n--- Lista de Compras ---")
    print("1 - Adicionar item")
    print("2 - Remover item")
    print("3 - Mostrar lista")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        item = input("Digite o item para adicionar: ")
        compras.append(item)
    elif opcao == "2":
        item = input("Digite o item para remover: ")
        if item in compras:
            compras.remove(item)
        else:
            print("Item não encontrado.")
    elif opcao == "3":
        print("Lista de compras:", compras)
    elif opcao == "4":
        print("Saindo... até logo!")
        break
    else:
        print("Opção inválida!")
