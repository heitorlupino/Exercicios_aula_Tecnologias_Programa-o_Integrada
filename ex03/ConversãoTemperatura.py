def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_para_celsius(f):
    return (f - 32) * 5/9


mensagem = input("Digite sua pergunta: ").lower()

# extrair números
numeros = [int(p.replace("f","").replace("c","")) 
           for p in mensagem.split() 
           if p.replace("f","").replace("c","").isdigit()]

if not numeros:
    print("Não encontrei temperatura.")
else:
    valor = numeros[0]

    # Celsius → Fahrenheit
    if ("celsius" in mensagem or "celcius" in mensagem or "c" in mensagem) and "fahrenheit" in mensagem:
        resultado = celsius_para_fahrenheit(valor)
        print(f"{valor}°C = {resultado:.2f}°F")

    # Fahrenheit → Celsius
    elif ("fahrenheit" in mensagem or "f" in mensagem) and ("celsius" in mensagem or "celcius" in mensagem):
        resultado = fahrenheit_para_celsius(valor)
        print(f"{valor}°F = {resultado:.2f}°C")

    else:
        print("Não consegui identificar a conversão.")