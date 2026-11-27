nome = str(input("Digite seu nome: \n"))
semestre = int(input("Digite seu semestre(apenas números maior que 0): \n"))
curso = str(input("Digite o nome do seu curso: \n"))
proximo_semestre = semestre + 1
while semestre <= 0:
    print("Semestre invalido, digite novamente ")
    semestre = int(input("Digite seu semestre(apenas números maior que 0): \n"))

print("nome: {}, semestre: {}, curso {} e proximo semestre: {}".format(nome, semestre, curso, proximo_semestre))