"""
1- Solicite 2 números e exiba o resultado da divisão do segundo pelo primeiro com duas casas decimais
2- Peça a temperatura em Fahrenheit e exiba o valor convertido em Celsius
3- Peça um valor em dólares e exiba o valor correspondente em reais
4-Peça 3 números e exiba a média aritmética entre eles
5-Solicite o número do usuário e mostre qual tipode dados está armazenado
6-Crie uma lista com 10 números e exiba a lista com o dobro de cada um dos números
7-Solicite dois números e verifique se o segundo é menor que o primeiro
8-solicite o nome e sobrenome de dois usuários e imprima o nome do primeiro com o sobrenome do segundo e o nome do segundo com sobrenome do primeiro

"""
#Atividade 3
num1 = float(input("Digite o valor em dólares: "))
num2 = float(input("Digite quantos reais está valendo um dólar: "))

resultado = float(num1 * num2)
print(f'{num1} *{num2} = {resultado}')