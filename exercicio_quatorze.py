nomes = []
for i in range(5):
    nome = input(f"Digite o {i+1}º nome: ")
    nomes.append(nome)

inverso = sorted(nomes, reverse=True)

print("Lista original:", nomes)
print("Lista ordem inversa:", inverso)
