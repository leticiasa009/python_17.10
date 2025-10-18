numeros = []
for i in range(10):
    n = int(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

maiores = [x for x in numeros if x > 10]

print("Todos os números:", numeros)
print("Números maiores que 10:", maiores)
