acentos_disponiveis = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
acentos_ocupados = []

print(f"Bem vindo ao cinema, esses são os acentos disponiveis caso queira escolher: {acentos_disponiveis} \n")
while True:
    reserva = input("Você quer reservar? (sim ou não), caso sim digite apenas um acento por vez. \n")
    if reserva == "Sim" or reserva == "sim":
        acento = int(input("Diga o numero da cadeira que você quer reservar:"))
        
        if not acentos_disponiveis:
                    print("Os acentos disponiveis acabaram, tente em outra sessão.")
                    break
        
        elif acento in acentos_disponiveis:
            acentos_disponiveis.remove(acento)
            acentos_ocupados.append(acento)
            print(f"Essa é a lista de cadeiras disponiveis: {acentos_disponiveis} \n" 
                f"E essa é a lista de cadeiras ocupadas {sorted(acentos_ocupados)}. \n"
            )
        elif acento in acentos_ocupados:
            print(f"Este ja está ocupado, olhe os disponiveis: {acentos_disponiveis}. \n")
    
        else:
            print(f"Você digitou um número invalido, tenta de novo, lista de disponiveis: {acentos_disponiveis}")    
    elif reserva == "Não" or reserva == "não":
         print("Obrigado por usar nosso serviço do sistema de reservas, volte quando quiser. ")
         break
    redencao = input("Você confirma a ocupação da cadeira que você reservou? ")
    if redencao == "Sim" or redencao == "sim":
        r = int(input("Digite a cadeira que reservou: "))
        if redencao == "Sim" or redencao == "sim" and r in acentos_ocupados:
            print("Obrigado por confirmar.")

        elif redencao == "Sim" or redencao == "sim" and r not in acentos_ocupados:
                    print("Número de cadeira invalido")

        elif redencao == "Não" or redencao == "não" and r in acentos_ocupados:
            acentos_ocupados.remove(r)
            acentos_disponiveis.append(r)
            print(f"Essa é a lista de cadeiras disponiveis: {acentos_disponiveis} caso queira somente trocar. ")
        elif redencao == "Não" or redencao == "não" and r not in acentos_ocupados:
            print("Número invalido, tente de novo")
    elif redencao == "Não" or redencao == "não":
         print("Obrigador por usar os nossos serviços.")
    else:
         print("Invalido")
print(f"acentos ocupados:", tuple(acentos_ocupados) )
for numero, acento in enumerate(acentos_ocupados, start = 1):
     print(f"{numero}° acento reservado {acento}")                         