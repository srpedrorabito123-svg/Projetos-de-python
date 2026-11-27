#Coverter um N segundos em horas, minutos e segundos 
t = int(input("Digite o tempo em segundos que você deseja converter: \n"))
horas = t // 3600
minutos = (t % 3600) // 60
segundos = t % 60
print(f"Esse é seu tempo em horas: {horas}, minutos: {minutos} e o resto em segundos: {segundos}")
print(f"{horas}:{minutos}:{segundos}")
# // é resto interio da divisão
# % é o resto real da divisão