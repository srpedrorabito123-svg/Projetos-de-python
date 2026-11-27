'''
idade = input("Digite sua idade: ")
print(idade + 1) '''
# Esse codigo da erro pois a entrda da idade é um texto e não um número inteiro
# Forma correta
idade = int(input("Digite sua idade: "))
# Para caso algume digite um texto, esse codigo não funciona pois aceita somente números inteiros.
print(idade + 1)
# Esse código funciona pois a variavel é tipo int e pode ser somada com uma constante inteira tipo o 1.