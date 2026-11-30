
frutas = ["maçã", "banana", "uva"]
print(frutas)
print(frutas[0])
print(frutas[-1])

frutas.append("laranja")
print(frutas)

frutas.insert(1, "morango")
print(frutas)

frutas.remove("banana")
print(frutas)

ultima_fruta = frutas.pop()
print(ultima_fruta)
print(frutas)

numeros = [5, 2, 8, 1, 3]
numeros.sort()
print(numeros)

numeros.reverse()
print(numeros)

print(len(numeros))
print(sum(numeros))
print(max(numeros))
print(min(numeros))

coordenadas = (10, 20)
print(coordenadas)
print(coordenadas[0])

tupla_mista = ("Ana", 20, True)
nome, idade, estudante = tupla_mista
print(nome, idade, estudante)

lista_numeros = [numero * 2 for numero in range(1, 6)]
print(lista_numeros)
