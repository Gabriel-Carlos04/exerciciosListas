#Desafio: Dada uma lista de idades, crie um programa que separe essas idades em duas novas listas: menores (inferior a 18 anos) e maiores (18 anos ou mais).
#No final, exiba as duas listas.

idades = [14, 21, 18, 32, 16, 45, 12]
novaLista = []

for y in idades:
    if y < 18:
        novaLista.append(y)
        idades.remove(y)

print(idades)
print(novaLista)




