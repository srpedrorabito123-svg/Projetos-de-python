quantidade = int(input("Digite  quantidade de cadernos que deseja: \n"))
preco_dos_cadernos = float(input("Digite quanto é o caderno comprado: \n"))
dinheiro_dado = float(input("Digite quanto está pagando: \n"))
preco_total = quantidade * preco_dos_cadernos
calculo = dinheiro_dado - preco_total
if calculo == 0:
    print("Você pagou certo, muito obrigado!")
elif calculo > 0:
    print(f"o total você pagou {dinheiro_dado:.2f} e sobrou R$ {calculo:.2f} de troco, muito obrigado pela compra.")
elif calculo < 0:
    print(f"valor dado {dinheiro_dado:.2f} e você esta devendo R$ {calculo:.2f}.")        