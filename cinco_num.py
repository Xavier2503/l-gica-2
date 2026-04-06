# cinco_num.py

numeros = []

for i in range(5):
    num = float(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

print("**********")
for i, n in enumerate(numeros, start=1):
    print(f"{i}º número: {n}")