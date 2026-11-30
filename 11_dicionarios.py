
pessoa = {
    "nome": "Ana",
    "idade": 20,
    "cidade": "Manaus"
}

print(pessoa)
print(pessoa["nome"])
print(pessoa.get("idade"))

pessoa["profissao"] = "Estudante"
print(pessoa)

pessoa["idade"] = 21
print(pessoa)

pessoa.pop("cidade")
print(pessoa)

print(pessoa.keys())
print(pessoa.values())
print(pessoa.items())

for chave, valor in pessoa.items():
    print(chave, valor)

if "nome" in pessoa:
    print("A chave nome existe")

aluno = {
    "nome": "Pedro",
    "notas": [8.0, 7.5, 9.0],
    "ativo": True
}

media = sum(aluno["notas"]) / len(aluno["notas"])
print("Média:", media)

cadastro = {
    1: {"nome": "Ana", "idade": 20},
    2: {"nome": "João", "idade": 22}
}

print(cadastro[1]["nome"])
print(cadastro[2]["idade"])
