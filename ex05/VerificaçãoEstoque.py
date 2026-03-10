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


def verificar_estoque(nome_produto):
    estoque = {
        "notebook": 5,
        "mouse": 20,
        "teclado": 8
    }

    if nome_produto in estoque:
        return f"Temos {estoque[nome_produto]} {nome_produto}(s) em estoque."
    else:
        return "Produto não encontrado no estoque."


mensagem = input("Digite sua pergunta: ").lower()

produtos = ["notebook", "mouse", "teclado"]
produto_encontrado = None

# identificar produto
for p in produtos:
    if p in mensagem:
        produto_encontrado = p
        break


if produto_encontrado:

    # decidir qual função chamar
    if "preço" in mensagem or "custa" in mensagem or "valor" in mensagem:
        print(buscar_produto(produto_encontrado))

    elif "estoque" in mensagem or "quantos" in mensagem or "tem" in mensagem:
        print(verificar_estoque(produto_encontrado))

    else:
        print("Não entendi o tipo de consulta.")

else:
    print("Não consegui identificar o produto.")