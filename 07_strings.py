

texto = "Python é interessante"

print(texto)
print(len(texto))
print(texto.upper())
print(texto.lower())
print(texto.capitalize())
print(texto.title())

print(texto[0])
print(texto[-1])
print(texto[0:6])
print(texto.replace("interessante", "versátil"))

frase = "maçã,banana,uva"
frutas = frase.split(",")
print(frutas)

nome = "Maria"
idade = 22
print(f"{nome} tem {idade} anos.")

texto_com_espacos = "   Python   "
print(texto_com_espacos.strip())

print("Python" in texto)
print(texto.startswith("Python"))
print(texto.endswith("interessante"))
