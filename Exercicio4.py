# Lista para guardar as pessoas
pessoas = []

# Entrada de dados
for i in range(3):
    nome = input(f"Digite o nome da {i+1}ª pessoa: ")
    peso = float(input(f"Digite o peso de {nome} (kg): "))
    pessoas.append({"nome": nome, "peso": peso})

# Encontrar a mais pesada e a mais leve
mais_pesada = max(pessoas, key=lambda p: p["peso"])
mais_leve = min(pessoas, key=lambda p: p["peso"])

# Saída de resultados
print(f"A pessoa mais pesada é {mais_pesada['nome']} ({mais_pesada['peso']} kg)")
print(f"A pessoa mais leve é {mais_leve['nome']} ({mais_leve['peso']} kg)")