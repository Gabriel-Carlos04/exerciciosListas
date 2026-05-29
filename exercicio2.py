#Sem usar as funções nativas max(), min() ou sum(),
#escreva um algoritmo usando laços (for ou while) que percorra uma lista de preços e encontre:
#O maior preço, o menor preço, a media dos preços

precos = [49.90, 12.00, 250.00, 99.90, 5.50]
media = 0

for x in precos:
    media += x

for y in precos:
    precos.sort()

print(f"Menor: {precos[0]}")
print(f"Maior: {precos[-1]}")
print(f"Media: {media/len(precos)}")