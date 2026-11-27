loja = [
    ("caneta", 1.50 , 250 ),
    ("Fundamentos_Elementares_da_Matemática", 65.00  ,60 ),
    ("Peixe_Boi", 345.00 , 12),
    ("Reator_Núclear", 1245.00 , 5),
]
for nome, preco, estoque in loja:
    print(f"{nome} |  R$ {preco} | {estoque} disponiveis")
    
    precos = [preco for nome, preco, estoque in loja]
    
    estoques = [estoque for nome, preco, estoque in loja]
    
    maior_preco = max(precos)
    
    if preco == maior_preco:
        print(f"Este é o produto {nome} seu maior preço: {preco} \n")

valor_da_linha0 = estoques[0] * precos[0]

valor_da_linha01 = estoques[1] * precos[1]

valor_da_linha02 = estoques[2] * precos[2]

valor_da_linha03 = estoques[3] * precos[3]

soma_de_tudo = valor_da_linha0 + valor_da_linha01 + valor_da_linha02 + valor_da_linha03
print(f"Esse é valor total de todos os itens em estoque: {soma_de_tudo}")

for estoque in loja:
    if estoque[0] == 0 or estoque[1] == 0 or estoque[2] == 0:
        print("Este estoque está ZERADO")
    else:
        print("Ta tudo de boa")    