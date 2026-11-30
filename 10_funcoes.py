
def saudacao():
    print("Olá, mundo!")

saudacao()

def cumprimentar(nome):
    print(f"Olá, {nome}!")

cumprimentar("Ana")

def somar(a, b):
    return a + b

resultado = somar(5, 3)
print(resultado)

def calcular_media(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3

print(calcular_media(8, 7, 9))

def apresentar(nome, curso="Python"):
    print(f"{nome} está estudando {curso}.")

apresentar("Carlos")
apresentar("Marina", "Engenharia de Software")

def somar_varios(*numeros):
    return sum(numeros)

print(somar_varios(1, 2, 3, 4, 5))
