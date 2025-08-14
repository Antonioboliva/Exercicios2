loja1 = {"Iphone 16 pro", "Galaxy S25 Ultra", "Motorola Edge 60", "Nokia Tijolão", "Sansung A25", "Realme Note 60"}
loja2 = {"Iphone 16 pro", "Sansung A36", "Nokia Tijolão", "Honor X7c", "Galaxy S25 Ultra", "Multilaser E Pro"}
#Mostrando os Produtos
print("Smartphone da loja 1: ", loja1)
print("Smartphone da loja 2: ", loja2)
#Mostrando Produtos das duas lojas juntas
produtos = loja1 | loja2
print("Mostrando produtos  que sao possiveis comprar em ambas as lojas: ", produtos)
#Mostrando os Produtos q tem igual nas duas lojas
produtos1 = loja1 & loja2
print("Mostrando interseção das lojas: ",produtos1)