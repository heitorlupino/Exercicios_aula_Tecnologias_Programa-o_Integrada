def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero"
    return a / b


mensagem = input("Digite sua pergunta: ").lower()

# Extrair números da mensagem
numeros = [int(palavra) for palavra in mensagem.split() if palavra.isdigit()]

if len(numeros) < 2:
    print("Não encontrei números suficientes.")
else:
    a = numeros[0]
    b = numeros[1]

    if "+" in mensagem or "mais" in mensagem or "somar" in mensagem:
        resultado = somar(a, b)

    elif "-" in mensagem or "menos" in mensagem or "subtrair" in mensagem:
        resultado = subtrair(a, b)

    elif "*" in mensagem or "multiplique" in mensagem or "vezes" in mensagem:
        resultado = multiplicar(a, b)

    elif "/" in mensagem or "dividido" in mensagem or "dividir" in mensagem:
        resultado = dividir(a, b)

    else:
        resultado = "Operação não reconhecida."

    print("Resultado:", resultado)