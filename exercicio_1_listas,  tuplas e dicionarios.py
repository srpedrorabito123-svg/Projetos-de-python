musicas = []
for i in range(5):
    musica = input(f"Digite o nome da musica {i + 1}:")
    musicas.append(musica)
    print(musicas)
print(musicas[1])
print(musicas[-1])
quantidade = len(musicas)
print(f"Essa é a quantidade de musicas na sua lista {quantidade}")
lista_de_ordem_alfabetica = sorted(musicas)
print(lista_de_ordem_alfabetica)
print(f"Essa é a sua lista em ordem alfabetica: {lista_de_ordem_alfabetica}")