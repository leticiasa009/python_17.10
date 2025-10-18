notas = []
for i in range(5):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

media = sum(notas) / len(notas)
acima = [n for n in notas if n > media]

print("Média das notas:", media)
print("Quantidade de notas acima da média:", len(acima))
