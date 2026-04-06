# maior_menor.py

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

# Calculando maior e menor
maior = num1
menor = num1

if num2 > maior:
    maior = num2
if num3 > maior:
    maior = num3

if num2 < menor:
    menor = num2
if num3 < menor:
    menor = num3

# Soma e média
soma = num1 + num2 + num3
media = soma / 3

# Exibindo resultados
print("**********")
print(f"maior = {maior:.0f}")
print(f"menor = {menor:.0f}")
print(f"soma = {soma:.0f}")
print(f"media = {media:.0f}")
