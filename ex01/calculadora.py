def somar(a, b):
    return a + b

def multiplicar(a, b):
    return a * b


mensagem = input("Digite sua pergunta: ").lower()

# Verifica se é soma
if "+" in mensagem or "somar" in mensagem or "mais" in mensagem:
    
    numeros = [int(s) for s in mensagem.split() if s.isdigit()]
    
    if len(numeros) >= 2:
        resultado = somar(numeros[0], numeros[1])
        print("Resultado:", resultado)

# Verifica se é multiplicação
elif "multiplique" in mensagem or "x" in mensagem or "vezes" in mensagem or "*" in mensagem:
    
    numeros = [int(s) for s in mensagem.split() if s.isdigit()]
    
    if len(numeros) >= 2:
        resultado = multiplicar(numeros[0], numeros[1])
        print("Resultado:", resultado)

else:
    print("Não entendi a operação.")