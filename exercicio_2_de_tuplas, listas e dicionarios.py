nomes = []
for i in range(5):
    nome = input(f"Digite o {i + 1}° nome: ")
    nomes.append(nome)
print(nomes)
correcao = input("Você digitou algum nome errado? (sim/não): ")
if correcao == "sim" or correcao == "Sim":
    nome_errado = input("Digite o nome errado que você digitou: ")
    while nome_errado in nomes:
        N = int(input("Digite a posição do nome erra do que você digitou: "))
        nome_correto = input("Digite o nome correto: ")
        nomes[N] = nome_correto
else:
    print("você digitou tudo corretamente ou você inventou um nome agora")
print(nomes)