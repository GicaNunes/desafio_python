numeros = [1, 2, 2, 3, 4, 4, 5, 1, 6]

# dict.fromkeys mantém a ordem e remove duplicados
sem_duplicados = list(dict.fromkeys(numeros))

print("Lista original:", numeros)
print("Lista sem duplicados:", sem_duplicados)
