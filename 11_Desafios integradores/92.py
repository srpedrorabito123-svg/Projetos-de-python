secreto = 7

numero = int(input("Tente adivinhar o número: "))

while numero != secreto:
    print("Você errou!")
    numero = int(input("Tente novamente: "))

print("Parabéns! Você acertou!")

