#aula 04.05

"""
def saudacao():
    print("Olá, Mundo!")

saudacao()
"""
import math

"""
#Definindo a função para calcular  a média
def calcular_media(nota1,nota2):
    media = (nota1 + nota2) / 2
    return media

#Pedindo as notas ao usuário
nota1 = int(input("Digite a primeira nota: "))
nota2 = int(input("Digite a segunda nota: "))

#Chamando a função para calcular a média e armazenando o resultado
resultado = calcular_media(nota1,nota2)

#Exibindo a média
print(f"A média entre as notas {nota1} e {nota2} é {resultado}.")
"""


#variável global
#variável local



"""
#variável global
def mudar_valor():
    global z
    z = 100

z = 5
mudar_valor()
print(z)
"""



"""
def tentar_mudar():
    a = 50
    print(a)

a = 7
tentar_mudar()
print(a)
"""



"""
def diz_ola():
    print("Olá!") #Só imprime, não retorna nada
    return 13

resultado = diz_ola() #Executa a função
print(resultado) #Imprime: None
"""



"""
def dobro(num):
    num = num * 2
    return num

num = float(input("Digite um número:"))

resultado = dobro(num)
print(resultado)
"""



"""
def maior(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

num1 = float(input("Digite um número:"))
num2 = float(input("Digite outro número:"))

resultado = maior(num1, num2)
print(resultado)
"""



"""
#errado
def media(lista):
    lista = [1,2,3]
    mediaa = sum(lista) / 3
    return lista

resultado = media(mediaa)
print(resultado)
"""




"""
def calcular_fatorial(n):
    num = math.factorial(n)
    return num

n = int(input("Digite um número inteiro:"))
resultado = calcular_fatorial(n)
print(resultado)

#ou

def calcular_fatorial(n):
    fatorial = 1
    for i in range(1, n+1):
        fatorial *= i
    return fatorial

numero = int(input("Digite um número: "))
resultado = calcular_fatorial(numero)
print(resultado)
"""

def contagem_regressiva(n):

    if n < 1:
        print("Fim")
    else:
        print(n)

        contagem_regressiva(n - 1)

numero = int(input("Digite um número para iniciar a contagem: "))
contagem_regressiva(numero)









