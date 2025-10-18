numeros = [1, 10, 3, 12, 89, 114]

maior = max(numeros)
copia = [n for n in numeros if n != maior]
segundo_maior = max(copia)

print("O segundo maior número é:", segundo_maior)
