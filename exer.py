#lista de exercícios de funções

"""
#Exercício 1
def calcular_imc(peso,altura):
    imc = peso/altura**2
    return imc

peso = float(input("Digite o seu peso: "))
altura = float(input("Digite sua altura: "))

resultado = calcular_imc(peso,altura)
print(resultado)
"""


"""
#Exercício 2
def maior_n(n):
    maior = None

    print(f"Por favor, digite {n} números:")

    for i in range(n):
        numero = float(input(f"Digite o {i + 1}º número: "))

        if maior is None or numero > maior:
            maior = numero

    return maior


quantidade = int(input("Quantos números você deseja comparar? "))
resultado = maior_n(quantidade)

print(f"\nO maior número digitado foi: {resultado}")
"""




"""
#Exercício 3
def converter_celsius_para_fahrenheit(c):
    fahrenheit = c * 1.8 + 32
    return fahrenheit

temperatura_celsius = float(input("Digite a temperatura em celsius: "))
resultado = converter_celsius_para_fahrenheit(temperatura_celsius)
print(resultado)
"""



"""
#Exercício 4
valor_menor_compra = 0
def calcular_troco(valor_compra, valor_pago):
    if valor_pago < valor_compra:
        print("Pagamento insuficiente!")
        return valor_menor_compra

    else:
        troco = valor_compra - valor_pago
        return troco

valor_compra = float(input("Digite o valor da compra: "))
valor_pago = float(input("Digite o valor pago: "))
resultado = calcular_troco(valor_compra, valor_pago)
print(resultado)
"""




"""
#Exercício 5
def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

num = int(input("Digite um número:"))
resultado = eh_primo(num)
print(resultado)
"""



"""
#Exercício 6
def contar_vogais(texto):
    vogais = "aeiouAEIOU"
    contador = 0

    for letra in texto:
        if letra in vogais:
            contador += 1

    return contador

palavra = input("Digite uma palavra: ")

resultado = contar_vogais(palavra)
print(f"A palavra tem {resultado} vogais.")
"""



"""
#Exercício 7
def contagem_regressiva(n):
    if n < 1:
        print("Fim")
    else:
        print(n)

        contagem_regressiva(n - 1)


numero = int(input("Digite um número para iniciar a contagem: "))
contagem_regressiva(numero)
"""
