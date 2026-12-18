arquivo = open("texto.txt", "w")
arquivo.write("Estou aprendendo Python!")
arquivo.close()

arquivo = open("texto.txt", "r")
texto = arquivo.read()

print(texto)

arquivo.close()