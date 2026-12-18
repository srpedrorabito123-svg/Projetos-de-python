texto = input("Digite uma frase: ").lower()

contador = 0

for letra in texto:
    if letra in "aeiou":
        contador += 1

print("Quantidade de vogais:", contador)
