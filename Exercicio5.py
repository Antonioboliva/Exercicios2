# Quantidade de pessoas
n = int(input("Quantas pessoas deseja cadastrar? "))

soma_idades = 0
mulheres_menos_20 = 0

# Leitura dos dados
for i in range(n):
    print(f"\nPessoa {i+1}:")
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    sexo = input("Sexo (M/F): ").strip().upper()

    soma_idades += idade

    # Contar mulheres com menos de 20 anos
    if sexo == "F" and idade < 20:
        mulheres_menos_20 += 1

# Calcular média
media_idades = soma_idades / n

# Mostrar resultados
print(f"\nA média de idade do grupo é {media_idades:.1f} anos")
print(f"Quantidade de mulheres com menos de 20 anos: {mulheres_menos_20}")