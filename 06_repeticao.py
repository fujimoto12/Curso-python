
for numero in range(5):
    print(numero)

for numero in range(1, 11):
    print(numero)

for numero in range(2, 11, 2):
    print(numero)

contador = 1
while contador <= 5:
    print(contador)
    contador += 1

for numero in range(1, 11):
    if numero == 5:
        break
    print(numero)

for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)

soma = 0
for numero in range(1, 6):
    soma += numero
print("Soma:", soma)
