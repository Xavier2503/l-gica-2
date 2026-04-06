# entrada_str.py

texto = input("Digite uma string: ")

if texto.strip() == "":
    print("Dado inválido")
else:
    print(f"Você digitou: {texto}")
    