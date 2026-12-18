def fatorial(numero):
    if numero == 1:
        return 1
    else:
        return numero * fatorial(numero - 1)

n = int(input("Digite um número: "))

print(fatorial(n))
