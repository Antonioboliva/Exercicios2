# Lendo dados
nome = input("Digite seu nome: ")
media = float(input("Digite sua média: "))

# Criando dicionário
aluno = {"nome": nome, "media": media}

# Conferindo se o aluno passou
if media >= 50:
    situacao = "AP"
else:
    situacao = "RP"

# Adicionando no dicionário
aluno["situacao"] = situacao

# Exibindo resultado
print(aluno)
