lista = ["Cruzeiro", "Vasco", "Flamengo", "Real Madrid", "Barcelona"]

print("Mostrando os 3 primeiros colocados: ", lista[0:3])#mostrando os 3 primeiros colocados
print("Mostrando os 2 ultimos colocados: ", lista[-2:])#mostrando os 3 ultimos colocados
# colocando em ordem alfabetica
sorted(lista)
print("Times em ordem alfabética: ", lista)
#achando o barcelona
posicao = lista.index("Barcelona") + 1
print("Posição do Barcelona na tabela: ", posicao)