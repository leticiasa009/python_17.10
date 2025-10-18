nomes = ["Juliana", "Pedro", "Jéssica", "Paulo", "João"]
nome = input("Digite um nome: ")

if nome in nomes:
    print(f"{nome} está na lista!")
else:
    print(f"{nome} não foi encontrado.")
