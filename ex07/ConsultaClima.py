def buscar_clima(cidade):

    clima = {
        "sao paulo": "24°C e nublado",
        "bauru": "30°C e ensolarado",
        "curitiba": "18°C e chuvoso"
    }

    if cidade in clima:
        return f"O clima em {cidade.title()} está {clima[cidade]}"
    else:
        return "Cidade não encontrada."


mensagem = input("Digite sua pergunta: ").lower()

cidades = ["sao paulo", "bauru", "curitiba"]

cidade_encontrada = None

# procurar cidade na mensagem
for cidade in cidades:
    if cidade in mensagem:
        cidade_encontrada = cidade
        break


if cidade_encontrada:
    resultado = buscar_clima(cidade_encontrada)
    print(resultado)
else:
    print("Não consegui identificar a cidade.")