eventos = []

def criar_evento(titulo, data):
    evento = {
        "titulo": titulo,
        "data": data
    }
    eventos.append(evento)
    print(f"Evento '{titulo}' criado para {data}.")


def listar_eventos():
    if not eventos:
        print("Nenhum evento cadastrado.")
    else:
        print("Seus eventos:")
        for e in eventos:
            print(f"{e['titulo']} - {e['data']}")


while True:

    mensagem = input("\nDigite sua mensagem: ").lower()

    if "criar evento" in mensagem:
        palavras = mensagem.split()

        titulo = palavras[2]
        data = palavras[3]

        criar_evento(titulo, data)

    elif "mostrar" in mensagem or "listar" in mensagem:
        listar_eventos()

    elif mensagem == "sair":
        print("Encerrando agenda...")
        break

    else:
        print("Não entendi o comando.")