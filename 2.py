numero = int(input("Digite um número: "))
if numero % 2 == 0:
    print("O número é par.")
else:
    print("O número é ímpar.")
    
for i in range(5):
    print(f"Contagem: {i}")
    
contador = 0
while contador < 3:
    print(f"Contador: {contador}")
