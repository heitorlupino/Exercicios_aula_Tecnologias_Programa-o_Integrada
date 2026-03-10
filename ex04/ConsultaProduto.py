def buscar_produto(nome_produto):
    produtos = {
        "notebook": 4500,
        "mouse": 80,
        "teclado": 150
    }

    if nome_produto in produtos:
        return f"O preço do {nome_produto} é R$ {produtos[nome_produto]}"
    else:
        return "Produto não encontrado."


mensagem = input("Digite sua pergunta: ").lower()

# lista de produtos
lista_produtos = ["notebook", "mouse", "teclado"]

produto_encontrado = None

# procurar produto na mensagem
for produto in lista_produtos:
    if produto in mensagem:
        produto_encontrado = produto
        break

if produto_encontrado:
    resultado = buscar_produto(produto_encontrado)
    print(resultado)
else:
    print("Não consegui identificar o produto.")