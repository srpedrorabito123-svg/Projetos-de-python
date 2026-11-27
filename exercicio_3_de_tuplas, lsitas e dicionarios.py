temperaturas  = []
for i in range(7):
    temperatura = float(input(f"Digite a {i + 1}° temperatura registrada: "))
    temperaturas.append(temperatura)
print(f"essa é a sua lista atual apos os registros: {temperaturas} \n")
menor_temperatura = min(temperaturas)
media_da_temperatura = sum(temperaturas) / len(temperaturas)    
maior_temperatura = max(temperaturas)
print(f"Essa é a menor temperatura registrada: {menor_temperatura} \n")
print(f"Essa é a media das temperaturas registradas: {media_da_temperatura} \n")
print(f"Essa é a maior temperatura registrada:{maior_temperatura} \n")
acima_da_media = 0
for temperatura in temperaturas:
    if temperatura > media_da_temperatura:
        acima_da_media += 1
print(f"Essa é quantidade de temperaturas acima da media: {acima_da_media} \n")
print("Essa é a lista em ordem crescente:")
print(sorted(temperaturas))
print("Essas são as três ultimas temperaturas: ")
print(temperaturas[4:7])

dia = 0
for temperatura in temperaturas:
    dia += 1
    print(f"No dia {dia} a tenperatura foi: {temperatura}° \n")